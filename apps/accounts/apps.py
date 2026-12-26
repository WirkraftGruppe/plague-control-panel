from django.apps import AppConfig
from django.core.checks import Tags, register


class AccountsConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "apps.accounts"
    verbose_name = "Cuentas"

    def ready(self):
        from .checks import usuarios_demo

        # `Tags.database`: solo corre cuando el comando pasa `databases`.
        register(usuarios_demo, Tags.database)
