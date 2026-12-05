import hashlib
import hmac
import json
import secrets
import time
import urllib.parse
import urllib.request
from django.conf import settings
from django.core import signing


def get_client_ip(request) -> str:
    """
    Return the visitor IP address.
    Reads X-Forwarded-For only when TRUSTED_PROXY_COUNT > 0 and selects
    the address that many hops from the right; otherwise returns REMOTE_ADDR.
    """
    trusted = max(0, int(getattr(settings, "TRUSTED_PROXY_COUNT", 0) or 0))
    remote = (request.META.get("REMOTE_ADDR") or "").strip()
    if trusted <= 0:
        return remote

    xff = request.META.get("HTTP_X_FORWARDED_FOR", "")
    if not xff:
        return remote

    parts = [p.strip() for p in xff.split(",") if p.strip()]
    if not parts:
        return remote

    idx = max(0, len(parts) - trusted)
    return parts[idx]


def hash_ip(raw_ip: str) -> str:
    """Return a salted SHA-256 hex digest of an IP address."""
    if not raw_ip:
        return ""
    salted = f"{settings.IP_HASH_SALT}:{raw_ip}".encode("utf-8")
    return hashlib.sha256(salted).hexdigest()


def generate_token() -> tuple[str, str]:
    """Return (plain_token, sha256_hex_hash). Store only the hash."""
    plain = secrets.token_urlsafe(32)
    return plain, hash_token(plain)


def hash_token(plain: str) -> str:
    return hashlib.sha256((plain or "").encode("utf-8")).hexdigest()


def verify_token(plain: str, expected_hash: str) -> bool:
    if not plain or not expected_hash:
        return False
    return hmac.compare_digest(hash_token(plain), expected_hash)


def sign_form_timestamp(now: float | None = None) -> str:
    signer = signing.TimestampSigner(salt="sourcewright-form-ts")
    ts = str(int(now if now is not None else time.time()))
    return signer.sign(ts)


def verify_form_timestamp(signed_value: str, min_seconds: int | None = None) -> bool:
    """Verify signed timestamp and enforce minimum human elapsed time."""
    if not signed_value or not isinstance(signed_value, str):
        return False
    min_age = getattr(settings, "FORM_MIN_SECONDS", 3) if min_seconds is None else min_seconds
    signer = signing.TimestampSigner(salt="sourcewright-form-ts")
    try:
        raw_ts = signer.unsign(signed_value, max_age=86400 * 7)
        issued_at = int(raw_ts)
    except (signing.BadSignature, signing.SignatureExpired, ValueError):
        return False
    elapsed = time.time() - issued_at
    return elapsed >= min_age


def verify_turnstile(token: str, remote_ip: str = "") -> bool:
    """Verify Cloudflare Turnstile token when secret key is configured."""
    secret = getattr(settings, "TURNSTILE_SECRET_KEY", "")
    if not secret:
        return True
    if not token:
        return False
    data = urllib.parse.urlencode(
        {"secret": secret, "response": token, "remoteip": remote_ip}
    ).encode("utf-8")
    req = urllib.request.Request(
        "https://challenges.cloudflare.com/turnstile/v0/siteverify",
        data=data,
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=5) as resp:
            payload = json.loads(resp.read().decode("utf-8"))
            return bool(payload.get("success"))
    except Exception:
        return False


def sanitize_sentry_event(event, hint=None):
    """Strip request bodies, cookies, headers, query strings, and user PII from Sentry events."""
    if not isinstance(event, dict):
        return event
    req = event.get("request")
    if isinstance(req, dict):
        req.pop("data", None)
        req.pop("cookies", None)
        req.pop("headers", None)
        req.pop("query_string", None)
    event.pop("user", None)
    return event

