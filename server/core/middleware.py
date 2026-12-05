import secrets
from django.conf import settings


class SecurityHeadersMiddleware:
    """Attach per-request CSP nonce, CSP Report-Only/enforcing header, Permissions-Policy, and dev no-cache."""

    PERMISSIONS_POLICY = "camera=(), microphone=(), geolocation=(), payment=()"

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        nonce = secrets.token_urlsafe(16)
        request.csp_nonce = nonce
        response = self.get_response(request)

        if "Permissions-Policy" not in response:
            response["Permissions-Policy"] = self.PERMISSIONS_POLICY

        if getattr(settings, "DEV_NO_CACHE", False) and "Cache-Control" not in response:
            response["Cache-Control"] = "no-cache"

        if getattr(settings, "CSP_ENABLED", True):
            policy = (
                "default-src 'self'; "
                f"script-src 'self' 'nonce-{nonce}'; "
                "style-src 'self' 'unsafe-inline'; "
                "img-src 'self' data:; "
                "font-src 'self'; "
                "connect-src 'self'; "
                "frame-src 'self'; "
                "base-uri 'self'; "
                "form-action 'self'; "
                "frame-ancestors 'self'; "
                "report-uri /csp-report/"
            )
            header_name = (
                "Content-Security-Policy-Report-Only"
                if getattr(settings, "CSP_REPORT_ONLY", True)
                else "Content-Security-Policy"
            )
            if header_name not in response:
                response[header_name] = policy

        return response
