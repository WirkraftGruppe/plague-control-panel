"""Validadores puros de las variables de entorno de producción."""

from django.core.exceptions import ImproperlyConfigured
from django.test import SimpleTestCase

from config import entorno


class ValidadoresTests(SimpleTestCase):
    """Una prueba por regla; no levantan subprocesos ni leen el entorno real."""

    def _rechaza(self, validador, nombre, *crudos):
        """Cada valor crudo lanza un error que nombra la variable y da un ejemplo."""
        for crudo in crudos:
            with self.subTest(crudo=crudo):
                with self.assertRaises(ImproperlyConfigured) as contexto:
                    validador(crudo)
                self.assertIn(nombre, str(contexto.exception))
                self.assertIn("Ejemplo", str(contexto.exception))

    def test_variables_obligatorias_de_produccion(self):
        """La lista de obligatorias es la del plan."""
        self.assertEqual(
            set(entorno.VARIABLES_OBLIGATORIAS_PROD),
            {
                "SECRET_KEY",
                "DATABASE_URL",
                "ALLOWED_HOSTS",
                "CSRF_TRUSTED_ORIGINS",
                "SITE_URL",
                "NUM_PROXIES",
                "CORREO_PLATAFORMA",
                "MEDIA_ROOT",
            },
        )

    def test_num_proxies_rechaza_faltante_no_ascii_y_fuera_de_rango(self):
        """Solo dígitos ASCII entre 1 y 5; devuelve un entero."""
        for crudo, esperado in (("1", 1), ("2", 2), ("5", 5)):
            with self.subTest(crudo=crudo):
                self.assertEqual(entorno.validar_num_proxies(crudo), esperado)
        self._rechaza(
            entorno.validar_num_proxies,
            "NUM_PROXIES",
            None,
            "",
            " ",
            "0",
            "6",
            "10",
            "-1",
            "+1",
            "1.0",
            "uno",
            " 2 ",
            "2\n",
            "\u00b2",  # superíndice dos
            "\u0662",  # dos arábigo-índico
            "\uff12",  # dos de ancho completo
            "9" * 5000,
        )

    def test_site_url_exige_origen_https_sin_ruta_ni_localhost(self):
        """Origen https público; la barra final sola se quita."""
        for crudo, esperado in (
            ("https://ejemplo.test", "https://ejemplo.test"),
            ("https://ejemplo.test/", "https://ejemplo.test"),
            ("  https://demo.up.railway.app  ", "https://demo.up.railway.app"),
            ("HTTPS://ejemplo.com.ar:8443", "https://ejemplo.com.ar:8443"),
        ):
            with self.subTest(crudo=crudo):
                self.assertEqual(entorno.validar_site_url(crudo), esperado)
        self._rechaza(
            entorno.validar_site_url,
            "SITE_URL",
            None,
            "",
            "   ",
            "ejemplo.test",
            "http://ejemplo.test",
            "ftp://ejemplo.test",
            "https://",
            "https:///",
            "https://:443",
            "https://ejemplo.test/panel",
            "https://ejemplo.test//",
            "https://ejemplo.test?a=1",
            "https://ejemplo.test?",
            "https://ejemplo.test#x",
            "https://ejemplo.test/#",
            "https://usuario@ejemplo.test",
            "https://usuario:clave@ejemplo.test",
            "https://ejemplo.test:abc",
            "https://ejemplo.test:99999",
            "https://ejemplo.test:0",
            "https://ejemplo.test:",
            "https://ejem plo.test",
            "https://ejemplo\t.test",
            "https://ejemplo.test\\panel",
            "https://*.ejemplo.test",
            "https://localhost",
            "https://LOCALHOST:8000",
            "https://localhost.",
            "https://app.localhost",
            "https://127.0.0.1",
            "https://127.5.6.7:8000",
            "https://[::1]",
            "https://[0:0:0:0:0:0:0:1]:8000",
            "https://[::1",
        )

    def test_site_url_rechaza_formas_abreviadas_de_ip_local(self):
        """Formas que el navegador resuelve a la propia máquina."""
        self._rechaza(
            entorno.validar_site_url,
            "SITE_URL",
            "https://0.0.0.0",
            "https://127.1",
            "https://2130706433",
            "https://0x7f000001",
            "https://[::ffff:127.0.0.1]",
        )

    def test_csrf_trusted_origins_solo_https_sin_comodines(self):
        """Lista separada por comas de orígenes https, sin `*`."""
        self.assertEqual(
            entorno.validar_csrf_trusted_origins(
                " https://a.up.railway.app , ,https://b.com.ar/, "
            ),
            ["https://a.up.railway.app", "https://b.com.ar"],
        )
        self._rechaza(
            entorno.validar_csrf_trusted_origins,
            "CSRF_TRUSTED_ORIGINS",
            None,
            "",
            " , ,",
            "a.up.railway.app",
            "http://a.up.railway.app",
            "https://*.up.railway.app",
            "*",
            "https://a.com.ar,http://b.com.ar",
            "https://a.com.ar/panel",
            "https://a.com.ar:abc",
            "https://",
        )

    def test_allowed_hosts_sin_comodin(self):
        """Lista separada por comas no vacía y sin `*`."""
        self.assertEqual(
            entorno.validar_allowed_hosts(
                " demo.up.railway.app , ,www.ejemplo.com.ar,"
            ),
            ["demo.up.railway.app", "www.ejemplo.com.ar"],
        )
        self._rechaza(
            entorno.validar_allowed_hosts,
            "ALLOWED_HOSTS",
            None,
            "",
            " , ,",
            "*",
            "ejemplo.com.ar,*",
            "*.ejemplo.com.ar",
        )

    def test_no_vacia_rechaza_vacio_y_espacios(self):
        """Devuelve el valor recortado y rechaza el faltante o en blanco."""
        for nombre, crudo, esperado in (
            (
                "CORREO_PLATAFORMA",
                " operaciones@example.com ",
                "operaciones@example.com",
            ),
            ("MEDIA_ROOT", "/data/media\n", "/data/media"),
        ):
            with self.subTest(nombre=nombre):
                self.assertEqual(entorno.validar_no_vacia(nombre, crudo), esperado)
                self._rechaza(
                    lambda valor, n=nombre: entorno.validar_no_vacia(n, valor),
                    nombre,
                    None,
                    "",
                    "  \t\n ",
                )

    def test_variables_railway_detecta_cualquier_prefijo(self):
        """Cualquier clave que empiece con `RAILWAY_`, y solo esas."""
        self.assertEqual(
            entorno.variables_railway(
                {
                    "RAILWAY_ENVIRONMENT": "production",
                    "RAILWAY_ALGO_NUEVO": "",
                    "RAILWAY": "x",
                    "MI_RAILWAY_URL": "x",
                    "PATH": "x",
                }
            ),
            ["RAILWAY_ALGO_NUEVO", "RAILWAY_ENVIRONMENT"],
        )
        self.assertEqual(entorno.variables_railway({"PATH": "x"}), [])
