import os
from pathlib import Path
from dotenv import load_dotenv
import dj_database_url

BASE_DIR = Path(__file__).resolve().parent.parent.parent
REPO_ROOT = BASE_DIR.parent

for env_path in (BASE_DIR / ".env", REPO_ROOT / ".env"):
    if env_path.exists():
        load_dotenv(env_path)
        break


def env_bool(name: str, default: bool = False) -> bool:
    val = os.environ.get(name)
    if val is None:
        return default
    return val.strip().lower() in ("1", "true", "yes", "on")


def env_list(name: str, default: str = "") -> list[str]:
    raw = os.environ.get(name, default)
    return [item.strip() for item in raw.split(",") if item.strip()]


SECRET_KEY = os.environ.get("DJANGO_SECRET_KEY", "dev-only-insecure-secret-key")
DEBUG = env_bool("DJANGO_DEBUG", False)
ALLOWED_HOSTS = env_list("DJANGO_ALLOWED_HOSTS", "localhost,127.0.0.1")

SITE_URL = os.environ.get("SITE_URL", "http://127.0.0.1:8000").rstrip("/")
ALLOW_STYLEGUIDE = env_bool("ALLOW_STYLEGUIDE", False)

# Operational & privacy settings
DEMO_MODE = env_bool("DEMO_MODE", True)
SW_API_MODE = os.environ.get("SW_API_MODE", "live").strip().lower() or "live"
PRIVACY_POLICY_VERSION = os.environ.get("PRIVACY_POLICY_VERSION", "2026-10-01").strip()
DATA_RETENTION_MONTHS = int(os.environ.get("DATA_RETENTION_MONTHS", "24"))
IP_HASH_SALT = os.environ.get("IP_HASH_SALT", "dev-only-ip-hash-salt")
TRUSTED_PROXY_COUNT = int(os.environ.get("TRUSTED_PROXY_COUNT", "0"))

ADMIN_URL_PATH = os.environ.get("ADMIN_URL_PATH", "manage/").lstrip("/")
if ADMIN_URL_PATH and not ADMIN_URL_PATH.endswith("/"):
    ADMIN_URL_PATH += "/"

# Centralized firm contact details (used by footer, JSON-LD, emails, and JS config)
FIRM_NAME = os.environ.get("FIRM_NAME", "Sourcewright Advisory Pvt. Ltd.")
FIRM_BRAND = os.environ.get("FIRM_BRAND", "Sourcewright")
FIRM_EMAIL = os.environ.get("FIRM_EMAIL", "hello@sourcewright.in")
FIRM_PHONE_DISPLAY = os.environ.get("FIRM_PHONE_DISPLAY", "+91 98100 00000")
FIRM_PHONE_HREF = os.environ.get("FIRM_PHONE_HREF", "tel:+919810000000")
FIRM_WHATSAPP_HREF = os.environ.get("FIRM_WHATSAPP_HREF", "https://wa.me/919810000000")
FIRM_ADDRESS_STREET = os.environ.get("FIRM_ADDRESS_STREET", "Hindon Business Centre")
FIRM_ADDRESS_CITY = os.environ.get("FIRM_ADDRESS_CITY", "Ghaziabad")
FIRM_ADDRESS_REGION = os.environ.get("FIRM_ADDRESS_REGION", "Uttar Pradesh")
FIRM_ADDRESS_POSTAL_CODE = os.environ.get("FIRM_ADDRESS_POSTAL_CODE", "201002")
FIRM_ADDRESS_COUNTRY = os.environ.get("FIRM_ADDRESS_COUNTRY", "IN")
FIRM_DISCLOSURE = os.environ.get(
    "FIRM_DISCLOSURE",
    "Concept project for an academic assignment. Firm, people, clients and figures are fictional.",
)
FIRM_COPYRIGHT = os.environ.get("FIRM_COPYRIGHT", f"2026 {FIRM_NAME} All rights reserved.")

