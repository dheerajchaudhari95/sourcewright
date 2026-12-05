import os
from urllib.parse import urlparse
import dj_database_url
from django.core.exceptions import ImproperlyConfigured
from core.security import sanitize_sentry_event
from .base import *  # noqa: F401,F403

DEBUG = False

_DISALLOWED_SECRETS = {
    "",
    "dev-only-insecure-secret-key",
    "replace-with-a-long-random-secret-key",
}
_raw_secret = os.environ.get("DJANGO_SECRET_KEY", "").strip()
if _raw_secret in _DISALLOWED_SECRETS:
    raise ImproperlyConfigured(
        "DJANGO_SECRET_KEY must be set to a unique non-development secret in production."
    )
SECRET_KEY = _raw_secret

_raw_site_url = (
    os.environ.get("SITE_URL", "").strip()
    or os.environ.get("RENDER_EXTERNAL_URL", "").strip()
)
if not _raw_site_url:
    raise ImproperlyConfigured(
        "SITE_URL (or RENDER_EXTERNAL_URL on Render) environment variable is required in production."
    )
_parsed_site = urlparse(_raw_site_url)
_parsed_host = (_parsed_site.hostname or "").lower()
if (
    _parsed_host in ("localhost", "127.0.0.1")
    or "localhost" in _raw_site_url.lower()
    or "127.0.0.1" in _raw_site_url
):
    raise ImproperlyConfigured(
        "SITE_URL must be a public origin in production (cannot contain localhost or 127.0.0.1)."
    )
SITE_URL = _raw_site_url.rstrip("/")

_DISALLOWED_SALTS = {
    "",
    "dev-only-ip-hash-salt",
    "replace-with-a-random-ip-salt",
}
_raw_ip_salt = os.environ.get("IP_HASH_SALT", "").strip()
if _raw_ip_salt in _DISALLOWED_SALTS:
    raise ImproperlyConfigured(
        "IP_HASH_SALT must be set to a unique non-development value in production."
    )
IP_HASH_SALT = _raw_ip_salt

ALLOWED_HOSTS = env_list("DJANGO_ALLOWED_HOSTS", "")
_render_hostname = os.environ.get("RENDER_EXTERNAL_HOSTNAME", "").strip()
if _render_hostname and _render_hostname not in ALLOWED_HOSTS:
    ALLOWED_HOSTS.append(_render_hostname)

_site_origin = (
    f"{_parsed_site.scheme}://{_parsed_site.netloc}"
    if _parsed_site.scheme and _parsed_site.netloc
    else ""
)
CSRF_TRUSTED_ORIGINS = [o for o in env_list("DJANGO_CSRF_TRUSTED_ORIGINS", "") if o]
if _site_origin and _site_origin not in CSRF_TRUSTED_ORIGINS:
    CSRF_TRUSTED_ORIGINS.append(_site_origin)
if _render_hostname:
    _render_origin = f"https://{_render_hostname}"
    if _render_origin not in CSRF_TRUSTED_ORIGINS:
        CSRF_TRUSTED_ORIGINS.append(_render_origin)

_raw_db_url = os.environ.get("DATABASE_URL", "").strip()
_parsed_db = urlparse(_raw_db_url) if _raw_db_url else None
_db_is_local = (
    not _raw_db_url
    or (_parsed_db.scheme or "").startswith("sqlite")
    or (_parsed_db.hostname or "").lower() in ("localhost", "127.0.0.1", "::1", "")
)
_db_ssl_require = False if _db_is_local else env_bool("DB_SSL_REQUIRE", True)

DATABASES = {
    "default": dj_database_url.config(
        default=_raw_db_url or f"sqlite:///{BASE_DIR / 'db.sqlite3'}",
        conn_max_age=60,
        conn_health_checks=True,
        ssl_require=_db_ssl_require,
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

EMAIL_BACKEND = os.environ.get("EMAIL_BACKEND", "django.core.mail.backends.smtp.EmailBackend").strip()
if EMAIL_BACKEND.startswith("anymail."):
    if "anymail" not in INSTALLED_APPS:
        INSTALLED_APPS = [*INSTALLED_APPS, "anymail"]
    ANYMAIL = {}
    if os.environ.get("RESEND_API_KEY"):
        ANYMAIL["RESEND_API_KEY"] = os.environ["RESEND_API_KEY"].strip()
    if os.environ.get("BREVO_API_KEY"):
        ANYMAIL["BREVO_API_KEY"] = os.environ["BREVO_API_KEY"].strip()

# Security headers and TLS settings
SECURE_SSL_REDIRECT = env_bool("SECURE_SSL_REDIRECT", True)
# Render internal health checks use plain HTTP without X-Forwarded-Proto
SECURE_REDIRECT_EXEMPT = [r"^healthz/$"]
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
# Initial 1-hour HSTS duration for safe rollout before extending to 31536000 (1 year)
SECURE_HSTS_SECONDS = int(os.environ.get("SECURE_HSTS_SECONDS", "3600"))
SECURE_HSTS_INCLUDE_SUBDOMAINS = False
SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
X_FRAME_OPTIONS = "SAMEORIGIN"
SECURE_REFERRER_POLICY = "strict-origin-when-cross-origin"
SECURE_CONTENT_TYPE_NOSNIFF = True

CSP_ENABLED = True
CSP_REPORT_ONLY = env_bool("CSP_REPORT_ONLY", True)

STORAGES = {
    "default": {
        "BACKEND": "django.core.files.storage.FileSystemStorage",
    },
    "staticfiles": {
        "BACKEND": "whitenoise.storage.CompressedManifestStaticFilesStorage",
    },
}

_sentry_dsn = os.environ.get("SENTRY_DSN", "").strip()
if _sentry_dsn:
    import sentry_sdk
    from sentry_sdk.integrations.django import DjangoIntegration

    sentry_sdk.init(
        dsn=_sentry_dsn,
        integrations=[DjangoIntegration()],
        send_default_pii=False,
        before_send=sanitize_sentry_event,
    )
