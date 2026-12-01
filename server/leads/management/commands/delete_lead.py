from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from leads.models import Lead


class Command(BaseCommand):
    help = "Erase a lead and its linked intake drafts by reference (right to erasure)."

    def add_arguments(self, parser):
        parser.add_argument("reference", type=str, help="Lead reference (e.g. SW-2026-0001)")

    def handle(self, *args, **options):
        ref = options["reference"]
        lead = Lead.objects.filter(reference=ref).first()
        if not lead:
            raise CommandError(f"Lead not found: {ref}")

        with transaction.atomic():
            draft_count, _ = lead.intake_drafts.all().delete()
            lead.delete()

        self.stdout.write(f"Deleted lead {ref} and {draft_count} linked intake draft(s).")
