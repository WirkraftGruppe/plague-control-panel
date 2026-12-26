"""Consultas compartidas de turnos: la definición única de "atrasado"."""

from django.db.models import Q

from .models import Visita

ETIQUETA_ATRASADO = ("atrasado", "Atrasado")


def condicion_atrasado(hoy):
    """Condición SQL de un turno atrasado: pendiente con fecha anterior a `hoy`.

    "Atrasado" no es un estado guardado; se deriva de estas dos columnas.
    """
    return Q(estado=Visita.Estado.PENDIENTE, programada_para__lt=hoy)


def es_atrasado(visita, hoy):
    """Versión en Python de `condicion_atrasado` para una visita ya cargada."""
    return (
        visita.estado == Visita.Estado.PENDIENTE
        and visita.programada_para is not None
        and visita.programada_para < hoy
    )
