from django.conf import settings
from django.db import transaction
from django.utils import timezone
from django.utils.html import strip_tags
from rest_framework import status
from rest_framework.response import Response

from core.api_base import IntakeThrottle, SecureAPIView, sanitize_text, security_logger
from core.emails import send_intake_team_email
from core.security import generate_token, get_client_ip, hash_ip, verify_token
from intake.models import IntakeDraft
from leads.models import Lead, next_lead_reference
from leads.views import validate_lead_payload


def _get_authorized_draft(request, draft_id):
    token = request.headers.get("X-Resume-Token", "") or request.query_params.get("token", "")
    draft = IntakeDraft.objects.filter(draft_id=draft_id).first()
    if not draft or not verify_token(token, draft.resume_token_hash):
        return None
    return draft


def _sanitize_json_value(val):
    if isinstance(val, str):
        return strip_tags(val)[:1000]
    if isinstance(val, list):
        return [_sanitize_json_value(item) for item in val[:50]]
    if isinstance(val, dict):
        return {sanitize_text(str(k), 100): _sanitize_json_value(v) for k, v in list(val.items())[:100]}
    if isinstance(val, (int, float, bool)) or val is None:
        return val
    return str(val)[:200]


class IntakeCreateView(SecureAPIView):
    throttle_classes = [IntakeThrottle]

    def post(self, request):
        data = request.data if isinstance(request.data, dict) else {}
        guard_state, guard_resp = self.check_spam_guards(request, data, check_timestamp=False)
        if guard_state == "honeypot":
            import uuid
            return Response(
                {"draftId": str(uuid.uuid4()), "resumeToken": "accepted"},
                status=status.HTTP_201_CREATED,
            )
        if guard_state == "rejected":
            return guard_resp

        resume_plain, resume_hash = generate_token()
        lead_obj = None
        ref = sanitize_text(data.get("leadReference") or data.get("ref") or "", 32)
        lead_tok = str(data.get("confirmationToken") or data.get("token") or "")
        if ref and lead_tok:
            candidate = Lead.objects.filter(reference=ref).first()
            if candidate and verify_token(lead_tok, candidate.confirmation_token_hash):
                lead_obj = candidate

        draft = IntakeDraft.objects.create(
            resume_token_hash=resume_hash,
            lead=lead_obj,
            data={},
            current_step=1,
            status="draft",
            skipped_steps=[],
            is_demo=bool(getattr(settings, "DEMO_MODE", True)),
        )
        return Response(
            {"draftId": str(draft.draft_id), "resumeToken": resume_plain},
            status=status.HTTP_201_CREATED,
        )


