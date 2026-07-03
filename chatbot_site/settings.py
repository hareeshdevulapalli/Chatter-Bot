"""
Django settings for chatbot_site project.

This project only runs a terminal management command (no web server, admin
site, authentication, or templates), so the settings below are trimmed down
to what that actually requires: the ORM (for ChatterBot's Django storage
adapter) and the two apps that provide it.
"""

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = "django-insecure-)^g3y%y5x_@uti=h3_du#0=n#)fiif=b7l8@0=%)051)39jhae"

DEBUG = True

ALLOWED_HOSTS = []


# Application definition

INSTALLED_APPS = [
    "django.contrib.contenttypes",
    # ChatterBot's own app: stores trained statements/responses via Django's ORM.
    "chatterbot.ext.django_chatterbot",
    # Our app: exposes the terminal chat client as a management command.
    "terminalbot",
]


# Database
# https://docs.djangoproject.com/en/6.0/ref/settings/#databases

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}


# Internationalization
# https://docs.djangoproject.com/en/6.0/topics/i18n/

LANGUAGE_CODE = "en-us"

TIME_ZONE = "UTC"

USE_I18N = True

USE_TZ = True


# Default primary key field type
# https://docs.djangoproject.com/en/6.0/ref/settings/#default-auto-field

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"


# ChatterBot configuration
# The bot's learned statements are persisted through Django's ORM
# (see chatterbot.ext.django_chatterbot in INSTALLED_APPS above), so the
# same "db.sqlite3" database that Django manages also stores conversation data.
CHATTERBOT = {
    "name": "CampusBot",
    "storage_adapter": "chatterbot.storage.DjangoStorageAdapter",
    "logic_adapters": [
        "chatterbot.logic.BestMatch",
    ],
}
