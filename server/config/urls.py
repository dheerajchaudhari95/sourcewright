from django.conf import settings
from django.contrib import admin
from django.contrib.sitemaps.views import sitemap
from django.urls import include, path

from core.views import CspReportView, healthz_view
from intake.views import IntakeCreateView, IntakeDetailView, IntakeSubmitView
from leads.views import ConfirmationDetailView, FitCheckCreateView, LeadCreateView
from newsletter.views import (
    NewsletterSubscribeView,
    newsletter_confirm_view,
    newsletter_confirmed_page,
    newsletter_unsubscribe_view,
    newsletter_unsubscribed_page,
)
from pages.sitemaps import StaticPagesSitemap
from pages.views import favicon_svg, robots_txt

sitemaps = {
    "static": StaticPagesSitemap,
}

handler404 = "pages.views.custom_404"
handler500 = "pages.views.custom_500"

urlpatterns = [
    path(settings.ADMIN_URL_PATH, admin.site.urls),
    path("healthz/", healthz_view, name="healthz"),
    path("csp-report/", CspReportView.as_view(), name="csp_report"),
    path("robots.txt", robots_txt, name="robots_txt"),
    path("sitemap.xml", sitemap, {"sitemaps": sitemaps}, name="django.contrib.sitemaps.views.sitemap"),
    path("favicon.svg", favicon_svg, name="favicon_svg"),
    # API v1 endpoints
    path("api/v1/leads/", LeadCreateView.as_view(), name="api_leads"),
    path("api/v1/confirmations/<str:reference>/", ConfirmationDetailView.as_view(), name="api_confirmations"),
    path("api/v1/newsletter/", NewsletterSubscribeView.as_view(), name="api_newsletter"),
    path("api/v1/intake/", IntakeCreateView.as_view(), name="api_intake_create"),
    path("api/v1/intake/<uuid:draft_id>/", IntakeDetailView.as_view(), name="api_intake_detail"),
    path("api/v1/intake/<uuid:draft_id>/submit/", IntakeSubmitView.as_view(), name="api_intake_submit"),
    path("api/v1/fit-checks/", FitCheckCreateView.as_view(), name="api_fit_checks"),
    # Newsletter double opt-in and unsubscribe routes
    path("newsletter/confirm/<str:token>/", newsletter_confirm_view, name="newsletter_confirm"),
    path("newsletter/unsubscribe/<str:token>/", newsletter_unsubscribe_view, name="newsletter_unsubscribe"),
    path("newsletter/confirmed/", newsletter_confirmed_page, name="newsletter_confirmed"),
    path("newsletter/unsubscribed/", newsletter_unsubscribed_page, name="newsletter_unsubscribed"),
    # Public pages & legacy .html redirects
    path("", include("pages.urls")),
]
