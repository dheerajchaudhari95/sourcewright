from django.conf import settings
from django.contrib.sitemaps import Sitemap
from django.urls import reverse

PUBLIC_SITEMAP_NAMES = [
    "home",
    "services",
    "sourcing_blueprint",
    "how_we_work",
    "sample_blueprint",
    "sample_blueprint_document",
    "independence",
    "contact",
    "who_we_serve",
    "stage_delivery_installation",
    "insights",
    "insight_article",
    "about",
    "quick_fit_check",
    "diagnostic_intake",
    "privacy",
]


class StaticPagesSitemap(Sitemap):
    changefreq = "monthly"
    priority = 0.7

    def items(self):
        if getattr(settings, "DEMO_MODE", True):
            return []
        return PUBLIC_SITEMAP_NAMES

    def location(self, item):
        return reverse(item)
