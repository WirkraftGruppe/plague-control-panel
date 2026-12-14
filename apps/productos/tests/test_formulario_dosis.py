"""Pruebas del renglón "Dosis habitual" del formulario de producto."""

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
