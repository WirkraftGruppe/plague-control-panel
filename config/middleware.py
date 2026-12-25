"""Middlewares del despliegue: caché de la API y tope del cuerpo de los POST."""

from django.http import HttpResponse

from apps.sitios.planos import TAMANO_MAXIMO

PREFIJO_API = "/api/v1/"
# Los logins parsean multipart en CsrfViewMiddleware: su tope es mucho menor.
RUTAS_LOGIN = frozenset({"/panel/ingresar/", "/admin/login/"})
TOPE_LOGIN = 64 * 1024
TOPE_GENERAL = TAMANO_MAXIMO + 1024 * 1024


def _rechazo(request, estado, texto):
    """Respuesta de rechazo: `{"detalle", "campos"}` en la API, texto plano fuera."""
    if not request.path.startswith(PREFIJO_API):
        return HttpResponse(
            texto, status=estado, content_type="text/plain; charset=utf-8"
        )
    from rest_framework.renderers import JSONRenderer
    from rest_framework.response import Response

    respuesta = Response({"detalle": texto, "campos": {}}, status=estado)
    respuesta.accepted_renderer = JSONRenderer()
    respuesta.accepted_media_type = "application/json"
    respuesta.renderer_context = {}
    return respuesta.render()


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

    @staticmethod
    def _texto_413(request):
        if request.path.startswith(PREFIJO_API):
            # Import diferido: la vista de la API no puede cargarse con los settings.
            from apps.visitas.api_views import PedidoDemasiadoGrande

            return str(PedidoDemasiadoGrande.default_detail)
        return "El cuerpo de la petición es demasiado grande."

    def __call__(self, request):
        if request.method == "POST":
            largo = request.META.get("CONTENT_LENGTH", "")
            if largo.isascii() and largo.isdigit():
                tope = TOPE_LOGIN if request.path in RUTAS_LOGIN else TOPE_GENERAL
                if int(largo) > tope:
                    return _rechazo(request, 413, self._texto_413(request))
            elif request.META.get("HTTP_TRANSFER_ENCODING"):
                return _rechazo(request, 411, "Se requiere Content-Length.")
        return self.get_response(request)
