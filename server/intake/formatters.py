"""Human-readable label mapping for diagnostic intake responses."""

STEP_TITLES = {
    "step1": "1 Business profile",
    "step2": "2 Volume pattern",
    "step3": "3 Capability and capacity",
    "step4": "4 Capital and risk",
    "step5": "5 Quality and brand",
    "step6": "6 Current costs",
}

FIELD_LABELS = {
    "p1-business-name": "Business name",
    "p1-location": "Location",
    "fullName": "Full name",
    "phone": "Phone",
    "email": "Email",
    "p2-monthly-orders": "Average monthly orders",
    "inhouse_stages": "In-house stages",
    "p3-skill-components": "Skill level: Component production",
    "p3-skill-finishing": "Skill level: Finishing",
    "p3-skill-assembly": "Skill level: Assembly",
    "p3-skill-warehousing": "Skill level: Warehousing",
    "p3-skill-delivery": "Skill level: Delivery and installation",
    "p3-skill-aftersales": "Skill level: After-sales service",
    "spare-capacity": "Spare capacity",
    "supervisor": "Supervisor availability",
    "p4-machinery-budget": "Machinery investment budget",
    "p5-defect-rate": "Return or defect rate",
    "p6-cost-per-piece": "Estimated manufacturing cost per piece",
}


def _humanize_key(key: str) -> str:
    return FIELD_LABELS.get(key, key.replace("-", " ").replace("_", " ").strip().capitalize())


def _format_value(val) -> str:
    if isinstance(val, list):
        return ", ".join(str(item) for item in val) if val else "None"
    if isinstance(val, bool):
        return "Yes" if val else "No"
    if val is None or val == "":
        return "Not provided"
    return str(val)


def format_intake_sections(draft) -> list[dict]:
    """Return ordered list of {step_key, step_title, rows: [(label, value)]} for readable display."""
    data = draft.data or {}
    ordered_keys = [k for k in STEP_TITLES if k in data]
    extra_keys = sorted(k for k in data if k not in STEP_TITLES)
    sections = []

    for step_key in ordered_keys + extra_keys:
        step_obj = data.get(step_key)
        if not isinstance(step_obj, dict):
            continue
        rows = []
        if step_obj.get("skipStep3") is True:
            rows.append(("Step skipped", "Yes"))
        inputs = step_obj.get("inputs")
        if isinstance(inputs, dict):
            for key, value in inputs.items():
                if key == "website":
                    continue
                rows.append((_humanize_key(key), _format_value(value)))
        if rows:
            sections.append(
                {
                    "step_key": step_key,
                    "step_title": STEP_TITLES.get(step_key, step_key),
                    "rows": rows,
                }
            )
    return sections
