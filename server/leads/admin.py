import csv
from django.contrib import admin
from django.http import HttpResponse

from .models import FitCheckResult, Lead


@admin.register(Lead)
class LeadAdmin(admin.ModelAdmin):
    list_display = (
        "reference",
        "full_name",
        "company",
        "phone",
        "email",
        "status",
        "is_demo",
        "created_at",
    )
    list_filter = ("status", "source", "is_demo", "created_at")
    search_fields = ("reference", "full_name", "company", "email", "phone")
    list_editable = ("status",)
    readonly_fields = (
        "reference",
        "source",
        "is_demo",
        "consent_given",
        "consent_text_version",
        "consent_at",
        "ip_hash",
        "user_agent",
        "confirmation_token_hash",
        "confirmation_email_status",
        "created_at",
        "updated_at",
    )
    actions = ["mark_as_contacted", "export_selected_csv"]

    @admin.action(description="Mark as contacted")
    def mark_as_contacted(self, request, queryset):
        updated = queryset.update(status="contacted")
        self.message_user(request, f"Marked {updated} lead(s) as contacted.")

    @admin.action(description="Export selected to CSV")
    def export_selected_csv(self, request, queryset):
        resp = HttpResponse(content_type="text/csv; charset=utf-8")
        resp["Content-Disposition"] = 'attachment; filename="sourcewright-leads.csv"'
        writer = csv.writer(resp)
        writer.writerow([
            "Reference", "Full name", "Role", "Company", "City/State",
            "Phone", "Email", "Source", "Status", "Demo", "Consent version",
            "Consent at", "Created at",
        ])
        for lead in queryset:
            writer.writerow([
                lead.reference, lead.full_name, lead.role, lead.company,
                lead.city_state, lead.phone, lead.email, lead.source,
                lead.status, lead.is_demo, lead.consent_text_version,
                lead.consent_at.isoformat() if lead.consent_at else "",
                lead.created_at.isoformat() if lead.created_at else "",
            ])
        return resp


@admin.register(FitCheckResult)
class FitCheckResultAdmin(admin.ModelAdmin):
    list_display = ("result", "created_at")
    list_filter = ("result", "created_at")
    readonly_fields = ("answers", "result", "recommended_stages", "created_at")
