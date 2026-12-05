from django.core.management.base import BaseCommand
from django.utils import timezone

from core.security import generate_token
from intake.models import IntakeDraft
from leads.models import Lead, next_lead_reference
from newsletter.models import NewsletterSubscriber


class Command(BaseCommand):
    help = "Create sample demo leads, newsletter subscribers, and intake drafts flagged is_demo=True."

    def handle(self, *args, **options):
        if Lead.objects.filter(is_demo=True).exists():
            self.stdout.write("demo data already present")
            return

        now = timezone.now()
        year = now.year

        demo_leads = [
            {
                "full_name": "Rohit Malhotra",
                "role": "Owner or Managing Director",
                "company": "Malhotra Home Furnishings",
                "city_state": "Panipat, Haryana",
                "phone": "+91 98100 00001",
                "email": "rohit@malhotrafurnishings.example",
                "message": "Evaluating outer-region delivery partners beyond 60 km.",
                "status": "new",
            },
            {
                "full_name": "Neha Bansal",
                "role": "Operations Head",
                "company": "Oakline Living",
                "city_state": "Noida, Uttar Pradesh",
                "phone": "+91 98100 00002",
                "email": "neha@oaklineliving.example",
                "message": "Assessing whether to add a second finishing bay or partner.",
                "status": "contacted",
            },
        ]

        created_leads = 0
        first_lead = None
        for item in demo_leads:
            existing = Lead.objects.filter(email=item["email"], is_demo=True).first()
            if existing:
                if first_lead is None:
                    first_lead = existing
                continue
            _, tok_hash = generate_token()
            lead = Lead.objects.create(
                reference=next_lead_reference(year),
                full_name=item["full_name"],
                role=item["role"],
                company=item["company"],
                city_state=item["city_state"],
                phone=item["phone"],
                email=item["email"],
                message=item["message"],
                source="contact",
                status=item["status"],
                is_demo=True,
                consent_given=True,
                consent_text_version="2026-10-01",
                consent_at=now,
                confirmation_token_hash=tok_hash,
                confirmation_email_status="logged_demo",
            )
            created_leads += 1
            if first_lead is None:
                first_lead = lead

        created_subs = 0
        for email, st in [
            ("reader.one@example.com", "confirmed"),
            ("reader.two@example.com", "pending"),
        ]:
            if not NewsletterSubscriber.objects.filter(email=email).exists():
                _, c_hash = generate_token()
                _, u_hash = generate_token()
                NewsletterSubscriber.objects.create(
                    email=email,
                    status=st,
                    confirm_token_hash=c_hash,
                    unsubscribe_token_hash=u_hash,
                    consent_at=now,
                    confirmed_at=now if st == "confirmed" else None,
                    is_demo=True,
                )
                created_subs += 1

        created_drafts = 0
        if first_lead and not IntakeDraft.objects.filter(lead=first_lead, is_demo=True).exists():
            _, r_hash = generate_token()
            IntakeDraft.objects.create(
                resume_token_hash=r_hash,
                lead=first_lead,
                current_step=3,
                status="draft",
                skipped_steps=[],
                is_demo=True,
                data={
                    "step1": {"inputs": {"p1-business-name": "Malhotra Home Furnishings", "p1-location": "Panipat, Haryana"}},
                    "step2": {"inputs": {"p2-monthly-orders": "140"}},
                },
            )
            created_drafts += 1

        self.stdout.write(
            f"Seeded demo data: leads={created_leads}, subscribers={created_subs}, drafts={created_drafts}"
        )
