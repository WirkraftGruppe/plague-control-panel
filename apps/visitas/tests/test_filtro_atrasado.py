"""Filtro "Atrasado" del listado de turnos: una sola definición."""

from datetime import timedelta

from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from apps.visitas.models import Visita

from .ayudas_empresa import dos_empresas


class FiltroAtrasadoTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.a, cls.b = dos_empresas()
        cls.hoy = timezone.localdate()
        cls.url = reverse("panel:visitas:listado")
        cls.atrasada = cls._turno(cls.a, Visita.Estado.PENDIENTE, -3)
        cls.de_hoy = cls._turno(cls.a, Visita.Estado.PENDIENTE, 0)
        cls.futura = cls._turno(cls.a, Visita.Estado.PENDIENTE, 5)
        cls.abierta = cls._turno(cls.a, Visita.Estado.ABIERTA, -3)
        cls.realizada = cls._turno(cls.a, Visita.Estado.REALIZADA, -3)
        cls.cancelada = cls._turno(cls.a, Visita.Estado.CANCELADA, -3)

    @classmethod
    def _turno(cls, lado, estado, dias, empleado=None):
        return Visita.objects.create(
            sitio=lado.sitio,
            empleado=empleado or lado.empleado,
            origen=Visita.Origen.MANUAL,
            motivo_manual="Carga",
            estado=estado,
            programada_para=cls.hoy + timedelta(days=dias),
        )

    def setUp(self):
        self.client.force_login(self.a.admin)

    def _pks(self, respuesta):
        return {v.pk for v in respuesta.context["visitas"]}

    def test_filtro_solo_muestra_atrasados_con_etiqueta(self):
        respuesta = self.client.get(self.url, {"estado": "atrasado"})
        self.assertEqual(self._pks(respuesta), {self.atrasada.pk})
        self.assertTrue(all(v.atrasado for v in respuesta.context["visitas"]))
        self.assertContains(respuesta, "Atrasado")

    def test_abiertos_y_cerrados_nunca_aparecen(self):
        pks = self._pks(self.client.get(self.url, {"estado": "atrasado"}))
        for visita in (self.abierta, self.realizada, self.cancelada, self.de_hoy):
            self.assertNotIn(visita.pk, pks)

    def test_combinado_con_empleado(self):
        otro = self._turno(self.a, Visita.Estado.PENDIENTE, -1, empleado=self.a.admin)
        respuesta = self.client.get(
            self.url, {"estado": "atrasado", "empleado": self.a.empleado.pk}
        )
        self.assertEqual(self._pks(respuesta), {self.atrasada.pk})
        self.assertNotIn(otro.pk, self._pks(respuesta))

    def test_aislamiento_entre_empresas(self):
        ajena = self._turno(self.b, Visita.Estado.PENDIENTE, -2)
        respuesta = self.client.get(self.url, {"estado": "atrasado"})
        self.assertNotIn(ajena.pk, self._pks(respuesta))
        self.assertEqual(self._pks(respuesta), {self.atrasada.pk})

    def test_pendiente_incluye_atrasados(self):
        respuesta = self.client.get(self.url, {"estado": "pendiente"})
        pks = self._pks(respuesta)
        self.assertLessEqual({self.atrasada.pk, self.de_hoy.pk, self.futura.pk}, pks)
        self.assertNotIn(self.abierta.pk, pks)
        self.assertContains(self.client.get(self.url), 'value="atrasado"')
