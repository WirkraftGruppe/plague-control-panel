"""Pruebas del renglón "Dosis habitual" del formulario de producto."""

import re
from pathlib import Path

from django.conf import settings
from django.test import TestCase
from django.urls import reverse

from apps.accounts.models import User
from apps.empresas.tests.ayudas import una_empresa


def _renglon(html):
    """Fragmento del renglón de dosis: hasta el siguiente campo."""
    inicio = html.index('id="renglon-dosis"')
    fin = html.find('<div class="campo', inicio + 1)
    return html[inicio:] if fin == -1 else html[inicio:fin]


class RenglonDosisTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.admin = User.objects.create_user(
            username="admin-renglon",
            password="x",
            rol=User.Rol.ADMINISTRADOR,
            empresa=una_empresa(),
        )

    def setUp(self):
        self.client.force_login(self.admin)

    def test_un_solo_renglon_dosis_habitual(self):
        html = self.client.get(reverse("panel:productos:alta")).content.decode()
        self.assertEqual(html.count('id="renglon-dosis"'), 1)
        renglon = _renglon(html)
        self.assertIn('name="dosis_habitual"', renglon)
        self.assertIn('name="unidad_dosis_habitual"', renglon)
        self.assertIn("Por ejemplo, 5 ml/l", renglon)
        self.assertEqual(html.count('name="dosis_habitual"'), 1)
        self.assertEqual(html.count('name="unidad_dosis_habitual"'), 1)
        for campo in ("dosis_habitual", "unidad_dosis_habitual"):
            self.assertIn(f'<label for="id_{campo}"', html)

    def test_numero_sin_unidad_muestra_error_en_el_renglon(self):
        respuesta = self.client.post(
            reverse("panel:productos:alta"),
            {
                "nombre_comercial": "Producto Y",
                "unidad_base": "l",
                "contenido_por_envase": "5",
                "modo_unidad": "unica",
                "dosis_habitual": "5",
                "unidad_dosis_habitual": "",
                "activo": "on",
            },
        )
        self.assertEqual(respuesta.status_code, 200)
        html = respuesta.content.decode()
        renglon = _renglon(html)
        self.assertIn("Indicá la unidad de la dosis.", renglon)

    def test_renglon_se_arma_con_la_hoja_de_estilos(self):
        """La CSP bloquea `style=`: el renglón se acomoda desde `panel.css`."""
        html = self.client.get(reverse("panel:productos:alta")).content.decode()
        self.assertNotIn("style=", html)
        self.assertIn('<div class="renglon-dosis">', html)
        css = Path(settings.BASE_DIR, "static/css/panel.css").read_text("utf-8")
        regla = re.search(r"(?m)^\.renglon-dosis \{([^}]*)\}", css)
        self.assertIsNotNone(regla)
        self.assertIn("display: flex", regla[1])
        base = Path(settings.BASE_DIR)
        plantillas = [
            *base.glob("templates/**/*.html"),
            *base.glob("apps/*/templates/**/*.html"),
        ]
        self.assertTrue(plantillas)
        con_estilo = [
            p.relative_to(base).as_posix()
            for p in plantillas
            if re.search(r"\sstyle\s*=", p.read_text("utf-8"))
        ]
        self.assertEqual(con_estilo, [])
