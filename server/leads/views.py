import logging
from django.conf import settings
from django.utils import timezone
from django.utils.decorators import method_decorator
from django.utils.html import strip_tags
from django.views.decorators.cache import never_cache
from rest_framework import status
from rest_framework.response import Response

from core.api_base import (
    FitCheckThrottle,
    LeadsThrottle,
    SecureAPIView,
    normalize_and_validate_phone,
    sanitize_text,
    security_logger,
    validate_email_value,
)
from core.emails import send_lead_emails
from core.security import generate_token, get_client_ip, hash_ip, verify_token
from django.db import transaction
from leads.models import FitCheckResult, Lead, next_lead_reference

leads_logger = logging.getLogger("sourcewright.leads")


def validate_lead_payload(raw: dict) -> tuple[dict, dict]:
    """Validate and clean lead submission fields. Returns (cleaned, field_errors)."""
    errors = {}
    if not isinstance(raw, dict):
        return {}, {"_error": "Request could not be processed."}

    full_name = sanitize_text(raw.get("fullName") or raw.get("full_name") or "", 120)
    if not full_name:
        errors["fullName"] = "This field is required"

    company = sanitize_text(raw.get("company") or "", 160)
    if not company:
        errors["company"] = "This field is required"

    raw_phone = raw.get("phone") or ""
    phone_ok, phone_res = normalize_and_validate_phone(str(raw_phone))
    if not phone_ok:
        errors["phone"] = phone_res

    raw_email = raw.get("email") or ""
    email_ok, email_res = validate_email_value(str(raw_email))
    if not email_ok:
        errors["email"] = email_res

    consent_raw = raw.get("consent")
    if consent_raw is not True:
        errors["consent"] = "This field is required"

    role = sanitize_text(raw.get("role") or "", 120)
    city_state = sanitize_text(raw.get("cityState") or raw.get("city_state") or "", 120)
    base_message = sanitize_text(raw.get("message") or "", 4000)
    decision_facing = sanitize_text(
        raw.get("decisionFacing") or raw.get("decisionDesc") or "", 4000
    )
    if decision_facing:
        labeled = f"Decision they are facing: {decision_facing}"
        message = f"{base_message}\n\n{labeled}"[:4000] if base_message else labeled[:4000]
    else:
        message = base_message

    source = sanitize_text(raw.get("source") or "contact", 20)
    if source not in ("contact", "quick_fit", "intake"):
        source = "contact"

    consent_version = sanitize_text(
        raw.get("consentTextVersion")
        or raw.get("consent_text_version")
        or getattr(settings, "PRIVACY_POLICY_VERSION", "2026-10-01"),
        32,
    )

    cleaned = {
        "full_name": full_name,
        "role": role,
        "company": company,
        "city_state": city_state,
        "phone": phone_res if phone_ok else "",
        "email": email_res if email_ok else "",
        "message": message,
        "source": source,
        "consent_given": bool(consent_raw is True),
        "consent_text_version": consent_version or "2026-10-01",
    }
    return cleaned, errors


class LeadCreateView(SecureAPIView):
    throttle_classes = [LeadsThrottle]

    def post(self, request):
        data = request.data
        if not isinstance(data, dict):
            return Response(
                {"error": "BAD_REQUEST", "message": "Request could not be processed."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        guard_state, guard_resp = self.check_spam_guards(request, data, check_timestamp=True)
        if guard_state == "honeypot":
            fake_name = sanitize_text(data.get("fullName") or "Client", 60).split()
            return Response(
                {
                    "reference": f"SW-{timezone.now().year}-0000",
                    "confirmationToken": "accepted",
                    "firstName": fake_name[0] if fake_name else "Client",
                    "email": sanitize_text(data.get("email") or "", 254),
                },
                status=status.HTTP_201_CREATED,
            )
        if guard_state == "rejected":
            return guard_resp

        cleaned, errors = validate_lead_payload(data)
        if errors:
            ip_h = hash_ip(get_client_ip(request))
            security_logger.warning(
                "Rejected invalid lead submission (fields=%s, ip_hash=%s)",
                ",".join(sorted(errors.keys())),
                ip_h,
            )
            return Response(
                {"error": "VALIDATION_ERROR", "fields": errors},
                status=status.HTTP_400_BAD_REQUEST,
            )

        plain_token, token_hash = generate_token()
        now = timezone.now()
        ua = strip_tags(request.META.get("HTTP_USER_AGENT", ""))[:200]
        ip_h = hash_ip(get_client_ip(request))

        with transaction.atomic():
            ref = next_lead_reference(now.year)
            lead = Lead.objects.create(
                reference=ref,
                full_name=cleaned["full_name"],
                role=cleaned["role"],
                company=cleaned["company"],
                city_state=cleaned["city_state"],
                phone=cleaned["phone"],
                email=cleaned["email"],
                message=cleaned["message"],
                source=cleaned["source"],
                status="new",
                is_demo=bool(getattr(settings, "DEMO_MODE", True)),
                consent_given=True,
                consent_text_version=cleaned["consent_text_version"],
                consent_at=now,
                ip_hash=ip_h,
                user_agent=ua,
                confirmation_token_hash=token_hash,
                confirmation_email_status="pending",
            )
            transaction.on_commit(lambda: send_lead_emails(lead, plain_token))

        leads_logger.info("Lead recorded reference=%s source=%s", lead.reference, lead.source)

        return Response(
            {
                "reference": lead.reference,
                "confirmationToken": plain_token,
                "firstName": lead.first_name,
                "email": lead.email,
            },
            status=status.HTTP_201_CREATED,
        )


@method_decorator(never_cache, name="dispatch")
class ConfirmationDetailView(SecureAPIView):
    def get(self, request, reference: str):
        token = request.query_params.get("token", "")
        lead = Lead.objects.filter(reference=reference).first()
        if not lead or not verify_token(token, lead.confirmation_token_hash):
            return Response(
                {"error": "NOT_FOUND", "message": "Reference not found."},
                status=status.HTTP_404_NOT_FOUND,
            )
        return Response(
            {
                "firstName": lead.first_name,
                "email": lead.email,
                "reference": lead.reference,
            },
            status=status.HTTP_200_OK,
        )


class FitCheckCreateView(SecureAPIView):
    throttle_classes = [FitCheckThrottle]

    def post(self, request):
        data = request.data
        if not isinstance(data, dict):
            return Response(
                {"error": "BAD_REQUEST", "message": "Request could not be processed."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        answers = data.get("answers")
        result = sanitize_text(data.get("result") or "", 80)
        stages = data.get("recommendedStages") if "recommendedStages" in data else data.get("recommended_stages")

        if not isinstance(answers, dict) or not result or not isinstance(stages, list):
            return Response(
                {"error": "VALIDATION_ERROR", "message": "Invalid quick fit payload."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        allowed_q_keys = {"q1", "q2", "q3", "q4", "q5", "q6"}
        clean_answers = {
            k: sanitize_text(v, 100)
            for k, v in answers.items()
            if k in allowed_q_keys
        }
        clean_stages = [sanitize_text(s, 80) for s in stages[:6]]

        obj = FitCheckResult.objects.create(
            answers=clean_answers,
            result=result,
            recommended_stages=clean_stages,
        )
        return Response({"saved": True, "id": obj.id}, status=status.HTTP_201_CREATED)
