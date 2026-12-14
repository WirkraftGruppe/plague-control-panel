"""System checks de las cuentas."""

from django.conf import settings
from django.core.checks import Error
from django.db import DatabaseError


def usuarios_demo(app_configs=None, databases=None, **kwargs):
    """`accounts.E001`: con `DEBUG=False` no puede haber usuarios `demo-*`.

    Son cuentas de demostración con clave conocida: no deben llegar a producción.
    Con `DEBUG=True` no consulta; si la tabla aún no existe (primer `migrate`
    sobre una base vacía) no falla.
    """
    if settings.DEBUG:
        return []
    from .models import User

    try:
        hay_demo = User.objects.filter(username__startswith="demo-").exists()
    except DatabaseError:
        return []
    if not hay_demo:
        return []
    return [
        Error(
            "Existen usuarios de demostración (`demo-*`) con DEBUG=False.",
            hint="Bórrelos antes de desplegar: tienen una clave conocida.",
            id="accounts.E001",
        )
    ]
