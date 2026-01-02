from django.apps import AppConfig



class AccountsConfig(AppConfig):
    """
    Configuration for the accounts app (custom user and roles).
    """
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'accounts'
