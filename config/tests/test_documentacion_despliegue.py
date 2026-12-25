"""La guía, `.env.example` y la infraestructura de Railway no se desfasan del código.

Solo leen archivos: no tocan la base ni ejecutan la CLI de Railway.
"""

import io
import re
from contextlib import redirect_stdout
from pathlib import Path
from unittest import mock

from django.conf import settings
from django.core.cache import cache
from django.core.management import get_commands
from django.test import RequestFactory, SimpleTestCase, override_settings

from apps.accounts import limites
from config.entorno import VARIABLES_OBLIGATORIAS_PROD

# Lecturas del entorno en los settings, con el nombre escrito como literal.
_LECTURA = re.compile(
    r"""(?:\benv(?:\.\w+)?|\bos\.environ\.get|\bleer_horas)\(\s*"([A-Z][A-Z0-9_]*)\""""
    r"""|\bos\.environ\[\s*"([A-Z][A-Z0-9_]*)\""""
)


def _leer(ruta):
    """Contenido de un archivo del repositorio."""
    return Path(settings.BASE_DIR, ruta).read_text(encoding="utf-8")


def _infraestructura():
    """`railway.ts` sin las líneas que son solo comentario."""
    lineas = _leer(".railway/railway.ts").splitlines()
    return "\n".join(x for x in lineas if not x.lstrip().startswith("//"))


def _bloques_de_servicios():
    """Devuelve el texto del servicio web y el del cron, en ese orden."""
    texto = _infraestructura()
    inicio_web = texto.index("const web = service(")
    inicio_cron = texto.index("const cron = service(")
    fin = texto.index("return project(")
    return texto[inicio_web:inicio_cron], texto[inicio_cron:fin]


class DocumentacionDespliegueTests(SimpleTestCase):
    def test_guia_nombra_las_variables_obligatorias_y_de_horas(self):
        guia = _leer("docs/despliegue.md")
        nombres = (
            *VARIABLES_OBLIGATORIAS_PROD,
            "ATRASO_MAXIMO_APP_HORAS",
            "VISITA_ABIERTA_TOPE_HORAS",
        )
        for nombre in nombres:
            with self.subTest(variable=nombre):
                self.assertIn(f"`{nombre}`", guia)

    def test_cron_una_ejecucion_por_hora(self):
        horarios = re.findall(r'cronSchedule:\s*"([^"]*)"', _infraestructura())
        self.assertEqual(horarios, ["0 * * * *"])
        _, cron = _bloques_de_servicios()
        comando = re.search(r'startCommand:\s*"python manage\.py (\w+)"', cron)
        self.assertIsNotNone(comando)
        self.assertIn(comando[1], get_commands())

    def test_env_example_sin_variables_que_nadie_lee(self):
        leidas = set()
        for modulo in Path(settings.BASE_DIR, "config", "settings").glob("*.py"):
            for pareja in _LECTURA.findall(modulo.read_text(encoding="utf-8")):
                leidas.add(pareja[0] or pareja[1])
        # Una asignación, activa o comentada: `VAR=` o `# VAR=valor`.
        ejemplo = set(
            re.findall(r"^(?:# )?([A-Z][A-Z0-9_]*)=", _leer(".env.example"), re.M)
        )
        self.assertEqual(ejemplo, leidas)

    def test_solo_el_web_migra_y_monta_el_volumen(self):
        texto = _infraestructura()
        web, cron = _bloques_de_servicios()
        for clave in ("preDeployCommand:", "volumeMounts:"):
            with self.subTest(clave=clave):
                self.assertEqual(texto.count(clave), 1)
                self.assertIn(clave, web)
        for nombre in VARIABLES_OBLIGATORIAS_PROD:
            for servicio, bloque in (("web", web), ("cron", cron)):
                with self.subTest(variable=nombre, servicio=servicio):
                    self.assertRegex(bloque, rf"(?m)^\s+{nombre}:")
        montaje = re.search(r'volumeMounts:\s*\{\s*"([^"]+)"', web)[1]
        media = re.search(r'MEDIA_ROOT:\s*"([^"]+)"', web)[1]
        self.assertTrue(media.startswith(montaje.rstrip("/") + "/"))
        self.assertFalse(Path(settings.BASE_DIR, "railway.json").exists())

    @override_settings(
        CACHES={
            "default": {"BACKEND": "django.core.cache.backends.locmem.LocMemCache"}
        },
        NUM_PROXIES=0,
    )
    def test_guia_comprueba_num_proxies_con_la_clave_real(self):
        """El comando del paso 6 lee la clave que escribe `limites.reservar`."""
        codigo = re.search(
            r"python manage\.py shell -c '([^']+)'", _leer("docs/despliegue.md")
        )
        self.assertIsNotNone(codigo)
        self.assertIn("TU_IP", codigo[1])
        cache.clear()
        self.addCleanup(cache.clear)
        pedido = RequestFactory().post("/panel/ingresar/", REMOTE_ADDR="203.0.113.5")
        # Reloj fijo: el cambio de ventana no puede caer en medio del test.
        with mock.patch("time.time", return_value=1_700_000_000.0):
            self.assertIsNotNone(limites.reservar(pedido, "prueba"))
            for ip, esperado in (("203.0.113.5", "1"), ("198.51.100.9", "None")):
                with self.subTest(ip=ip), redirect_stdout(io.StringIO()) as salida:
                    exec(codigo[1].replace("TU_IP", ip), {})  # noqa: S102
                self.assertEqual(salida.getvalue().strip(), esperado)