class IntakeDetailView(SecureAPIView):
    throttle_classes = [IntakeThrottle]

    def get(self, request, draft_id):
        draft = _get_authorized_draft(request, draft_id)
        if not draft:
            return Response(
                {"error": "NOT_FOUND", "message": "Draft not found."},
                status=status.HTTP_404_NOT_FOUND,
            )
        return Response(
            {
                "draftId": str(draft.draft_id),
                "currentStep": draft.current_step,
                "status": draft.status,
                "skippedSteps": draft.skipped_steps,
                "data": draft.data,
            },
            status=status.HTTP_200_OK,
        )

    def put(self, request, draft_id):
        draft = _get_authorized_draft(request, draft_id)
        if not draft:
            return Response(
                {"error": "NOT_FOUND", "message": "Draft not found."},
                status=status.HTTP_404_NOT_FOUND,
            )

        body = request.data
        if not isinstance(body, dict):
            return Response(
                {"error": "BAD_REQUEST", "message": "Request could not be processed."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        try:
            step = int(body.get("step", draft.current_step))
        except (TypeError, ValueError):
            step = 0
        if step < 1 or step > 6:
            return Response(
                {"error": "VALIDATION_ERROR", "message": "Step must be between 1 and 6."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        step_data = body.get("data")
        if not isinstance(step_data, dict):
            return Response(
                {"error": "VALIDATION_ERROR", "message": "Step data must be a JSON object."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        clean_step_data = _sanitize_json_value(step_data)
        merged = dict(draft.data or {})
        merged[f"step{step}"] = clean_step_data

        skipped = list(draft.skipped_steps or [])
        if "skipped" in body:
            skip_val = body.get("skipped")
            if isinstance(skip_val, bool):
                if skip_val and step not in skipped:
                    skipped.append(step)
                elif not skip_val and step in skipped:
                    skipped.remove(step)
            elif isinstance(skip_val, list):
                skipped = [int(s) for s in skip_val if isinstance(s, (int, str)) and str(s).isdigit() and 1 <= int(s) <= 6]

        draft.data = merged
        draft.current_step = step
        draft.skipped_steps = sorted(set(skipped))
        draft.save(update_fields=["data", "current_step", "skipped_steps", "updated_at"])

        return Response(
            {
                "saved": True,
                "step": draft.current_step,
                "skippedSteps": draft.skipped_steps,
            },
            status=status.HTTP_200_OK,
        )


class IntakeSubmitView(SecureAPIView):
    throttle_classes = [IntakeThrottle]

    def post(self, request, draft_id):
        draft = _get_authorized_draft(request, draft_id)
        if not draft:
            return Response(
                {"error": "NOT_FOUND", "message": "Draft not found."},
                status=status.HTTP_404_NOT_FOUND,
            )

        body = request.data if isinstance(request.data, dict) else {}
        guard_state, guard_resp = self.check_spam_guards(request, body, check_timestamp=False)
        if guard_state == "honeypot":
            return Response({"reference": f"SW-{timezone.now().year}-0000"}, status=status.HTTP_200_OK)
        if guard_state == "rejected":
            return guard_resp

        if "data" in body and isinstance(body.get("data"), dict):
            merged = dict(draft.data or {})
            merged[f"step{draft.current_step}"] = _sanitize_json_value(body["data"])
            draft.data = merged

        # Attach via passed ref + token, existing draft.lead, or contact details in data/body
        ref = sanitize_text(body.get("leadReference") or body.get("ref") or "", 32)
        lead_tok = str(body.get("confirmationToken") or body.get("token") or "")
        lead_obj = draft.lead

        if ref and lead_tok:
            candidate = Lead.objects.filter(reference=ref).first()
            if not candidate or not verify_token(lead_tok, candidate.confirmation_token_hash):
                return Response(
                    {"error": "VALIDATION_ERROR", "message": "Invalid booking reference or token."},
                    status=status.HTTP_400_BAD_REQUEST,
                )
            lead_obj = candidate

        created_lead_token = None
        if lead_obj is None:
            step1 = (draft.data or {}).get("step1") or {}
            step1_inputs = step1.get("inputs") if isinstance(step1.get("inputs"), dict) else {}
            raw_full_name = body.get("fullName") or step1.get("fullName") or step1_inputs.get("fullName") or ""
            raw_phone = body.get("phone") or step1.get("phone") or step1_inputs.get("phone") or ""
            raw_email = body.get("email") or step1.get("email") or step1_inputs.get("email") or ""
            has_contact_attempt = any(
                str(v).strip() for v in (raw_full_name, raw_phone, raw_email)
            ) or bool(body.get("consent"))

            if not has_contact_attempt:
                ip_h = hash_ip(get_client_ip(request))
                security_logger.warning(
                    "Rejected intake submit without contact request or contact details (ip_hash=%s)",
                    ip_h,
                )
                return Response(
                    {"error": "A contact request is needed before the intake can be submitted."},
                    status=status.HTTP_400_BAD_REQUEST,
                )

            contact_source = {
                "fullName": raw_full_name,
                "company": (
                    body.get("company")
                    or body.get("businessName")
                    or step1.get("company")
                    or step1_inputs.get("p1-business-name")
                    or ""
                ),
                "cityState": body.get("cityState") or step1_inputs.get("p1-location") or "",
                "phone": raw_phone,
                "email": raw_email,
                "consent": body.get("consent") if "consent" in body else step1.get("consent"),
                "source": "intake",
            }
            cleaned, errors = validate_lead_payload(contact_source)
            if errors:
                ip_h = hash_ip(get_client_ip(request))
                security_logger.warning(
                    "Rejected intake submit without valid lead or contact (fields=%s, ip_hash=%s)",
                    ",".join(sorted(errors.keys())),
                    ip_h,
                )
                return Response(
                    {
                        "error": "A contact request is needed before the intake can be submitted.",
                        "fields": errors,
                    },
                    status=status.HTTP_400_BAD_REQUEST,
                )
            plain_tok, tok_hash = generate_token()
            created_lead_token = plain_tok
            now = timezone.now()
            ua = strip_tags(request.META.get("HTTP_USER_AGENT", ""))[:200]
            ip_h = hash_ip(get_client_ip(request))
            with transaction.atomic():
                new_ref = next_lead_reference(now.year)
                lead_obj = Lead.objects.create(
                    reference=new_ref,
                    full_name=cleaned["full_name"],
                    role=cleaned["role"],
                    company=cleaned["company"],
                    city_state=cleaned["city_state"],
                    phone=cleaned["phone"],
                    email=cleaned["email"],
                    message=cleaned["message"],
                    source="intake",
                    status="new",
                    is_demo=bool(getattr(settings, "DEMO_MODE", True)),
                    consent_given=True,
                    consent_text_version=cleaned["consent_text_version"],
                    consent_at=now,
                    ip_hash=ip_h,
                    user_agent=ua,
                    confirmation_token_hash=tok_hash,
                    confirmation_email_status="skipped_visitor",
                )
                draft.lead = lead_obj
                draft.status = "submitted"
                draft.submitted_at = now
                draft.save()
                transaction.on_commit(lambda: send_intake_team_email(draft))
        else:
            now = timezone.now()
            with transaction.atomic():
                draft.lead = lead_obj
                draft.status = "submitted"
                draft.submitted_at = now
                draft.save()
                transaction.on_commit(lambda: send_intake_team_email(draft))

        resp_payload = {"reference": lead_obj.reference}
        if created_lead_token:
            resp_payload["confirmationToken"] = created_lead_token
        return Response(resp_payload, status=status.HTTP_200_OK)
