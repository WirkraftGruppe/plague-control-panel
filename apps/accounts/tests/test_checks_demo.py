"""System check `accounts.E001`: sin usuarios `demo-*` fuera de desarrollo."""

from unittest import mock

from django.core.checks import Tags
from django.core.checks.registry import registry
from django.db import DatabaseError
from django.test import TestCase, override_settings

from apps.accounts.checks import usuarios_demo
from apps.accounts.models import User
from apps.empresas.tests.ayudas import una_empresa


class UsuariosDemoCheckTests(TestCase):
    def _crear_demo(self):
        User.objects.create_user(
            "demo-admin",
            password="clave-segura-123",
            rol=User.Rol.ADMINISTRADOR,
            empresa=una_empresa(),
        )

    @override_settings(DEBUG=False)
    def test_falla_con_demo_admin_en_produccion(self):
        self._crear_demo()
        errores = usuarios_demo(databases=["default"])
        self.assertEqual([e.id for e in errores], ["accounts.E001"])

    @override_settings(DEBUG=True)
    def test_con_debug_no_consulta_ni_falla(self):
        self._crear_demo()
        with mock.patch.object(User.objects, "using") as consulta:
            self.assertEqual(usuarios_demo(databases=["default"]), [])
        consulta.assert_not_called()

    @override_settings(DEBUG=False)
    def test_sin_databases_no_consulta(self):
        self._crear_demo()
        with mock.patch.object(User.objects, "using") as consulta:
            self.assertEqual(usuarios_demo(), [])
            self.assertEqual(usuarios_demo(databases=[]), [])
        consulta.assert_not_called()

    @override_settings(DEBUG=False)
    def test_pasa_sin_usuarios_demo(self):
        User.objects.create_user(
            "demolicion", password="clave-segura-123", empresa=una_empresa()
        )
        self.assertEqual(usuarios_demo(databases=["default"]), [])

    @override_settings(DEBUG=False)
    def test_sin_tabla_de_usuarios_no_falla(self):
        with mock.patch.object(User.objects, "using", side_effect=DatabaseError):
            self.assertEqual(usuarios_demo(databases=["default"]), [])

    def test_check_lleva_etiqueta_database(self):
        self.assertIn(usuarios_demo, registry.registered_checks)
        self.assertEqual(usuarios_demo.tags, (Tags.database,))
