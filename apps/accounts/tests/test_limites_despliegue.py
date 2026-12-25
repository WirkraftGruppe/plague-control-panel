"""Límites de ingreso con caché compartida: claves con sal y reserva atómica."""

import functools
import threading
import time
import traceback
from unittest import mock

from django.core.cache import cache, caches
from django.core.cache.backends.base import DEFAULT_TIMEOUT
from django.core.cache.backends.db import DatabaseCache
from django.core.management import call_command
from django.db import OperationalError, connection
from django.test import (
    RequestFactory,
    SimpleTestCase,
    TestCase,
    TransactionTestCase,
    override_settings,
)
from django.test.utils import CaptureQueriesContext

from apps.accounts import limites
from apps.accounts.models import User
from apps.empresas.tests.ayudas import una_empresa

CLAVE = "clave-segura-123"
IP = "203.0.113.5"
URL = "/panel/ingresar/"
TABLA = "cache_limites_prueba"


def _con_reintento(metodo):
    """Reintenta ante el bloqueo de tabla de SQLite en memoria compartida.

    Con hilos, SQLite falla al instante con "table is locked" en lugar de esperar
    como PostgreSQL. Solo se reintenta ese error de bloqueo; la atomicidad que se
    prueba (INSERT con clave única) sigue siendo la de la base.
    """

    @functools.wraps(metodo)
    def envuelto(*args, **kwargs):
        for _ in range(500):
            try:
                return metodo(*args, **kwargs)
            except OperationalError as error:
                if "locked" not in str(error):
                    raise
                time.sleep(0.005)
        return metodo(*args, **kwargs)

    return envuelto


class CacheDbConReintento(DatabaseCache):
    """`DatabaseCache` para los tests con hilos sobre SQLite.

    `_base_set` traga cualquier `DatabaseError` y devuelve False (también el
    bloqueo de tabla): `add` solo devuelve False si la clave existe de verdad;
    si no, se reintenta.
    """

    _base_set = _con_reintento(DatabaseCache._base_set)
    get_many = _con_reintento(DatabaseCache.get_many)
    _base_delete_many = _con_reintento(DatabaseCache._base_delete_many)
    clear = _con_reintento(DatabaseCache.clear)

    def add(self, key, value, timeout=DEFAULT_TIMEOUT, version=None):
        for _ in range(500):
            if super().add(key, value, timeout, version):
                return True
            if self.get_many([key], version):
                return False
            time.sleep(0.005)
        raise AssertionError(f"`add` no pudo insertar {key!r} ni la encontró")


def preparar_conexion_del_hilo():
    """Lecturas sin bloqueo de tabla en la conexión del hilo (solo SQLite).

    En memoria compartida, SQLite bloquea con "table is locked" hasta las
    lecturas de otras tablas (usuarios, por ejemplo) mientras otra conexión
    escribe; PostgreSQL no lo hace. Las escrituras siguen siendo atómicas.
    """
    if connection.vendor == "sqlite":
        with connection.cursor() as cursor:
            cursor.execute("PRAGMA read_uncommitted = 1")


CACHES_DB = {
    alias: {
        "BACKEND": "apps.accounts.tests.test_limites_despliegue.CacheDbConReintento",
        "LOCATION": TABLA,
    }
    for alias in ("default", "otra")
}
INICIO = 1_700_000_000.0


def _tiempo(ahora):
    """Reloj simulado para `limites.time`."""
    return mock.patch("apps.accounts.limites.time", mock.Mock(time=lambda: ahora))


def _ocupados(request, usuario, indice):
    """Lugares ocupados del balde `indice` (0 IP, 1 usuario-IP, 2 usuario)."""
    base, maximo, ventana = limites._baldes(request, usuario)[indice]
    return len(cache.get_many(limites._claves(base, maximo, ventana, INICIO)))


def _pedido(ip=IP):
    return RequestFactory().post(URL, REMOTE_ADDR=ip)


class ClavesTests(SimpleTestCase):
    def test_claves_usan_salted_hmac(self):
        self.assertFalse(hasattr(limites, "hashlib"))
        with mock.patch.object(
            limites, "salted_hmac", wraps=limites.salted_hmac
        ) as sal:
            baldes = limites._baldes(_pedido(), "adm")
        self.assertEqual(sal.call_count, 2)
        for base, _maximo, _ventana in baldes:
            self.assertNotIn(IP, base)
            self.assertNotIn("adm", base.replace("ingreso", ""))

    def test_grupo_de_ip_desmapea_ipv4_y_agrupa_ipv6(self):
        self.assertEqual(limites.grupo_de_ip("::ffff:203.0.113.5"), "203.0.113.5")
        self.assertEqual(limites.grupo_de_ip("2001:db8:1:2::9"), "2001:db8:1:2::/64")


@override_settings(CACHES=CACHES_DB)
class CacheCompartidaIngresoTests(TestCase):
    def setUp(self):
        call_command("createcachetable", TABLA, verbosity=0)
        cache.clear()
        self.addCleanup(cache.clear)
        User.objects.create_user(
            "adm", password=CLAVE, rol=User.Rol.ADMINISTRADOR, empresa=una_empresa()
        )

    def test_fallos_contados_en_una_conexion_se_ven_en_otra(self):
        for _ in range(5):
            respuesta = self.client.post(
                URL, {"username": "adm", "password": "mala"}, REMOTE_ADDR=IP
            )
            self.assertEqual(respuesta.status_code, 200)
        otra = caches["otra"]
        base, maximo, ventana = limites._baldes(_pedido(), "adm")[1]
        claves = limites._claves(base, maximo, ventana, limites.time.time())
        self.assertEqual(len(otra.get_many(claves)), 5)
        respuesta = self.client.post(
            URL, {"username": "adm", "password": CLAVE}, REMOTE_ADDR=IP
        )
        self.assertEqual(respuesta.status_code, 429)


