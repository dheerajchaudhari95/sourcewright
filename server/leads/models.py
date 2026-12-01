import time
from django.db import IntegrityError, OperationalError, connection, models, transaction


class LeadSequence(models.Model):
    """Per-calendar-year atomic counter for Lead reference generation."""

    year = models.PositiveIntegerField(unique=True)
    last_number = models.PositiveIntegerField(default=0)

    class Meta:
        verbose_name = "Lead sequence"
        verbose_name_plural = "Lead sequences"

    def __str__(self) -> str:
        return f"{self.year}: {self.last_number}"


def next_lead_reference(year: int) -> str:
    """Generate a unique SW-YYYY-NNNN reference atomically for the given year."""
    for attempt in range(8):
        try:
            with transaction.atomic():
                # Ensure row exists for this year
                if not LeadSequence.objects.filter(year=year).exists():
                    try:
                        LeadSequence.objects.create(year=year, last_number=0)
                    except IntegrityError:
                        pass
                with connection.cursor() as cursor:
                    cursor.execute(
                        "UPDATE leads_leadsequence SET last_number = last_number + 1 WHERE year = %s RETURNING last_number",
                        [year],
                    )
                    row = cursor.fetchone()
                seq_num = row[0]
                return f"SW-{year}-{seq_num:04d}"
        except OperationalError:
            if attempt == 7:
                raise
            time.sleep(0.02 * (attempt + 1))
    raise RuntimeError("Unable to allocate lead reference.")


class Lead(models.Model):
    SOURCE_CHOICES = [
        ("contact", "Contact"),
        ("quick_fit", "Quick fit"),
        ("intake", "Intake"),
    ]
    STATUS_CHOICES = [
        ("new", "New"),
        ("contacted", "Contacted"),
        ("scoped", "Scoped"),
        ("proposal", "Proposal"),
        ("won", "Won"),
        ("lost", "Lost"),
        ("spam", "Spam"),
    ]
    EMAIL_STATUS_CHOICES = [
        ("pending", "Pending"),
        ("sent", "Sent"),
        ("logged_demo", "Logged (demo mode)"),
        ("skipped_visitor", "Skipped (visitor email disabled)"),
        ("failed", "Failed"),
    ]

    reference = models.CharField(max_length=16, unique=True, db_index=True)
    full_name = models.CharField(max_length=120)
    role = models.CharField(max_length=120, blank=True, default="")
    company = models.CharField(max_length=160)
    city_state = models.CharField(max_length=120, blank=True, default="")
    phone = models.CharField(max_length=32)
    email = models.EmailField(max_length=254)
    message = models.TextField(max_length=4000, blank=True, default="")
    source = models.CharField(max_length=20, choices=SOURCE_CHOICES, default="contact")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="new")
    notes = models.TextField(blank=True, default="")
    is_demo = models.BooleanField(default=False)
    consent_given = models.BooleanField(default=False)
    consent_text_version = models.CharField(max_length=32, default="2026-10-01")
    consent_at = models.DateTimeField()
    ip_hash = models.CharField(max_length=64, blank=True, default="")
    user_agent = models.CharField(max_length=200, blank=True, default="")
    confirmation_token_hash = models.CharField(max_length=64)
    confirmation_email_status = models.CharField(
        max_length=32, choices=EMAIL_STATUS_CHOICES, default="pending"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"{self.reference} ({self.company})"

    @property
    def first_name(self) -> str:
        parts = (self.full_name or "").strip().split()
        return parts[0] if parts else "there"


class FitCheckResult(models.Model):
    """Anonymous Quick Fit Check outcome storage (no PII, no IP)."""

    answers = models.JSONField()
    result = models.CharField(max_length=80)
    recommended_stages = models.JSONField(default=list)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"{self.result} ({self.created_at:%Y-%m-%d})"
