import csv
from django.contrib import admin
from django.http import HttpResponse

from .models import NewsletterSubscriber


@admin.register(NewsletterSubscriber)
class NewsletterSubscriberAdmin(admin.ModelAdmin):
    list_display = ("email", "status", "is_demo", "confirmed_at", "created_at")
    list_filter = ("status", "is_demo", "created_at")
    search_fields = ("email",)
    list_editable = ("status",)
    readonly_fields = (
        "confirm_token_hash",
        "unsubscribe_token_hash",
        "consent_at",
        "consent_text_version",
        "confirmed_at",
        "ip_hash",
        "is_demo",
        "created_at",
    )
    actions = ["mark_as_unsubscribed", "export_selected_csv"]

    @admin.action(description="Mark as unsubscribed")
    def mark_as_unsubscribed(self, request, queryset):
        updated = queryset.update(status="unsubscribed")
        self.message_user(request, f"Marked {updated} subscriber(s) as unsubscribed.")

    @admin.action(description="Export selected to CSV")
    def export_selected_csv(self, request, queryset):
        resp = HttpResponse(content_type="text/csv; charset=utf-8")
        resp["Content-Disposition"] = 'attachment; filename="sourcewright-subscribers.csv"'
        writer = csv.writer(resp)
        writer.writerow(["Email", "Status", "Demo", "Consent version", "Confirmed at", "Created at"])
        for sub in queryset:
            writer.writerow([
                sub.email, sub.status, sub.is_demo, sub.consent_text_version,
                sub.confirmed_at.isoformat() if sub.confirmed_at else "",
                sub.created_at.isoformat() if sub.created_at else "",
            ])
        return resp
