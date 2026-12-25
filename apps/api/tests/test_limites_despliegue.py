"""Límites de la API con caché compartida: grupos de IP y reserva en el token."""

import threading
import traceback
from unittest import mock

from django.core.cache import cache, caches
from django.core.management import call_command
from django.db import connection
from django.test import Client, TestCase, TransactionTestCase, override_settings
from rest_framework.test import APIClient

from apps.accounts.models import User
from apps.accounts.tests.test_limites_despliegue import preparar_conexion_del_hilo
from apps.empresas.tests.ayudas import una_empresa
from apps.sitios.tests.ayudas_empresa import DatosDeDosEmpresas

CLAVE = "clave-segura-123"
TOKEN = "/api/v1/auth/token/"
DATOS = "/api/v1/me/datos-sin-conexion/"
TABLA = "cache_api_prueba"
CACHES_DB = {
    alias: {
        "BACKEND": "apps.accounts.tests.test_limites_despliegue.CacheDbConReintento",
        "LOCATION": TABLA,
    }
    for alias in ("default", "otra")
}


def _pedir(cliente, usuario, ip, clave="mala"):
    return cliente.post(
        TOKEN,
        {"username": usuario, "password": clave},
        content_type="application/json",
        REMOTE_ADDR=ip,
    )


class ThrottleTokenGrupoTests(TestCase):
    def setUp(self):
        cache.clear()
        self.addCleanup(cache.clear)

    def _agotar(self, ips):
        """Diez pedidos fallidos (usuarios distintos) repartidos entre `ips`."""
        for i in range(10):
            respuesta = _pedir(self.client, f"x{i}", ips[i % len(ips)])
            self.assertEqual(respuesta.status_code, 401)

    def test_ipv6_mismo_64_comparten_balde(self):
        self._agotar(["2001:db8:1:2::1", "2001:db8:1:2:ffff::9"])
        self.assertEqual(
            _pedir(self.client, "y", "2001:db8:1:2:abcd::7").status_code, 429
        )
        self.assertEqual(_pedir(self.client, "y", "2001:db8:1:3::1").status_code, 401)

    def test_ipv4_mapeadas_distintas_no_comparten_balde(self):
        self._agotar(["::ffff:9.9.9.1"])
        self.assertEqual(_pedir(self.client, "y", "::ffff:9.9.9.1").status_code, 429)
        self.assertEqual(_pedir(self.client, "y", "::ffff:9.9.9.2").status_code, 401)
        # La IPv4 mapeada y la IPv4 sola son la misma dirección.
        self.assertEqual(_pedir(self.client, "y", "9.9.9.1").status_code, 429)


@override_settings(CACHES=CACHES_DB)
class CacheCompartidaThrottleTests(DatosDeDosEmpresas, TestCase):
    def setUp(self):
        call_command("createcachetable", TABLA, verbosity=0)
        cache.clear()
        self.addCleanup(cache.clear)
        self.crear_empresas()

    def test_datos_sin_conexion_se_cuenta_entre_conexiones(self):
        api = APIClient()
        api.force_authenticate(self.empleado_a)
        for _ in range(3):
            self.assertEqual(api.get(DATOS).status_code, 200)
        historial = caches["otra"].get(
            f"throttle_datos_sin_conexion_{self.empleado_a.pk}"
        )
        self.assertEqual(len(historial), 3)

    def test_token_se_cuenta_entre_conexiones(self):
        for i in range(2):
            self.assertEqual(
                _pedir(self.client, f"x{i}", "203.0.113.5").status_code, 401
            )
        historial = caches["otra"].get("throttle_token_203.0.113.5")
        self.assertEqual(len(historial), 2)


@override_settings(CACHES=CACHES_DB, FALLOS_POR_USUARIO_E_IP=3)
class ReservaTokenTests(TransactionTestCase):
    HILOS = 8
    CUPO = 3

    def setUp(self):
        call_command("createcachetable", TABLA, verbosity=0)
        cache.clear()
        self.addCleanup(cache.clear)
        User.objects.create_user("emp", password=CLAVE, empresa=una_empresa())

    def test_rafaga_de_token_no_evalua_mas_contrasenas_que_el_cupo(self):
        llamadas, salida, errores = [], [], []
        barrera = threading.Barrier(self.HILOS)

        def intentar():
            try:
                preparar_conexion_del_hilo()
                barrera.wait(timeout=30)
                respuesta = _pedir(Client(), "emp", "203.0.113.5")
                salida.append(respuesta.status_code)
            except Exception:  # noqa: BLE001 - se reporta en el test
                errores.append(traceback.format_exc())
            finally:
                connection.close()

        with mock.patch(
            "rest_framework_simplejwt.serializers.authenticate",
            side_effect=lambda *a, **k: llamadas.append(1),
        ):
            hilos = [threading.Thread(target=intentar) for _ in range(self.HILOS)]
            for hilo in hilos:
                hilo.start()
            for hilo in hilos:
                hilo.join(timeout=60)
        self.assertEqual(errores, [])
        self.assertEqual(len(salida), self.HILOS)
        self.assertEqual(salida.count(401), self.CUPO, salida)
        self.assertEqual(salida.count(429), self.HILOS - self.CUPO)
        self.assertEqual(len(llamadas), self.CUPO)
