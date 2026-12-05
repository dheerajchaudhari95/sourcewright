import json
from django.contrib import admin
from django.utils.html import format_html, format_html_join

from .formatters import format_intake_sections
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
        "formatted_responses",
        "raw_json",
        "is_demo",
        "created_at",
        "updated_at",
        "submitted_at",
    )
    exclude = ("data",)
    fieldsets = (
        (
            None,
            {
                "fields": (
                    "draft_id",
                    "lead",
                    "current_step",
                    "status",
                    "skipped_steps",
                    "formatted_responses",
                    "is_demo",
                    "created_at",
                    "updated_at",
                    "submitted_at",
                )
            },
        ),
        (
            "Raw JSON",
            {
                "classes": ("collapse",),
                "fields": ("raw_json", "resume_token_hash"),
            },
        ),
    )

    @admin.display(description="Submitted responses")
    def formatted_responses(self, obj):
        sections = format_intake_sections(obj)
        if not sections:
            return "No responses recorded yet."
        blocks = format_html_join(
            "",
            '<div style="margin-bottom:14px;">'
            '<strong style="display:block;margin-bottom:4px;">{}</strong>'
            '<table style="border-collapse:collapse;width:100%;max-width:720px;">{}</table>'
            "</div>",
            (
                (
                    sec["step_title"],
                    format_html_join(
                        "",
                        '<tr><th scope="row" style="text-align:left;padding:4px 10px;border:1px solid #ddd;background:#f8f6f2;width:42%;">{}</th>'
                        '<td style="padding:4px 10px;border:1px solid #ddd;">{}</td></tr>',
                        ((label, val) for label, val in sec["rows"]),
                    ),
                )
                for sec in sections
            ),
        )
        return format_html("<div>{}</div>", blocks)

    @admin.display(description="Raw JSON")
    def raw_json(self, obj):
        pretty = json.dumps(obj.data or {}, indent=2, ensure_ascii=True)
        return format_html(
            '<pre style="background:#f4f2ee;padding:12px;border-radius:4px;max-height:500px;overflow:auto;">{}</pre>',
            pretty,
        )
