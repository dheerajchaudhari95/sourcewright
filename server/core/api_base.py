import logging
import re
from django.conf import settings
from django.core.exceptions import ValidationError as DjangoValidationError
from django.core.validators import validate_email
from django.utils.decorators import method_decorator
from django.utils.html import strip_tags
from django.views.decorators.csrf import csrf_protect
from rest_framework import status
from rest_framework.exceptions import ParseError, Throttled
from rest_framework.response import Response
from rest_framework.throttling import AnonRateThrottle
from rest_framework.views import APIView

from core.security import (
    get_client_ip,
    hash_ip,
    verify_form_timestamp,
    verify_turnstile,
)

security_logger = logging.getLogger("sourcewright.security")

INDIAN_PHONE_RE = re.compile(r"^(?:\+?91|0)?\d{10}$")


class _ClientIPThrottleMixin:
    def get_ident(self, request):
        return get_client_ip(request)


class LeadsThrottle(_ClientIPThrottleMixin, AnonRateThrottle):
    scope = "leads"


class NewsletterThrottle(_ClientIPThrottleMixin, AnonRateThrottle):
    scope = "newsletter"


class IntakeThrottle(_ClientIPThrottleMixin, AnonRateThrottle):
    scope = "intake"


class FitCheckThrottle(_ClientIPThrottleMixin, AnonRateThrottle):
    scope = "fit_checks"


def sanitize_text(value, max_len: int = 200) -> str:
    if value is None:
        return ""
    if not isinstance(value, str):
        value = str(value)
    cleaned = strip_tags(value).strip()
    return cleaned[:max_len]


def normalize_and_validate_phone(raw_phone: str) -> tuple[bool, str]:
    cleaned = strip_tags(raw_phone or "").strip()
    if not cleaned:
        return False, "This field is required"
    compact = re.sub(r"[\s\-()]", "", cleaned)
    if not INDIAN_PHONE_RE.match(compact):
        return False, "Enter a valid 10-digit Indian phone number"
    return True, cleaned[:32]


def validate_email_value(raw_email: str) -> tuple[bool, str]:
    cleaned = strip_tags(raw_email or "").strip().lower()
    if not cleaned:
        return False, "This field is required"
    try:
        validate_email(cleaned)
    except DjangoValidationError:
        return False, "Enter a valid email address"
    if len(cleaned) > 254:
        return False, "Enter a valid email address"
    return True, cleaned


@method_decorator(csrf_protect, name="dispatch")
class SecureAPIView(APIView):
    """Base APIView enforcing CSRF, body size limits, and uniform error responses."""

    def initial(self, request, *args, **kwargs):
        max_bytes = getattr(settings, "API_MAX_BODY_BYTES", 65536)
        raw_len = len(request.body or b"")
        if raw_len > max_bytes:
            ip_h = hash_ip(get_client_ip(request))
            security_logger.warning(
                "Rejected oversized API payload on %s (bytes=%d, ip_hash=%s)",
                request.path,
                raw_len,
                ip_h,
            )
            raise ParseError("Payload too large.")
        super().initial(request, *args, **kwargs)

    def handle_exception(self, exc):
        if isinstance(exc, Throttled):
            ip_h = hash_ip(get_client_ip(self.request))
            security_logger.warning(
                "Rate limited on %s (ip_hash=%s)",
                self.request.path,
                ip_h,
            )
            return Response(
                {
                    "error": "RATE_LIMITED",
                    "message": "Please wait before submitting again.",
                },
                status=status.HTTP_429_TOO_MANY_REQUESTS,
            )
        if isinstance(exc, ParseError):
            ip_h = hash_ip(get_client_ip(self.request))
            security_logger.warning(
                "Rejected malformed payload on %s (ip_hash=%s)",
                self.request.path,
                ip_h,
            )
            return Response(
                {
                    "error": "BAD_REQUEST",
                    "message": "Request could not be processed.",
                },
                status=status.HTTP_400_BAD_REQUEST,
            )
        return super().handle_exception(exc)

    def check_spam_guards(self, request, data: dict, check_timestamp: bool = True):
        """
        Return ('honeypot', None) if honeypot triggered,
        ('rejected', Response) if timestamp/turnstile failed,
        or ('ok', None) if passed.
        """
        ip_h = hash_ip(get_client_ip(request))
        honeypot = data.get("website", "")
        if isinstance(honeypot, str) and honeypot.strip():
            security_logger.warning(
                "Rejected honeypot submission on %s (ip_hash=%s)",
                request.path,
                ip_h,
            )
            return "honeypot", None

        if check_timestamp:
            ts_val = data.get("formStartedAt") or data.get("form_started_at") or ""
            if not verify_form_timestamp(ts_val):
                security_logger.warning(
                    "Rejected form timing check on %s (ip_hash=%s)",
                    request.path,
                    ip_h,
                )
                return "rejected", Response(
                    {
                        "error": "BAD_REQUEST",
                        "message": "Please review your details and submit again.",
                    },
                    status=status.HTTP_400_BAD_REQUEST,
                )

        ts_token = data.get("turnstileToken") or data.get("cf-turnstile-response") or ""
        if not verify_turnstile(ts_token, get_client_ip(request)):
            security_logger.warning(
                "Rejected Turnstile verification on %s (ip_hash=%s)",
                request.path,
                ip_h,
            )
            return "rejected", Response(
                {
                    "error": "BAD_REQUEST",
                    "message": "Verification could not be completed. Please try again.",
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        return "ok", None
