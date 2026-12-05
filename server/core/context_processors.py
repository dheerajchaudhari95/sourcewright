import json
from django.conf import settings
from django.urls import NoReverseMatch, reverse
from django.utils.safestring import mark_safe

from .navigation import (
    FOOTER_COLUMNS,
    HIDE_HEADER_CTA_URLS,
    HIDE_STICKY_BAR_URLS,
    MOBILE_EXTRA_ITEMS,
    NAV_ITEMS,
    SITE_INFO,
)
from .security import sign_form_timestamp


def _safe_reverse(url_name: str, fragment: str = "") -> str:
    try:
        url = reverse(url_name)
    except NoReverseMatch:
        url = "/"
    return f"{url}#{fragment}" if fragment else url


def _build_organization_json_ld(site_url: str) -> str:
    addr = SITE_INFO["address"]
    payload = {
        "@context": "https://schema.org",
        "@type": "Organization",
        "name": SITE_INFO["name"],
        "url": f"{site_url}/",
        "telephone": SITE_INFO["phone_display"],
        "email": SITE_INFO["email"],
        "address": {
            "@type": "PostalAddress",
            "streetAddress": addr["street"],
            "addressLocality": addr["city"],
            "addressRegion": addr["region"],
            "postalCode": addr["postal_code"],
            "addressCountry": addr["country"],
        },
    }
    return mark_safe(json.dumps(payload, ensure_ascii=True))


def _build_sw_config_json() -> str:
    api_mode = getattr(settings, "SW_API_MODE", "live")
    if api_mode not in ("live", "mock"):
        api_mode = "live"
    payload = {
        "mode": api_mode,
        "apiBase": "/api/v1",
        "demoMode": bool(getattr(settings, "DEMO_MODE", True)),
        "consentTextVersion": getattr(settings, "PRIVACY_POLICY_VERSION", "2026-10-01"),
        "newsletterConsentVersion": "newsletter-2026-12-05",
        "formStartedAt": sign_form_timestamp(),
        "turnstileSiteKey": getattr(settings, "TURNSTILE_SITE_KEY", ""),
        "urls": {
            "contact": _safe_reverse("contact"),
            "bookingConfirmation": _safe_reverse("booking_confirmation"),
            "diagnosticIntake": _safe_reverse("diagnostic_intake"),
            "newsletterConfirmed": _safe_reverse("newsletter_confirmed"),
            "insights": _safe_reverse("insights"),
        },
    }
    return mark_safe(json.dumps(payload, ensure_ascii=True))


def site_context(request):
    """Inject navigation, chrome visibility flags, canonical URL, JSON-LD, and SW_CONFIG."""
    resolver_match = getattr(request, "resolver_match", None)
    url_name = resolver_match.url_name if resolver_match else ""
    site_url = getattr(settings, "SITE_URL", "http://127.0.0.1:8000").rstrip("/")
    canonical_url = f"{site_url}{request.path}"

    nav_items = [
        {
            "label": item["label"],
            "url": _safe_reverse(item["url_name"]),
            "is_active": url_name in item["active_for"],
            "is_mobile_active": url_name == item["url_name"],
        }
        for item in NAV_ITEMS
    ]

    mobile_extra_items = [
        {
            "label": item["label"],
            "url": _safe_reverse(item["url_name"]),
            "is_mobile_active": url_name == item["url_name"],
        }
        for item in MOBILE_EXTRA_ITEMS
    ]

    footer_columns = [
        {
            "heading": col["heading"],
            "links": [
                {
                    "label": lnk["label"],
                    "url": _safe_reverse(lnk["url_name"], lnk["fragment"]),
                }
                for lnk in col["links"]
            ],
        }
        for col in FOOTER_COLUMNS
    ]

    return {
        "SITE_URL": site_url,
        "SITE_INFO": SITE_INFO,
        "DEMO_MODE": bool(getattr(settings, "DEMO_MODE", True)),
        "TURNSTILE_SITE_KEY": getattr(settings, "TURNSTILE_SITE_KEY", ""),
        "canonical_url": canonical_url,
        "nav_items": nav_items,
        "mobile_extra_items": mobile_extra_items,
        "footer_columns": footer_columns,
        "hide_header_cta": url_name in HIDE_HEADER_CTA_URLS,
        "hide_sticky_bar": url_name in HIDE_STICKY_BAR_URLS,
        "organization_json_ld": _build_organization_json_ld(site_url),
        "sw_config_json": _build_sw_config_json(),
    }
