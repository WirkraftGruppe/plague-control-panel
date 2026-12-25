"""Validadores puros de las variables de entorno de producción.

No importa settings ni lee `os.environ`: cada validador recibe el valor crudo (o
`None` si la variable falta) y devuelve el valor normalizado, o lanza
`ImproperlyConfigured` nombrando la variable y dando un ejemplo válido.
"""

import ipaddress
import re
from urllib.parse import urlsplit

from django.core.exceptions import ImproperlyConfigured

# Cada variable obligatoria en producción, con un ejemplo válido para los mensajes.
_EJEMPLOS = {
    "SECRET_KEY": "una cadena aleatoria de 50 caracteres o más",
    "DATABASE_URL": "postgres://usuario:clave@servidor:5432/base",
    "ALLOWED_HOSTS": "app.example.com,www.example.com",
    "CSRF_TRUSTED_ORIGINS": "https://app.example.com,https://www.example.com",
    "SITE_URL": "https://app.example.com",
    "NUM_PROXIES": "1",
    "CORREO_PLATAFORMA": "operaciones@example.com",
    "MEDIA_ROOT": "/data/media",
}

VARIABLES_OBLIGATORIAS_PROD = tuple(_EJEMPLOS)


def _error(nombre, motivo):
    """Arma el error de una variable, con su ejemplo válido."""
    return ImproperlyConfigured(f"{nombre} {motivo}. Ejemplo: {_EJEMPLOS[nombre]}")


def _lista(nombre, crudo):
    """Separa por comas, recorta y descarta vacíos; exige al menos un elemento."""
    elementos = [e.strip() for e in (crudo or "").split(",") if e.strip()]
    if not elementos:
        raise _error(nombre, "está vacía: definí al menos un valor")
    if any("*" in e for e in elementos):
        raise _error(nombre, "no admite comodines (`*`)")
    return elementos


def _origen_https(nombre, crudo):
    """Valida un origen `https://host[:puerto]`; devuelve (origen, host).

    Acepta y quita una barra final sola.
    """
    motivo = "debe ser un origen https, sin usuario, ruta, consulta ni fragmento"
    texto = (crudo or "").strip()
    # urlsplit borra tabuladores y saltos, y no distingue un `?` o `#` vacío.
    if not texto.isprintable() or any(c in texto for c in " \\?#*"):
        raise _error(nombre, motivo)
    try:
        partes = urlsplit(texto)
        puerto = partes.port  # lanza ValueError si no es numérico o excede 65535
    except ValueError:
        raise _error(nombre, "tiene un host o un puerto inválido") from None
    if (
        partes.scheme != "https"
        or "@" in partes.netloc
        or partes.path not in ("", "/")
        or not partes.hostname
    ):
        raise _error(nombre, motivo)
    if puerto == 0 or partes.netloc.endswith(":"):
        raise _error(nombre, "tiene un puerto inválido")
    return f"https://{partes.netloc}", partes.hostname


def _es_host_local(host):
    """Indica si el host apunta a la propia máquina o no es una dirección usable."""
    host = host.rstrip(".")
    if host == "localhost" or host.endswith(".localhost"):
        return True
    try:
        ip = ipaddress.ip_address(host)
    except ValueError:
        # Formas abreviadas de IPv4 (127.1, 2130706433, 0x7f000001) que el
        # navegador sí resuelve: ningún dominio termina en una etiqueta numérica.
        return bool(re.fullmatch(r"[0-9]+|0x[0-9a-f]*", host.rsplit(".", 1)[-1]))
    ip = getattr(ip, "ipv4_mapped", None) or ip
    return ip.is_loopback or ip.is_unspecified


def validar_num_proxies(crudo):
    """Cantidad de proxies de confianza: dígitos ASCII, de 1 a 5."""
    if crudo is None or not re.fullmatch(r"0*[1-5]", crudo):
        raise _error("NUM_PROXIES", "debe ser un entero entre 1 y 5")
    return int(crudo.lstrip("0"))


def validar_site_url(crudo):
    """Origen público https (arma el contenido de los QR); no admite loopback."""
    origen, host = _origen_https("SITE_URL", crudo)
    if _es_host_local(host):
        raise _error("SITE_URL", "no puede ser localhost ni una dirección local")
    return origen


def validar_csrf_trusted_origins(crudo):
    """Lista de orígenes https separados por comas, sin comodines."""
    return [
        _origen_https("CSRF_TRUSTED_ORIGINS", origen)[0]
        for origen in _lista("CSRF_TRUSTED_ORIGINS", crudo)
    ]


def validar_allowed_hosts(crudo):
    """Lista de hosts separados por comas, sin comodines."""
    return _lista("ALLOWED_HOSTS", crudo)


def validar_no_vacia(nombre, crudo):
    """Valor obligatorio de `nombre` (una de las obligatorias), recortado."""
    valor = (crudo or "").strip()
    if not valor:
        raise _error(nombre, "está vacía")
    return valor


def variables_railway(entorno):
    """Claves de `entorno` que delatan que el proceso corre en Railway."""
    return sorted(clave for clave in entorno if clave.startswith("RAILWAY_"))