@override_settings(
    CACHES=CACHES_DB,
    FALLOS_POR_USUARIO_E_IP=5,
    INTENTOS_FALLIDOS_POR_IP=50,
    FALLOS_POR_USUARIO=50,
)
class ReservaAtomicaTests(TransactionTestCase):
    HILOS = 20
    CUPO = 5

    def setUp(self):
        call_command("createcachetable", TABLA, verbosity=0)
        cache.clear()
        self.addCleanup(cache.clear)
        User.objects.create_user(
            "adm", password=CLAVE, rol=User.Rol.ADMINISTRADOR, empresa=una_empresa()
        )

    def _rafaga(self, ahora, clave="mala", hilos=None):
        """Lanza los hilos a la vez; devuelve (códigos de estado, errores)."""
        hilos = hilos or self.HILOS
        salida, errores = [], []
        barrera = threading.Barrier(hilos)

        def intentar():
            try:
                from django.test import Client

                cliente = Client()
                preparar_conexion_del_hilo()
                barrera.wait(timeout=30)
                respuesta = cliente.post(
                    URL, {"username": "adm", "password": clave}, REMOTE_ADDR=IP
                )
                salida.append(respuesta.status_code)
            except Exception:  # noqa: BLE001 - se reporta en el test
                errores.append(traceback.format_exc())
            finally:
                connection.close()

        with _tiempo(ahora):
            lanzados = [threading.Thread(target=intentar) for _ in range(hilos)]
            for hilo in lanzados:
                hilo.start()
            for hilo in lanzados:
                hilo.join(timeout=60)
        return salida, errores

    def _ocupados_en(self, ahora, indice=1):
        with _tiempo(ahora):
            return _ocupados(_pedido(), "adm", indice)

    def test_rafaga_concurrente_no_supera_el_cupo(self):
        salida, errores = self._rafaga(INICIO)
        self.assertEqual(errores, [])
        self.assertEqual(len(salida), self.HILOS)
        self.assertEqual(salida.count(200), self.CUPO)
        self.assertEqual(salida.count(429), self.HILOS - self.CUPO)
        self.assertEqual(self._ocupados_en(INICIO), self.CUPO)

    def test_segunda_ventana_tampoco_supera_el_cupo(self):
        ventana = 15 * 60
        for ahora in (INICIO, INICIO + ventana):
            salida, errores = self._rafaga(ahora)
            self.assertEqual(errores, [])
            self.assertEqual(salida.count(200), self.CUPO)
            self.assertEqual(self._ocupados_en(ahora), self.CUPO)

    def test_rafaga_no_evalua_mas_contrasenas_que_el_cupo(self):
        llamadas = []
        with mock.patch(
            "django.contrib.auth.forms.authenticate",
            side_effect=lambda *a, **k: llamadas.append(1),
        ):
            salida, errores = self._rafaga(INICIO)
        self.assertEqual(errores, [])
        self.assertEqual(len(salida), self.HILOS)
        self.assertEqual(len(llamadas), self.CUPO)

    @override_settings(
        FALLOS_POR_USUARIO_E_IP=3, INTENTOS_FALLIDOS_POR_IP=3, FALLOS_POR_USUARIO=3
    )
    def test_ingreso_correcto_suelta_el_lugar(self):
        with _tiempo(INICIO):
            for _ in range(8):
                respuesta = self.client.post(
                    URL, {"username": "adm", "password": CLAVE}, REMOTE_ADDR=IP
                )
                self.assertEqual(respuesta.status_code, 302)
                self.client.logout()
            for indice in (0, 1, 2):
                self.assertEqual(_ocupados(_pedido(), "adm", indice), 0)


@override_settings(CACHES=CACHES_DB)
class BaldeLlenoTests(TestCase):
    """Un pedido ya bloqueado casi no consulta la base: no reintenta cada lugar."""

    # Medido: 1 consulta con la IP llena y 14 con el usuario lleno; antes, más de 100.
    TOPE_CONSULTAS = 30

    def setUp(self):
        call_command("createcachetable", TABLA, verbosity=0)
        cache.clear()
        self.addCleanup(cache.clear)

    def test_balde_lleno_no_intenta_reservar(self):
        for indice, cupo in ((0, 20), (2, 50)):
            with self.subTest(balde=indice), _tiempo(INICIO):
                cache.clear()
                base, maximo, ventana = limites._baldes(_pedido(), "adm")[indice]
                self.assertEqual(maximo, cupo)
                cache.set_many(
                    dict.fromkeys(limites._claves(base, maximo, ventana, INICIO), 1),
                    ventana,
                )
                with (
                    mock.patch.object(limites, "cache", wraps=cache) as espia,
                    CaptureQueriesContext(connection) as consultas,
                ):
                    respuesta = self.client.post(
                        URL, {"username": "adm", "password": "mala"}, REMOTE_ADDR=IP
                    )
                self.assertEqual(respuesta.status_code, 429)
                agregadas = [x.args[0] for x in espia.add.call_args_list]
                self.assertEqual([x for x in agregadas if x.startswith(f"{base}:")], [])
                self.assertLessEqual(len(consultas), self.TOPE_CONSULTAS)
