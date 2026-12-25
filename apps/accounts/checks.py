"""System checks de las cuentas."""

from django.conf import settings
from django.core.checks import Error
from django.db import DatabaseError


def usuarios_demo(app_configs=None, databases=None, **kwargs):
    """`accounts.E001`: con `DEBUG=False` no puede haber usuarios `demo-*`.

    Son cuentas de demostración con clave conocida: no deben llegar a producción.
    Con `DEBUG=True`, o sin `databases` (el comando no pidió bases), no
    consulta; si la tabla aún no existe (primer `migrate` sobre una base vacía)
    no falla. Consulta cada alias de `databases`, como los checks de Django.
    """
    if settings.DEBUG or not databases:
        return []
    from .models import User

    hay_demo = False
    for alias in databases:
        try:
            hay_demo = (
                User.objects.using(alias).filter(username__startswith="demo-").exists()
            )
        except DatabaseError:
            continue
        if hay_demo:
            break
    if not hay_demo:
        return []
    return [
        Error(
            "Existen usuarios de demostración (`demo-*`) con DEBUG=False.",
            hint="Bórrelos antes de desplegar: tienen una clave conocida.",
            id="accounts.E001",
        )
    ]
