import json
from django.core.management.base import BaseCommand, CommandError

from leads.models import Lead


class Command(BaseCommand):
    help = "Export a lead and its linked intake drafts as JSON by reference."

    def add_arguments(self, parser):
        parser.add_argument("reference", type=str, help="Lead reference (e.g. SW-2026-0001)")

    def handle(self, *args, **options):
        ref = options["reference"]
        lead = Lead.objects.filter(reference=ref).first()
        if not lead:
            raise CommandError(f"Lead not found: {ref}")

        payload = {
            "reference": lead.reference,
            "full_name": lead.full_name,
            "role": lead.role,
            "company": lead.company,
            "city_state": lead.city_state,
            "phone": lead.phone,
            "email": lead.email,
            "message": lead.message,
            "source": lead.source,
            "status": lead.status,
            "is_demo": lead.is_demo,
            "consent_given": lead.consent_given,
            "consent_text_version": lead.consent_text_version,
            "consent_at": lead.consent_at.isoformat() if lead.consent_at else None,
            "created_at": lead.created_at.isoformat() if lead.created_at else None,
            "intake_drafts": [
                {
                    "draft_id": str(d.draft_id),
                    "current_step": d.current_step,
                    "status": d.status,
                    "skipped_steps": d.skipped_steps,
                    "data": d.data,
                    "submitted_at": d.submitted_at.isoformat() if d.submitted_at else None,
                }
                for d in lead.intake_drafts.all()
            ],
        }
        self.stdout.write(json.dumps(payload, indent=2, ensure_ascii=True))
