import json
import logging
from urllib.parse import urlparse

from django.conf import settings
from django.db import connection
from django.http import JsonResponse
from django.utils.decorators import method_decorator
from django.views.decorators.cache import never_cache
from django.views.decorators.csrf import csrf_exempt
from rest_framework import status
from rest_framework.exceptions import Throttled
from rest_framework.parsers import JSONParser
from rest_framework.response import Response
from rest_framework.throttling import AnonRateThrottle
from rest_framework.views import APIView

from core.api_base import _ClientIPThrottleMixin, sanitize_text
from core.security import get_client_ip, hash_ip

security_logger = logging.getLogger("sourcewright.security")


class CspReportThrottle(_ClientIPThrottleMixin, AnonRateThrottle):
    scope = "csp_report"


class CspReportJSONParser(JSONParser):
    """Accept standard application/csp-report and application/reports+json media types."""

    media_type = "*/*"


def _strip_uri_query(raw_uri: str) -> str:
    if not raw_uri or not isinstance(raw_uri, str):
        return ""
    raw_uri = raw_uri.strip()
    if raw_uri in ("inline", "eval", "self", "data", "blob"):
        return raw_uri
    parsed = urlparse(raw_uri)
    if parsed.scheme and parsed.netloc:
        return sanitize_text(f"{parsed.scheme}://{parsed.netloc}{parsed.path}", 200)
    return sanitize_text(parsed.path or raw_uri.split("?")[0], 200)


@never_cache
def healthz_view(request):
    """Lightweight liveness/readiness check verifying database connectivity."""
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
            cursor.fetchone()
    except Exception:
        return JsonResponse({"status": "error"}, status=503)
    return JsonResponse({"status": "ok"}, status=200)


@method_decorator(csrf_exempt, name="dispatch")
class CspReportView(APIView):
    """Receive CSP violation reports and log directive + blocked URI without PII."""

    authentication_classes = []
    throttle_classes = [CspReportThrottle]
    parser_classes = [CspReportJSONParser]

    def handle_exception(self, exc):
        if isinstance(exc, Throttled):
            ip_h = hash_ip(get_client_ip(self.request))
            security_logger.warning("Rate limited on %s (ip_hash=%s)", self.request.path, ip_h)
            return Response({"error": "RATE_LIMITED"}, status=status.HTTP_429_TOO_MANY_REQUESTS)
        return Response(status=status.HTTP_204_NO_CONTENT)

    def post(self, request):
        max_bytes = getattr(settings, "API_MAX_BODY_BYTES", 65536)
        if len(request.body or b"") > max_bytes:
            return Response({"error": "PAYLOAD_TOO_LARGE"}, status=status.HTTP_400_BAD_REQUEST)

        try:
            payload = json.loads((request.body or b"{}").decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError):
            return Response(status=status.HTTP_204_NO_CONTENT)

        reports = []
        if isinstance(payload, dict):
            if isinstance(payload.get("csp-report"), dict):
                reports.append(payload["csp-report"])
            elif isinstance(payload.get("body"), dict):
                reports.append(payload["body"])
        elif isinstance(payload, list):
            for entry in payload[:5]:
                if isinstance(entry, dict) and isinstance(entry.get("body"), dict):
                    reports.append(entry["body"])

        for rep in reports:
            directive = sanitize_text(
                rep.get("violated-directive") or rep.get("effective-directive") or rep.get("effectiveDirective") or "",
                120,
            )
            blocked_uri = _strip_uri_query(
                rep.get("blocked-uri") or rep.get("blockedURL") or ""
            )
            if directive or blocked_uri:
                security_logger.warning(
                    "CSP violation: directive=%s blocked_uri=%s",
                    directive or "unknown",
                    blocked_uri or "unknown",
                )

        return Response(status=status.HTTP_204_NO_CONTENT)
