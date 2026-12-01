import json
from django.contrib import admin
from django.utils.html import format_html

from .models import IntakeDraft


@admin.register(IntakeDraft)
class IntakeDraftAdmin(admin.ModelAdmin):
    list_display = ("draft_id", "lead", "current_step", "status", "is_demo", "updated_at")
    list_filter = ("status", "current_step", "is_demo", "created_at")
    search_fields = ("draft_id", "lead__reference", "lead__company")
    readonly_fields = (
        "draft_id",
        "resume_token_hash",
        "lead",
        "current_step",
        "status",
        "skipped_steps",
        "formatted_data",
        "is_demo",
        "created_at",
        "updated_at",
        "submitted_at",
    )
    exclude = ("data",)

    @admin.display(description="Data (JSON)")
    def formatted_data(self, obj):
        pretty = json.dumps(obj.data or {}, indent=2, ensure_ascii=True)
        return format_html(
            '<pre style="background:#f4f2ee;padding:12px;border-radius:4px;max-height:500px;overflow:auto;">{}</pre>',
            pretty,
        )
