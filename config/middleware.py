"""Middlewares del despliegue: caché de la API y tope del cuerpo de los POST."""

from django.http import HttpResponse

from apps.sitios.planos import TAMANO_MAXIMO

PREFIJO_API = "/api/v1/"
# Los logins parsean multipart en CsrfViewMiddleware: su tope es mucho menor.
RUTAS_LOGIN = frozenset({"/panel/ingresar/", "/admin/login/"})
TOPE_LOGIN = 64 * 1024
TOPE_GENERAL = TAMANO_MAXIMO + 1024 * 1024


class CacheControlApiMiddleware:
    """Toda respuesta de `/api/v1/` sale con `no-store` (también 304 y 4xx)."""

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        respuesta = self.get_response(request)
        if request.path.startswith(PREFIJO_API):
            if "no-store" not in respuesta.get("Cache-Control", "").lower():
                respuesta["Cache-Control"] = "no-store"
        return respuesta


class TopeCuerpoMiddleware:
    """Rechaza un POST demasiado grande por `CONTENT_LENGTH`, sin leer el cuerpo.

    Va antes de `CsrfViewMiddleware`, que es quien parsea el multipart del login.
    """

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.method == "POST":
            largo = request.META.get("CONTENT_LENGTH", "")
            if largo.isascii() and largo.isdigit():
                tope = TOPE_LOGIN if request.path in RUTAS_LOGIN else TOPE_GENERAL
                if int(largo) > tope:
                    return HttpResponse(
                        "El cuerpo de la petición es demasiado grande.",
                        status=413,
                        content_type="text/plain; charset=utf-8",
                    )
            elif request.META.get("HTTP_TRANSFER_ENCODING"):
                return HttpResponse(
                    "Se requiere Content-Length.",
                    status=411,
                    content_type="text/plain; charset=utf-8",
                )
        return self.get_response(request)
