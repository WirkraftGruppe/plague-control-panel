"""Middlewares del despliegue: caché de la API y tope del cuerpo."""

from unittest import mock

from django.core.files.uploadedfile import SimpleUploadedFile
from django.core.files.uploadhandler import TemporaryFileUploadHandler
from django.http import HttpResponse, HttpResponseNotModified
from django.http.multipartparser import MultiPartParser
from django.test import Client, RequestFactory, SimpleTestCase, modify_settings

from config.middleware import CacheControlApiMiddleware

CACHE = "config.middleware.CacheControlApiMiddleware"
TOPE = "config.middleware.TopeCuerpoMiddleware"


def _pasar(ruta, respuesta):
    pedido = RequestFactory().get(ruta)
    return CacheControlApiMiddleware(lambda request: respuesta)(pedido)


class CacheControlApiTests(SimpleTestCase):
    def test_respuesta_200_lleva_no_store(self):
        self.assertEqual(
            _pasar("/api/v1/x/", HttpResponse("ok"))["Cache-Control"], "no-store"
        )

    def test_respuesta_304_lleva_no_store(self):
        respuesta = _pasar("/api/v1/x/", HttpResponseNotModified())
        self.assertEqual(respuesta.status_code, 304)
        self.assertEqual(respuesta["Cache-Control"], "no-store")

    @modify_settings(MIDDLEWARE={"prepend": CACHE})
    def test_respuesta_4xx_lleva_no_store(self):
        respuesta = Client().get("/api/v1/no-existe/")
        self.assertEqual(respuesta.status_code, 404)
        self.assertEqual(respuesta["Cache-Control"], "no-store")

    def test_private_no_store_existente_no_se_toca(self):
        original = HttpResponse("ok", headers={"Cache-Control": "private, no-store"})
        respuesta = _pasar("/api/v1/x/", original)
        self.assertEqual(respuesta["Cache-Control"], "private, no-store")

    def test_fuera_de_la_api_no_agrega_cache_control(self):
        respuesta = _pasar("/panel/x/", HttpResponse("ok"))
        self.assertNotIn("Cache-Control", respuesta.headers)

    def test_pagina_del_panel_no_cambia_cabeceras(self):
        with modify_settings(MIDDLEWARE={"remove": CACHE}):
            sin = Client().get("/panel/ingresar/")
        with modify_settings(MIDDLEWARE={"prepend": CACHE}):
            con = Client().get("/panel/ingresar/")
        # El nonce de la CSP cambia en cada respuesta, y `Expires` y `Date` dependen
        # del segundo en que cae cada petición: no se comparan.
        for r in (sin, con):
            for cabecera in ("Content-Security-Policy", "Expires", "Date"):
                r.headers.pop(cabecera, None)
        self.assertEqual(dict(sin.headers), dict(con.headers))


@modify_settings(MIDDLEWARE={"prepend": TOPE})
class TopeCuerpoTests(SimpleTestCase):
    def _enviar(self, ruta, tamano, cliente=None):
        archivo = SimpleUploadedFile("a.bin", b"x" * tamano)
        cliente = cliente or Client(enforce_csrf_checks=True)
        return cliente.post(ruta, {"username": "u", "archivo": archivo})

    def test_login_con_archivo_de_5mb_da_4xx_sin_escribir_a_disco(self):
        with (
            mock.patch.object(MultiPartParser, "parse") as parse,
            mock.patch.object(TemporaryFileUploadHandler, "new_file") as nuevo,
        ):
            respuesta = self._enviar("/panel/ingresar/", 5 * 1024 * 1024)
        self.assertEqual(respuesta.status_code, 413)
        parse.assert_not_called()
        nuevo.assert_not_called()

    def test_admin_login_con_archivo_grande_da_4xx(self):
        respuesta = self._enviar("/admin/login/", 5 * 1024 * 1024)
        self.assertEqual(respuesta.status_code, 413)

    def test_post_bajo_el_tope_pasa(self):
        respuesta = self._enviar("/panel/ingresar/", 1024)
        self.assertNotIn(respuesta.status_code, (411, 413))

    def test_post_sin_content_length_con_transfer_encoding_da_411(self):
        respuesta = Client().post(
            "/panel/ingresar/",
            "x",
            content_type="text/plain",
            CONTENT_LENGTH="",
            HTTP_TRANSFER_ENCODING="chunked",
        )
        self.assertEqual(respuesta.status_code, 411)

    def test_api_responde_413_con_formato_de_error(self):
        respuesta = Client().post(
            "/api/v1/revisiones/",
            "x",
            content_type="text/plain",
            CONTENT_LENGTH=str(110 * 1024 * 1024),
        )
        self.assertEqual(respuesta.status_code, 413)
        self.assertEqual(
            respuesta.data,
            {"detalle": "El pedido supera el tamaño permitido.", "campos": {}},
        )
        self.assertEqual(respuesta["Content-Type"], "application/json")
