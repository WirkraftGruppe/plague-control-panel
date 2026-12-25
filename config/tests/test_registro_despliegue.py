"""Filtro de logging: claves nuevas del despliegue y claves inocuas."""

import logging

from django.test import SimpleTestCase

from config.registro import FiltroDatosPersonales


def _filtrar(datos):
    r = logging.LogRecord("t", logging.INFO, __file__, 1, "%(a)s", (datos,), None)
    FiltroDatosPersonales().filter(r)
    return r.args


class FiltroDespliegueTests(SimpleTestCase):
    def test_oculta_coordenadas_cookie_sesion_y_telefono(self):
        claves = [
            "lat",
            "lng",
            "latitude",
            "longitude",
            "HTTP_COOKIE",
            "cookie",
            "session",
            "sessionid",
            "session_key",
            "teléfono",
            "dni",
            "cuil",
            "new_password1",
            "csrfmiddlewaretoken",
            "contrasena",
            "access",
            "refresh",
            "access_token",
        ]
        salida = _filtrar({k: "dato" for k in claves})
        for clave in claves:
            self.assertEqual(salida[clave], "[oculto]", clave)

    def test_no_oculta_claves_inocuas(self):
        claves = ["access_count", "secretaria", "circuito", "nombre", "latencia"]
        salida = _filtrar({k: "visible" for k in claves})
        for clave in claves:
            self.assertEqual(salida[clave], "visible", clave)

    def test_oculta_claves_compuestas_que_ya_ocultaba(self):
        claves = [
            "access_key",
            "clientSecret",
            "apiToken",
            "clienteCuit",
            "numerocuit",
            "access_jwt",
            "refresh_jwt",
            "secretaria_token",
        ]
        salida = _filtrar({k: "dato" for k in claves})
        for clave in claves:
            self.assertEqual(salida[clave], "[oculto]", clave)
