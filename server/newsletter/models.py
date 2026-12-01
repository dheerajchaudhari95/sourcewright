from django.db import models


class NewsletterSubscriber(models.Model):
    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("confirmed", "Confirmed"),
        ("unsubscribed", "Unsubscribed"),
    ]

    email = models.EmailField(max_length=254, unique=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="pending")
    confirm_token_hash = models.CharField(max_length=64, blank=True, default="", db_index=True)
    unsubscribe_token_hash = models.CharField(max_length=64, blank=True, default="", db_index=True)
    consent_at = models.DateTimeField(null=True, blank=True)
    consent_text_version = models.CharField(max_length=32, default="2026-10-01")
    confirmed_at = models.DateTimeField(null=True, blank=True)
    ip_hash = models.CharField(max_length=64, blank=True, default="")
    is_demo = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def save(self, *args, **kwargs):
        if self.email:
            self.email = self.email.strip().lower()
        super().save(*args, **kwargs)

    def __str__(self) -> str:
        return f"{self.email} ({self.status})"