# Email settings
LEAD_NOTIFY_EMAILS = env_list("LEAD_NOTIFY_EMAILS", FIRM_EMAIL)
DEFAULT_FROM_EMAIL = os.environ.get("DEFAULT_FROM_EMAIL", f"{FIRM_BRAND} Advisory <{FIRM_EMAIL}>")
EMAIL_HOST = os.environ.get("EMAIL_HOST", "")
EMAIL_PORT = int(os.environ.get("EMAIL_PORT", "587"))
EMAIL_HOST_USER = os.environ.get("EMAIL_HOST_USER", "")
EMAIL_HOST_PASSWORD = os.environ.get("EMAIL_HOST_PASSWORD", "")
EMAIL_USE_TLS = env_bool("EMAIL_USE_TLS", True)
# Never send external visitor emails while DEMO_MODE is active
EMAIL_SEND_TO_VISITORS = False if DEMO_MODE else env_bool("EMAIL_SEND_TO_VISITORS", False)

# Content-Security-Policy (Report-Only by default; set CSP_REPORT_ONLY=False after verifying reports)
CSP_ENABLED = True
CSP_REPORT_ONLY = env_bool("CSP_REPORT_ONLY", True)
DEV_NO_CACHE = False

# Spam protection settings
TURNSTILE_SITE_KEY = os.environ.get("TURNSTILE_SITE_KEY", "").strip()
TURNSTILE_SECRET_KEY = os.environ.get("TURNSTILE_SECRET_KEY", "").strip()
FORM_MIN_SECONDS = 3
API_MAX_BODY_BYTES = 65536

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "django.contrib.sitemaps",
    "rest_framework",
    "core",
    "pages",
    "leads",
    "newsletter",
    "intake",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "whitenoise.middleware.WhiteNoiseMiddleware",
    "core.middleware.SecurityHeadersMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "config.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
                "core.context_processors.site_context",
            ],
        },
    },
]

WSGI_APPLICATION = "config.wsgi.application"
ASGI_APPLICATION = "config.asgi.application"

DATABASES = {
    "default": dj_database_url.config(
        default=f"sqlite:///{BASE_DIR / 'db.sqlite3'}",
        conn_max_age=600,
    )
}

REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": [
        "rest_framework.authentication.SessionAuthentication",
    ],
    "DEFAULT_RENDERER_CLASSES": [
        "rest_framework.renderers.JSONRenderer",
    ],
    "DEFAULT_PARSER_CLASSES": [
        "rest_framework.parsers.JSONParser",
    ],
    "NUM_PROXIES": TRUSTED_PROXY_COUNT if TRUSTED_PROXY_COUNT > 0 else None,
    "DEFAULT_THROTTLE_RATES": {
        "leads": os.environ.get("THROTTLE_LEADS", "5/hour"),
        "newsletter": os.environ.get("THROTTLE_NEWSLETTER", "5/hour"),
        "intake": os.environ.get("THROTTLE_INTAKE", "120/hour"),
        "fit_checks": os.environ.get("THROTTLE_FIT_CHECKS", "60/hour"),
        "csp_report": os.environ.get("THROTTLE_CSP_REPORT", "60/minute"),
    },
}

LANGUAGE_CODE = "en-in"
TIME_ZONE = "Asia/Kolkata"
USE_I18N = True
USE_TZ = True

STATIC_URL = "/static/"
STATICFILES_DIRS = [BASE_DIR / "static"]
STATIC_ROOT = BASE_DIR / "staticfiles"

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

# Allow same-origin ?embed=1 preview iframes on overview pages
X_FRAME_OPTIONS = "SAMEORIGIN"
SECURE_REFERRER_POLICY = "strict-origin-when-cross-origin"

LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {
        "json": {
            "()": "core.logging.JsonConsoleFormatter",
        },
    },
    "handlers": {
        "console": {
            "class": "logging.StreamHandler",
            "formatter": "json",
        },
    },
    "root": {
        "handlers": ["console"],
        "level": "INFO",
    },
    "loggers": {
        "django": {
            "handlers": ["console"],
            "level": "INFO",
            "propagate": False,
        },
        "sourcewright": {
            "handlers": ["console"],
            "level": "INFO",
            "propagate": False,
        },
    },
}
