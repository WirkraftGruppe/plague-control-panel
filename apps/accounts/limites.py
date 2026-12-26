"""Límites de fallos de ingreso: tres baldes de ventana fija en la caché.

- por IP: `INTENTOS_FALLIDOS_POR_IP` fallos en `VENTANA_MINUTOS`;
- por (usuario, IP): `FALLOS_POR_USUARIO_E_IP` fallos en `VENTANA_MINUTOS`;
- por usuario, desde cualquier IP: `FALLOS_POR_USUARIO` fallos en
  `VENTANA_USUARIO_MINUTOS`.

Cada intento de ingreso reserva un lugar en cada balde, antes de evaluar la
contraseña: con `cache.add` sobre claves `<balde>:<número de ventana>:<n>`, con
n de 0 al cupo - 1. Una clave no se reutiliza dentro de su ventana, así que la
reserva es atómica en cualquier backend (en `DatabaseCache` es un INSERT con
clave única; `incr` no sirve, porque ahí es get + set). Antes se leen con una
sola consulta los lugares ya ocupados, para no intentar `add` sobre ellos: la
lectura no decide nada, la reserva la sigue decidiendo `add`. Si algún balde no tiene
lugar se responde 429 sin evaluar la contraseña, así el bloqueo no sirve de
oráculo y una ráfaga concurrente no evalúa más contraseñas que el cupo. Un
ingreso correcto suelta sus lugares y vacía el balde (usuario, IP); uno fallido
queda contado.

La ventana es fija, no deslizante: el número de ventana es `int(ahora //
ventana)`, y en el borde entre dos ventanas se admite hasta el doble del cupo.
Los valores se leen de los settings en cada uso.
"""

import ipaddress
import time
import unicodedata

from django.conf import settings
from django.core.cache import cache
from django.http import HttpResponse
from django.utils.crypto import salted_hmac

from .red import ip_del_cliente

MENSAJE_BLOQUEO = (
    "Demasiados intentos fallidos. Espere unos minutos e intente de nuevo."
)
SAL_CLAVES = "apps.accounts.limites"


def normalizar_usuario(texto):
    """Normaliza un nombre de usuario: NFKC, sin espacios en los extremos, casefold.

    Los usuarios ya guardados no se migran: uno guardado sin normalizar deja de
    poder ingresar hasta que se lo renombre.
    """
    return unicodedata.normalize("NFKC", texto or "").strip().casefold()


def _hash(texto):
    return salted_hmac(SAL_CLAVES, texto).hexdigest()


def grupo_de_ip(ip):
    """Agrupa la IP: IPv4 sola, IPv6 por /64; `::ffff:a.b.c.d` cuenta como IPv4.

    Una IP inválida se usa tal cual.
    """
    ip = (ip or "").strip()
    try:
        direccion = ipaddress.ip_address(ip)
    except ValueError:
        return ip.casefold()
    if direccion.version == 6 and direccion.ipv4_mapped is not None:
        direccion = direccion.ipv4_mapped
    if direccion.version == 6:
        return str(ipaddress.ip_network(f"{direccion}/64", strict=False))
    return str(direccion)


def _baldes(request, usuario):
    """Lista de (clave base, máximo de fallos, ventana en segundos)."""
    ip = _hash(grupo_de_ip(ip_del_cliente(request)))
    nombre = _hash(normalizar_usuario(usuario))
    ventana = settings.VENTANA_MINUTOS * 60
    return [
        (f"ingreso:ip:{ip}", settings.INTENTOS_FALLIDOS_POR_IP, ventana),
        (
            f"ingreso:usuario-ip:{nombre}:{ip}",
            settings.FALLOS_POR_USUARIO_E_IP,
            ventana,
        ),
        (
            f"ingreso:usuario:{nombre}",
            settings.FALLOS_POR_USUARIO,
            settings.VENTANA_USUARIO_MINUTOS * 60,
        ),
    ]


def _claves(base, maximo, ventana, ahora):
    """Las claves de los lugares del balde en la ventana de `ahora`."""
    numero = int(ahora // ventana)
    return [f"{base}:{numero}:{n}" for n in range(maximo)]


def _reservar_lugar(base, maximo, ventana, ahora):
    """Reserva el primer lugar libre con `cache.add`; None si el balde está lleno."""
    claves = _claves(base, maximo, ventana, ahora)
    ocupadas = cache.get_many(claves)
    for clave in claves:
        if clave not in ocupadas and cache.add(clave, 1, ventana):
            return clave
    return None


def reservar(request, usuario, solo_usuario=False):
    """Reserva un lugar en cada balde; `solo_usuario` omite el balde por IP.

    Devuelve la lista de claves reservadas o None si algún balde está lleno (en
    ese caso suelta los lugares ya tomados: la petición bloqueada no cuenta).
    """
    ahora = time.time()
    baldes = _baldes(request, usuario)
    reservas = []
    for base, maximo, ventana in baldes[1:] if solo_usuario else baldes:
        clave = _reservar_lugar(base, maximo, ventana, ahora)
        if clave is None:
            soltar_lugares(reservas)
            return None
        reservas.append(clave)
    return reservas


def soltar_lugares(reservas):
    """Devuelve los lugares reservados (un intento que no debe contar)."""
    cache.delete_many(reservas or [])


def registrar_ingreso_correcto(request, usuario, reservas):
    """Suelta los lugares reservados y vacía el balde (usuario, IP)."""
    soltar_lugares(reservas)
    base, maximo, ventana = _baldes(request, usuario)[1]
    cache.delete_many(_claves(base, maximo, ventana, time.time()))


def segundos_para_liberar(request, usuario, solo_usuario=False):
    """Segundos hasta el fin de la ventana de los baldes llenos (`Retry-After`)."""
    ahora = time.time()
    baldes = _baldes(request, usuario)
    esperas = []
    for base, maximo, ventana in baldes[1:] if solo_usuario else baldes:
        if len(cache.get_many(_claves(base, maximo, ventana, ahora))) >= maximo:
            esperas.append((int(ahora // ventana) + 1) * ventana - ahora)
    return max(1, int(max(esperas, default=settings.VENTANA_MINUTOS * 60)) + 1)


class LimiteIngresoMixin:
    """Mixin para `LoginView`: reserva lugar en los tres baldes antes de autenticar."""

    _reservas = None

    def _usuario_enviado(self):
        return normalizar_usuario(self.request.POST.get("username", ""))

    def post(self, request, *args, **kwargs):
        self._reservas = reservar(request, self._usuario_enviado())
        if self._reservas is None:
            return HttpResponse(
                MENSAJE_BLOQUEO, status=429, content_type="text/plain; charset=utf-8"
            )
        return super().post(request, *args, **kwargs)

    def form_valid(self, form):
        registrar_ingreso_correcto(
            self.request, self._usuario_enviado(), self._reservas
        )
        return super().form_valid(form)
