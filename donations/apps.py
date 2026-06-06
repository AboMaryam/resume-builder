# donations/apps.py
from django.apps import AppConfig

class DonationsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'donations'

    def ready(self):
        # هذا السطر يستورد ملف signals لتفعيل الاتصال
        import donations.signals