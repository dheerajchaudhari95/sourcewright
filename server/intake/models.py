import uuid
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models


class IntakeDraft(models.Model):
    STATUS_CHOICES = [
        ("draft", "Draft"),
        ("submitted", "Submitted"),
    ]

    draft_id = models.UUIDField(default=uuid.uuid4, unique=True, editable=False, db_index=True)
    resume_token_hash = models.CharField(max_length=64)
    lead = models.ForeignKey(
        "leads.Lead",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="intake_drafts",
    )
    data = models.JSONField(default=dict)
    current_step = models.PositiveSmallIntegerField(
        default=1,
        validators=[MinValueValidator(1), MaxValueValidator(6)],
    )
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="draft")
    skipped_steps = models.JSONField(default=list)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    submitted_at = models.DateTimeField(null=True, blank=True)
    is_demo = models.BooleanField(default=False)

    class Meta:
        ordering = ["-updated_at"]

    def __str__(self) -> str:
        return f"{self.draft_id} (step {self.current_step}, {self.status})"
