"""Arranque de producción (y de desarrollo en el hosting), en procesos aparte."""

import tempfile
from pathlib import Path

from django.test import SimpleTestCase

from config.entorno import VARIABLES_OBLIGATORIAS_PROD
from config.tests.test_settings import _ENTORNO_PROD, _correr, _correr_python


def _importar(expresion="'arranca'", **entorno):
    """Importa los settings sin levantar Django e imprime una expresión sobre `s`."""
    return _correr_python(
        ["-c", f"import config.settings as s; print({expresion})"], **entorno
    )


class EntornoProdTests(SimpleTestCase):
    def _aborta(self, variable, *valores):
        """Con cada valor (`None`: sin la variable) no arranca y el error la nombra."""
        for valor in valores:
            with self.subTest(variable=variable, valor=valor):
                entorno = {k: v for k, v in _ENTORNO_PROD.items() if k != variable}
                if valor is not None:
                    entorno[variable] = valor
                r = _importar(**entorno)
                self.assertNotEqual(r.returncode, 0, r.stdout)
                self.assertIn(f"ImproperlyConfigured: {variable} ", r.stderr)

    def test_arranca_con_conjunto_valido(self):
        """Las obligatorias alcanzan: con ellas, `check` pasa."""
        self.assertEqual(
            set(_ENTORNO_PROD) - {"DJANGO_ENV"}, set(VARIABLES_OBLIGATORIAS_PROD)
        )
        r = _correr(["check"], **_ENTORNO_PROD)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_aborta_sin_secret_key_ni_database_url(self):
        self._aborta("SECRET_KEY", None, " ")
        self._aborta("DATABASE_URL", None, " ")

    def test_aborta_sin_num_proxies(self):
        self._aborta("NUM_PROXIES", None)

    def test_aborta_con_num_proxies_invalido(self):
        """Cero, fuera de rango, no numérico y dígitos no ASCII."""
        self._aborta("NUM_PROXIES", "0", "6", "uno", "1_0", "\u0662")

    def test_aborta_sin_site_url(self):
        self._aborta("SITE_URL", None, "")

    def test_aborta_con_site_url_invalida(self):
        self._aborta(
            "SITE_URL",
            "http://ejemplo.test",
            "https://localhost",
            "https://ejemplo.test/panel",
            "/",
        )

    def test_aborta_sin_csrf_trusted_origins(self):
        self._aborta("CSRF_TRUSTED_ORIGINS", None, " , ")

    def test_aborta_con_csrf_trusted_origins_invalido(self):
        self._aborta(
            "CSRF_TRUSTED_ORIGINS", "http://ejemplo.test", "https://*.ejemplo.test"
        )

    def test_aborta_con_allowed_hosts_comodin(self):
        self._aborta("ALLOWED_HOSTS", "*", "ejemplo.test,*")

    def test_aborta_sin_correo_plataforma(self):
        self._aborta("CORREO_PLATAFORMA", None, " ")

    def test_aborta_sin_media_root(self):
        self._aborta("MEDIA_ROOT", None, " ")

    def test_produccion_usa_cache_en_base_de_datos(self):
        r = _importar(
            "s.CACHES['default']['BACKEND'], s.CACHES['default']['LOCATION']",
            **_ENTORNO_PROD,
        )
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertEqual(
            r.stdout.strip(),
            "django.core.cache.backends.db.DatabaseCache cache_detach",
        )

    def test_migrate_de_produccion_sobre_base_vacia_no_falla_el_check(self):
        """El primer despliegue: `migrate` y `createcachetable` sobre una base vacía."""
        with tempfile.TemporaryDirectory() as directorio:
            base = Path(directorio, "vacia.sqlite3").as_posix()
            entorno = {**_ENTORNO_PROD, "DATABASE_URL": f"sqlite:///{base}"}
            for orden in (["migrate", "--noinput"], ["createcachetable"]):
                with self.subTest(orden=orden):
                    r = _correr(orden, **entorno)
                    self.assertEqual(r.returncode, 0, r.stdout + r.stderr)


class DesarrolloEnRailwayTests(SimpleTestCase):
    def test_aborta_con_solo_railway_project_id(self):
        """Cualquier variable `RAILWAY_*` delata el hosting; su valor no se muestra."""
        r = _importar(DJANGO_ENV="development", RAILWAY_PROJECT_ID="valor-privado")
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("RAILWAY_PROJECT_ID", r.stderr)
        self.assertIn("DJANGO_ENV=production", r.stderr)
        self.assertNotIn("valor-privado", r.stdout + r.stderr)
