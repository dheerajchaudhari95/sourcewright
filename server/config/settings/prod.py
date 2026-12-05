import os
from urllib.parse import urlparse
import dj_database_url
from django.core.exceptions import ImproperlyConfigured
from .base import *  # noqa: F401,F403

DEBUG = False

if not os.environ.get("DJANGO_SECRET_KEY"):
    raise ImproperlyConfigured("DJANGO_SECRET_KEY environment variable is required in production.")
SECRET_KEY = os.environ["DJANGO_SECRET_KEY"]

_raw_site_url = os.environ.get("SITE_URL", "").strip()
if not _raw_site_url:
    raise ImproperlyConfigured("SITE_URL environment variable is required in production.")
_parsed_host = (urlparse(_raw_site_url).hostname or "").lower()
if _parsed_host in ("localhost", "127.0.0.1") or "localhost" in _raw_site_url.lower() or "127.0.0.1" in _raw_site_url:
    raise ImproperlyConfigured("SITE_URL must be a public origin in production (cannot contain localhost or 127.0.0.1).")
SITE_URL = _raw_site_url.rstrip("/")

_raw_ip_salt = os.environ.get("IP_HASH_SALT", "").strip()
if not _raw_ip_salt:
    raise ImproperlyConfigured("IP_HASH_SALT environment variable is required in production.")
IP_HASH_SALT = _raw_ip_salt

DATABASES = {
    "default": dj_database_url.config(
        default=os.environ.get("DATABASE_URL", ""),
        conn_max_age=600,
        ssl_require=env_bool("DB_SSL_REQUIRE", True),
    )
}

_redis_url = os.environ.get("REDIS_URL", "").strip()
if _redis_url:
    CACHES = {
        "default": {
            "BACKEND": "django.core.cache.backends.redis.RedisCache",
            "LOCATION": _redis_url,
        }
    }
else:
    CACHES = {
        "default": {
            "BACKEND": "django.core.cache.backends.db.DatabaseCache",
            "LOCATION": "sourcewright_cache",
        }
    }

EMAIL_BACKEND = "django.core.mail.backends.smtp.EmailBackend"

# Security headers and TLS settings (CSP deferred until remaining inline styles are extracted)
SECURE_SSL_REDIRECT = env_bool("SECURE_SSL_REDIRECT", True)
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
# Initial 1-hour HSTS duration for safe rollout before extending to 31536000 (1 year)
SECURE_HSTS_SECONDS = int(os.environ.get("SECURE_HSTS_SECONDS", "3600"))
SECURE_HSTS_INCLUDE_SUBDOMAINS = False
SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
X_FRAME_OPTIONS = "SAMEORIGIN"
SECURE_REFERRER_POLICY = "strict-origin-when-cross-origin"
SECURE_CONTENT_TYPE_NOSNIFF = True

STORAGES = {
    "default": {
        "BACKEND": "django.core.files.storage.FileSystemStorage",
    },
    "staticfiles": {
        "BACKEND": "whitenoise.storage.CompressedManifestStaticFilesStorage",
    },
}
