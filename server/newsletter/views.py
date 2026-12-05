from django.conf import settings
from django.db import transaction
from django.http import Http404
from django.shortcuts import redirect, render
from django.urls import reverse
from django.utils import timezone
from django.utils.decorators import method_decorator
from django.views.decorators.cache import never_cache
from django.views.decorators.csrf import ensure_csrf_cookie
from rest_framework import status
from rest_framework.response import Response

from core.api_base import (
    NewsletterThrottle,
    SecureAPIView,
    sanitize_text,
    security_logger,
    validate_email_value,
)
from core.emails import send_newsletter_confirm_email
from core.security import generate_token, get_client_ip, hash_ip, hash_token
from newsletter.models import NewsletterSubscriber

NEWSLETTER_CONSENT_VERSION = "newsletter-2026-12-05"


class NewsletterSubscribeView(SecureAPIView):
    throttle_classes = [NewsletterThrottle]

    def post(self, request):
        data = request.data
        if not isinstance(data, dict):
            return Response(
                {"error": "BAD_REQUEST", "message": "Request could not be processed."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        guard_state, guard_resp = self.check_spam_guards(request, data, check_timestamp=True)
        if guard_state == "honeypot":
            return Response({"accepted": True}, status=status.HTTP_202_ACCEPTED)
        if guard_state == "rejected":
            return guard_resp

        email_ok, email_res = validate_email_value(str(data.get("email") or ""))
        if not email_ok:
            ip_h = hash_ip(get_client_ip(request))
            security_logger.warning(
                "Rejected newsletter email validation (ip_hash=%s)",
                ip_h,
            )
            return Response(
                {"error": "VALIDATION_ERROR", "message": "Enter a valid email address"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        if data.get("consent") is not True:
            return Response(
                {"error": "VALIDATION_ERROR", "fields": {"consent": "This field is required"}},
                status=status.HTTP_400_BAD_REQUEST,
            )

        consent_version = sanitize_text(
            data.get("consentTextVersion")
            or data.get("consent_text_version")
            or NEWSLETTER_CONSENT_VERSION,
            32,
        )
        now = timezone.now()
        ip_h = hash_ip(get_client_ip(request))
        is_demo = bool(getattr(settings, "DEMO_MODE", True))

        with transaction.atomic():
            existing = NewsletterSubscriber.objects.filter(email=email_res).first()
            if existing and existing.status == "confirmed":
                # Do not disclose existing confirmed subscription status or return demoConfirmUrl
                return Response({"accepted": True}, status=status.HTTP_202_ACCEPTED)

            confirm_plain, confirm_hash = generate_token()
            unsub_plain, unsub_hash = generate_token()

            if existing:
                existing.status = "pending"
                existing.confirm_token_hash = confirm_hash
                existing.unsubscribe_token_hash = unsub_hash
                existing.consent_at = now
                existing.consent_text_version = consent_version or NEWSLETTER_CONSENT_VERSION
                existing.ip_hash = ip_h
                existing.is_demo = is_demo
                existing.save()
                sub = existing
            else:
                sub = NewsletterSubscriber.objects.create(
                    email=email_res,
                    status="pending",
                    confirm_token_hash=confirm_hash,
                    unsubscribe_token_hash=unsub_hash,
                    consent_at=now,
                    consent_text_version=consent_version or NEWSLETTER_CONSENT_VERSION,
                    ip_hash=ip_h,
                    is_demo=is_demo,
                )

            if not is_demo:
                transaction.on_commit(
                    lambda: send_newsletter_confirm_email(sub, confirm_plain, unsub_plain)
                )

        resp_data = {"accepted": True}
        if is_demo:
            resp_data["demoConfirmUrl"] = reverse("newsletter_confirm", args=[confirm_plain])
        return Response(resp_data, status=status.HTTP_202_ACCEPTED)


@never_cache
def newsletter_confirm_view(request, token: str):
    token_h = hash_token(token)
    sub = NewsletterSubscriber.objects.filter(confirm_token_hash=token_h).first()
    if not sub:
        raise Http404("Invalid or expired confirmation link.")
    if sub.status != "confirmed":
        sub.status = "confirmed"
        sub.confirmed_at = timezone.now()
        sub.save(update_fields=["status", "confirmed_at"])
    return redirect("newsletter_confirmed")


@never_cache
def newsletter_unsubscribe_view(request, token: str):
    token_h = hash_token(token)
    sub = NewsletterSubscriber.objects.filter(unsubscribe_token_hash=token_h).first()
    if not sub:
        raise Http404("Invalid unsubscribe link.")
    if sub.status != "unsubscribed":
        sub.status = "unsubscribed"
        sub.save(update_fields=["status"])
    return redirect("newsletter_unsubscribed")


@ensure_csrf_cookie
def newsletter_confirmed_page(request):
    return render(
        request,
        "pages/newsletter-confirmed.html",
        {
            "meta_title": "You are subscribed | Sourcewright Advisory",
            "meta_description": "Subscription confirmed for Sourcewright Insights.",
        },
    )


@ensure_csrf_cookie
def newsletter_unsubscribed_page(request):
    return render(
        request,
        "pages/newsletter-unsubscribed.html",
        {
            "meta_title": "You have been unsubscribed | Sourcewright Advisory",
            "meta_description": "You have unsubscribed from Sourcewright Insights.",
        },
    )
