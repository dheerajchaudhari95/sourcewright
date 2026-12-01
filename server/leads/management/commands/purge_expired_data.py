from datetime import timedelta
from django.conf import settings
from django.core.management.base import BaseCommand
from django.utils import timezone

from intake.models import IntakeDraft
from leads.models import Lead
from newsletter.models import NewsletterSubscriber


class Command(BaseCommand):
    help = "Delete leads, intake drafts, and newsletter subscribers older than DATA_RETENTION_MONTHS."

    def add_arguments(self, parser):
        parser.add_argument(
            "--dry-run",
            action="store_true",
            help="Print counts that would be deleted without modifying the database.",
        )

    def handle(self, *args, **options):
        months = getattr(settings, "DATA_RETENTION_MONTHS", 24)
        cutoff = timezone.now() - timedelta(days=30 * months)
        dry_run = options["dry_run"]

        leads_qs = Lead.objects.filter(created_at__lt=cutoff)
        drafts_qs = IntakeDraft.objects.filter(created_at__lt=cutoff)
        subs_qs = NewsletterSubscriber.objects.filter(created_at__lt=cutoff)

        lead_count = leads_qs.count()
        draft_count = drafts_qs.count()
        sub_count = subs_qs.count()

        if dry_run:
            self.stdout.write(
                f"[DRY RUN] Cutoff={cutoff.date()} ({months} months): "
                f"leads={lead_count}, drafts={draft_count}, subscribers={sub_count}"
            )
            return

        drafts_qs.delete()
        leads_qs.delete()
        subs_qs.delete()
        self.stdout.write(
            f"Purged expired data older than {cutoff.date()} ({months} months): "
            f"leads={lead_count}, drafts={draft_count}, subscribers={sub_count}"
        )
