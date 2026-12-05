import os
from .base import *  # noqa: F401,F403

DEBUG = True
SECRET_KEY = os.environ.get("DJANGO_SECRET_KEY", "dev-only-insecure-secret-key")
ALLOWED_HOSTS = ["localhost", "127.0.0.1", "testserver"]
ALLOW_STYLEGUIDE = True
SITE_URL = os.environ.get("SITE_URL", "http://127.0.0.1:8000").rstrip("/")
EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"

def _dev_no_cache_headers(headers, path, url):
    headers["Cache-Control"] = "no-cache"


# Ensure dev static assets and pages always revalidate without stale browser cache
DEV_NO_CACHE = True
INSTALLED_APPS = ["whitenoise.runserver_nostatic", *INSTALLED_APPS]  # noqa: F405
WHITENOISE_USE_FINDERS = True
WHITENOISE_AUTOREFRESH = True
WHITENOISE_MAX_AGE = 0
WHITENOISE_ADD_HEADERS_FUNCTION = _dev_no_cache_headers

CACHES = {
    "default": {
        "BACKEND": "django.core.cache.backends.locmem.LocMemCache",
        "LOCATION": "sourcewright-dev",
    }
}
