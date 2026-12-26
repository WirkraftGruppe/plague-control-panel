"""Settings de producción: exigen y validan `VARIABLES_OBLIGATORIAS_PROD`."""

import os

from config.entorno import (
    validar_allowed_hosts,
    validar_csrf_trusted_origins,
    validar_no_vacia,
    validar_num_proxies,
    validar_site_url,
)

from .base import *  # noqa: F403
from .base import MIDDLEWARE, env

DEBUG = False

SECRET_KEY = validar_no_vacia("SECRET_KEY", os.environ.get("SECRET_KEY"))

ALLOWED_HOSTS = validar_allowed_hosts(os.environ.get("ALLOWED_HOSTS"))

# Orígenes https que Django acepta en los POST (el dominio público del hosting).
CSRF_TRUSTED_ORIGINS = validar_csrf_trusted_origins(
    os.environ.get("CSRF_TRUSTED_ORIGINS")
)

# Arma el contenido de los QR impresos: un origen local o sin https no lo abre nadie.
SITE_URL = validar_site_url(os.environ.get("SITE_URL"))

# Sin los proxies del hosting, todas las peticiones comparten IP y un anónimo agota
# el cupo de ingreso de todos.
NUM_PROXIES = validar_num_proxies(os.environ.get("NUM_PROXIES"))

# Va en el User-Agent de Nominatim: tiene que ser un contacto real.
CORREO_PLATAFORMA = validar_no_vacia(
    "CORREO_PLATAFORMA", os.environ.get("CORREO_PLATAFORMA")
)

# El disco del contenedor se pierde en cada despliegue: va la ruta del volumen.
MEDIA_ROOT = validar_no_vacia("MEDIA_ROOT", os.environ.get("MEDIA_ROOT"))

# WhiteNoise sirve los estáticos de collectstatic, justo después de SecurityMiddleware.
MIDDLEWARE = list(MIDDLEWARE)
MIDDLEWARE.insert(
    MIDDLEWARE.index("django.middleware.security.SecurityMiddleware") + 1,
    "whitenoise.middleware.WhiteNoiseMiddleware",
)

STORAGES = {
    "default": {"BACKEND": "django.core.files.storage.FileSystemStorage"},
    "staticfiles": {
        "BACKEND": "whitenoise.storage.CompressedManifestStaticFilesStorage"
    },
}

validar_no_vacia("DATABASE_URL", os.environ.get("DATABASE_URL"))
DATABASES = {"default": env.db("DATABASE_URL")}

# Compartida entre los workers (los cupos de ingreso y el turno de Nominatim se cuentan
# una sola vez). La tabla la crea `createcachetable`. Cada intento fallido ocupa varias
# claves: con el tope por defecto (300) se desalojarían reservas vigentes.
CACHES = {
    "default": {
        "BACKEND": "django.core.cache.backends.db.DatabaseCache",
        "LOCATION": "cache_detach",
        "OPTIONS": {"MAX_ENTRIES": 100_000},
    }
}

# HTTPS detrás del proxy del hosting
SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
# HSTS reversible: se suben después de verificar los subdominios de la empresa
# (ver docs/decisiones.md, "HSTS reversible").
SECURE_HSTS_SECONDS = 3600
SECURE_HSTS_INCLUDE_SUBDOMAINS = False
SECURE_HSTS_PRELOAD = False
SECURE_CONTENT_TYPE_NOSNIFF = True
X_FRAME_OPTIONS = "DENY"
