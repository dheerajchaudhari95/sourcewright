"""Single source of truth for navigation, footer links, and site chrome rules."""

SITE_INFO = {
    "name": "Sourcewright Advisory Pvt. Ltd.",
    "brand": "Sourcewright",
    "utility_tagline": "Free 30-minute first call. Independent sourcing advisory for residential furniture makers",
    "footer_tagline": "Independent sourcing advice for furniture makers. Make in-house. Buy from partners. Build a considered hybrid.",
    "fictional_notice": "Concept project for an academic assignment. Firm, people, clients and figures are fictional.",
    "phone_display": "+91 98100 00000",
    "phone_href": "tel:+919810000000",
    "whatsapp_href": "https://wa.me/919810000000",
    "email": "hello@sourcewright.in",
    "email_href": "mailto:hello@sourcewright.in",
    "address": {
        "name": "Sourcewright Advisory Pvt. Ltd.",
        "street": "Hindon Business Centre",
        "city": "Ghaziabad",
        "region": "Uttar Pradesh",
        "postal_code": "201002",
        "country": "IN",
    },
    "copyright": "2026 Sourcewright Advisory Pvt. Ltd. All rights reserved.",
}

NAV_ITEMS = [
    {"label": "Who we serve", "url_name": "who_we_serve", "active_for": {"who_we_serve"}},
    {"label": "Services", "url_name": "services", "active_for": {"services"}},
    {"label": "Sourcing Blueprint", "url_name": "sourcing_blueprint", "active_for": {"sourcing_blueprint"}},
    {
        "label": "Sample Blueprint",
        "url_name": "sample_blueprint",
        "active_for": {"sample_blueprint", "sample_blueprint_document"},
    },
    {"label": "How we work", "url_name": "how_we_work", "active_for": {"how_we_work"}},
    {"label": "Insights", "url_name": "insights", "active_for": {"insights", "insight_article"}},
    {"label": "About", "url_name": "about", "active_for": {"about"}},
]

MOBILE_EXTRA_ITEMS = [
    {"label": "Contact", "url_name": "contact"},
    {"label": "Quick Fit Check", "url_name": "quick_fit_check"},
    {"label": "Independence", "url_name": "independence"},
]

FOOTER_COLUMNS = [
    {
        "heading": "Services",
        "links": [
            {"label": "Sourcing Diagnostic", "url_name": "services", "fragment": ""},
            {"label": "Stage Deep-Dive", "url_name": "services", "fragment": "deep-dive"},
            {"label": "Annual Review", "url_name": "services", "fragment": "annual-review"},
            {"label": "Sourcing Blueprint", "url_name": "sourcing_blueprint", "fragment": ""},
        ],
    },
    {
        "heading": "Resources",
        "links": [
            {"label": "Sample Blueprint", "url_name": "sample_blueprint", "fragment": ""},
            {"label": "Quick Fit Check", "url_name": "quick_fit_check", "fragment": ""},
            {"label": "Insights Hub", "url_name": "insights", "fragment": ""},
            {"label": "Our Independence", "url_name": "independence", "fragment": ""},
            {"label": "Contact", "url_name": "contact", "fragment": ""},
        ],
    },
]

HIDE_HEADER_CTA_URLS = {"contact", "booking_confirmation"}
HIDE_STICKY_BAR_URLS = {"contact", "booking_confirmation", "diagnostic_intake"}

BREADCRUMBS = {
    "about": [{"label": "Home", "url_name": "home"}, {"label": "About", "url_name": None}],
    "contact": [{"label": "Home", "url_name": "home"}, {"label": "Contact", "url_name": None}],
    "how_we_work": [{"label": "Home", "url_name": "home"}, {"label": "How we work", "url_name": None}],
    "independence": [{"label": "Home", "url_name": "home"}, {"label": "Independence", "url_name": None}],
    "insight_article": [
        {"label": "Home", "url_name": "home"},
        {"label": "Insights", "url_name": "insights"},
        {"label": "The 60 km question: when to own your delivery crews", "url_name": None},
    ],
    "insights": [{"label": "Home", "url_name": "home"}, {"label": "Insights", "url_name": None}],
    "privacy": [{"label": "Home", "url_name": "home"}, {"label": "Privacy policy", "url_name": None}],
    "quick_fit_check": [{"label": "Home", "url_name": "home"}, {"label": "Quick fit check", "url_name": None}],
    "sample_blueprint_document": [
        {"label": "Home", "url_name": "home"},
        {"label": "Sample Blueprint", "url_name": "sample_blueprint"},
        {"label": "Document", "url_name": None},
    ],
    "sample_blueprint": [{"label": "Home", "url_name": "home"}, {"label": "Sample Blueprint", "url_name": None}],
    "services": [{"label": "Home", "url_name": "home"}, {"label": "Services", "url_name": None}],
    "sourcing_blueprint": [
        {"label": "Home", "url_name": "home"},
        {"label": "Services", "url_name": "services"},
        {"label": "Sourcing Blueprint", "url_name": None},
    ],
    "stage_delivery_installation": [
        {"label": "Home", "url_name": "home"},
        {"label": "How we work", "url_name": "how_we_work"},
        {"label": "Delivery and installation", "url_name": None},
    ],
    "styleguide": [{"label": "Home", "url_name": "home"}, {"label": "Design system", "url_name": None}],
    "who_we_serve": [{"label": "Home", "url_name": "home"}, {"label": "Who we serve", "url_name": None}],
}
