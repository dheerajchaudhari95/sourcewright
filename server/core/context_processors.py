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


def get_site_info() -> dict:
    """Build firm identity and contact metadata dynamically from settings.FIRM_*."""
    info = dict(SITE_INFO)
    firm_name = getattr(settings, "FIRM_NAME", SITE_INFO["name"])
    firm_email = getattr(settings, "FIRM_EMAIL", SITE_INFO["email"])
    info.update(
        {
            "name": firm_name,
            "brand": getattr(settings, "FIRM_BRAND", SITE_INFO["brand"]),
            "fictional_notice": getattr(settings, "FIRM_DISCLOSURE", SITE_INFO["fictional_notice"]),
            "phone_display": getattr(settings, "FIRM_PHONE_DISPLAY", SITE_INFO["phone_display"]),
            "phone_href": getattr(settings, "FIRM_PHONE_HREF", SITE_INFO["phone_href"]),
            "whatsapp_href": getattr(settings, "FIRM_WHATSAPP_HREF", SITE_INFO["whatsapp_href"]),
            "email": firm_email,
            "email_href": f"mailto:{firm_email}",
            "address": {
                "name": firm_name,
                "street": getattr(settings, "FIRM_ADDRESS_STREET", SITE_INFO["address"]["street"]),
                "city": getattr(settings, "FIRM_ADDRESS_CITY", SITE_INFO["address"]["city"]),
                "region": getattr(settings, "FIRM_ADDRESS_REGION", SITE_INFO["address"]["region"]),
                "postal_code": getattr(settings, "FIRM_ADDRESS_POSTAL_CODE", SITE_INFO["address"]["postal_code"]),
                "country": getattr(settings, "FIRM_ADDRESS_COUNTRY", SITE_INFO["address"]["country"]),
            },
            "copyright": getattr(settings, "FIRM_COPYRIGHT", SITE_INFO["copyright"]),
        }
    )
    return info


def _build_organization_json_ld(site_url: str, site_info: dict) -> str:
    addr = site_info["address"]
    payload = {
        "@context": "https://schema.org",
        "@type": "Organization",
        "name": site_info["name"],
        "url": f"{site_url}/",
        "telephone": site_info["phone_display"],
        "email": site_info["email"],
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


def _build_sw_config_json(site_info: dict) -> str:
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
        "firm": {
            "name": site_info["name"],
            "email": site_info["email"],
            "phoneDisplay": site_info["phone_display"],
            "phoneHref": site_info["phone_href"],
        },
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
    """Inject navigation, chrome visibility flags, canonical URL, JSON-LD, CSP nonce, and SW_CONFIG."""
    resolver_match = getattr(request, "resolver_match", None)
    url_name = resolver_match.url_name if resolver_match else ""
    site_url = getattr(settings, "SITE_URL", "http://127.0.0.1:8000").rstrip("/")
    canonical_url = f"{site_url}{request.path}"
    site_info = get_site_info()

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
        "SITE_INFO": site_info,
        "DEMO_MODE": bool(getattr(settings, "DEMO_MODE", True)),
        "TURNSTILE_SITE_KEY": getattr(settings, "TURNSTILE_SITE_KEY", ""),
        "csp_nonce": getattr(request, "csp_nonce", ""),
        "canonical_url": canonical_url,
        "nav_items": nav_items,
        "mobile_extra_items": mobile_extra_items,
        "footer_columns": footer_columns,
        "hide_header_cta": url_name in HIDE_HEADER_CTA_URLS,
        "hide_sticky_bar": url_name in HIDE_STICKY_BAR_URLS,
        "organization_json_ld": _build_organization_json_ld(site_url, site_info),
        "sw_config_json": _build_sw_config_json(site_info),
    }
