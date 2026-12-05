import json
import logging
from urllib.parse import urlencode
from django.conf import settings
from django.core.mail import EmailMultiAlternatives
from django.core.mail.backends.console import EmailBackend as ConsoleEmailBackend
from django.template.loader import render_to_string

from intake.formatters import format_intake_sections

logger = logging.getLogger("sourcewright.email")


def _firm_context() -> dict:
    street = getattr(settings, "FIRM_ADDRESS_STREET", "Hindon Business Centre")
    city = getattr(settings, "FIRM_ADDRESS_CITY", "Ghaziabad")
    region = getattr(settings, "FIRM_ADDRESS_REGION", "Uttar Pradesh")
    postal = getattr(settings, "FIRM_ADDRESS_POSTAL_CODE", "201002")
    return {
        "name": getattr(settings, "FIRM_NAME", "Sourcewright Advisory Pvt. Ltd."),
        "brand": getattr(settings, "FIRM_BRAND", "Sourcewright"),
        "email": getattr(settings, "FIRM_EMAIL", "hello@sourcewright.in"),
        "phone_display": getattr(settings, "FIRM_PHONE_DISPLAY", "+91 98100 00000"),
        "address_line": f"{street}, {city}, {region} {postal}",
        "disclosure": getattr(
            settings,
            "FIRM_DISCLOSURE",
            "Concept project for an academic assignment. Firm, people, clients and figures are fictional.",
        ),
    }


def _dispatch_message(subject: str, text_body: str, html_body: str, recipients: list[str]) -> bool:
    """Send email via configured backend in live mode, or console backend in DEMO_MODE."""
    if not recipients:
        return False
    msg = EmailMultiAlternatives(
        subject=subject,
        body=text_body,
        from_email=settings.DEFAULT_FROM_EMAIL,
        to=recipients,
    )
    msg.attach_alternative(html_body, "text/html")

    if getattr(settings, "DEMO_MODE", True):
        ConsoleEmailBackend().send_messages([msg])
        return True

    msg.send(fail_silently=False)
    return True


def send_lead_emails(lead, plain_token: str) -> None:
    """Send visitor confirmation (when permitted) and team notification emails."""
    from leads.models import Lead

    site_url = settings.SITE_URL.rstrip("/")
    qs = urlencode({"ref": lead.reference, "token": plain_token})
    intake_url = f"{site_url}/diagnostic-intake/?{qs}"
    admin_url = f"{site_url}/{settings.ADMIN_URL_PATH}leads/lead/{lead.pk}/change/"

    visitor_ctx = {
        "first_name": lead.first_name,
        "reference": lead.reference,
        "intake_url": intake_url,
        "firm": _firm_context(),
    }
    team_ctx = {
        "lead": lead,
        "admin_url": admin_url,
        "firm": _firm_context(),
    }

    visitor_status = "pending"
    try:
        if getattr(settings, "DEMO_MODE", True):
            text_body = render_to_string("emails/lead_visitor.txt", visitor_ctx)
            html_body = render_to_string("emails/lead_visitor.html", visitor_ctx)
            _dispatch_message(f"We have your request, {lead.reference}", text_body, html_body, [lead.email])
            visitor_status = "logged_demo"
        elif getattr(settings, "EMAIL_SEND_TO_VISITORS", False):
            text_body = render_to_string("emails/lead_visitor.txt", visitor_ctx)
            html_body = render_to_string("emails/lead_visitor.html", visitor_ctx)
            _dispatch_message(f"We have your request, {lead.reference}", text_body, html_body, [lead.email])
            visitor_status = "sent"
        else:
            visitor_status = "skipped_visitor"
    except Exception as exc:
        logger.error("Failed to send visitor confirmation email for %s: %s", lead.reference, exc)
        visitor_status = "failed"

    Lead.objects.filter(pk=lead.pk).update(confirmation_email_status=visitor_status)

    notify_list = getattr(settings, "LEAD_NOTIFY_EMAILS", [])
    if notify_list:
        try:
            text_body = render_to_string("emails/lead_team.txt", team_ctx)
            html_body = render_to_string("emails/lead_team.html", team_ctx)
            _dispatch_message(
                f"New request {lead.reference}: {lead.company}",
                text_body,
                html_body,
                notify_list,
            )
        except Exception as exc:
            logger.error("Failed to send team lead email for %s: %s", lead.reference, exc)


def send_newsletter_confirm_email(subscriber, confirm_token: str, unsubscribe_token: str) -> None:
    """Send double-opt-in confirmation email (console in DEMO_MODE)."""
    site_url = settings.SITE_URL.rstrip("/")
    ctx = {
        "confirm_url": f"{site_url}/newsletter/confirm/{confirm_token}/",
        "unsubscribe_url": f"{site_url}/newsletter/unsubscribe/{unsubscribe_token}/",
        "firm": _firm_context(),
    }
    try:
        text_body = render_to_string("emails/newsletter_confirm.txt", ctx)
        html_body = render_to_string("emails/newsletter_confirm.html", ctx)
        _dispatch_message("Confirm your subscription", text_body, html_body, [subscriber.email])
    except Exception as exc:
        logger.error("Failed to send newsletter confirm email: %s", exc)


def send_intake_team_email(draft) -> None:
    """Send team notification when diagnostic intake is finalized."""
    notify_list = getattr(settings, "LEAD_NOTIFY_EMAILS", [])
    if not notify_list:
        return
    site_url = settings.SITE_URL.rstrip("/")
    ref = draft.lead.reference if draft.lead else "Unlinked"
    lead_summary = f"{draft.lead.full_name} ({draft.lead.company})" if draft.lead else "None"
    admin_url = f"{site_url}/{settings.ADMIN_URL_PATH}intake/intakedraft/{draft.pk}/change/"
    ctx = {
        "draft": draft,
        "reference": ref,
        "lead_summary": lead_summary,
        "skipped_steps": ", ".join(str(s) for s in (draft.skipped_steps or [])) or "None",
        "sections": format_intake_sections(draft),
        "admin_url": admin_url,
        "firm": _firm_context(),
    }
    try:
        text_body = render_to_string("emails/intake_team.txt", ctx)
        html_body = render_to_string("emails/intake_team.html", ctx)
        _dispatch_message(f"Diagnostic intake submitted: {ref}", text_body, html_body, notify_list)
    except Exception as exc:
        logger.error("Failed to send intake notification email for %s: %s", ref, exc)
