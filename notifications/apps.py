from django.apps import AppConfig
from django.conf import settings
import firebase_admin
from firebase_admin import credentials

class NotificationsConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "notifications"

    def ready(self):
        if not firebase_admin._apps:
            try:
                if settings.FIREBASE_CREDENTIALS_FILE:
                    cred = credentials.Certificate(settings.FIREBASE_CREDENTIALS_FILE)
                    firebase_admin.initialize_app(cred)
                else:
                    firebase_admin.initialize_app()
            except Exception:
                pass
