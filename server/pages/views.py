from django.conf import settings
from django.contrib.staticfiles import finders
from django.http import Http404, HttpResponse, HttpResponsePermanentRedirect
from django.shortcuts import render
from django.urls import reverse
from django.utils.decorators import method_decorator
from django.views.decorators.cache import never_cache
from django.views.decorators.csrf import ensure_csrf_cookie
from django.views.generic import TemplateView

from core.navigation import BREADCRUMBS


@method_decorator(ensure_csrf_cookie, name="dispatch")
class StaticPageView(TemplateView):
    meta_title = ""
    meta_description = ""
    page_name = ""

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["meta_title"] = self.meta_title
        ctx["meta_description"] = self.meta_description
        ctx["breadcrumbs"] = BREADCRUMBS.get(self.page_name, [])
        return ctx


@method_decorator(never_cache, name="dispatch")
class NoCacheStaticPageView(StaticPageView):
    """Static page view sending Cache-Control: no-store for token-bearing URLs."""


@ensure_csrf_cookie
def styleguide_view(request):
    """Serve the design system styleguide in dev or for staff / ALLOW_STYLEGUIDE."""
    allowed = (
        settings.DEBUG
        or getattr(settings, "ALLOW_STYLEGUIDE", False)
        or (request.user.is_authenticated and request.user.is_staff)
    )
    if not allowed:
        raise Http404("Styleguide is disabled in production.")
    return render(
        request,
        "pages/styleguide.html",
        {
            "meta_title": "Design System Board | Sourcewright Advisory",
            "meta_description": (
                "Design system tokens, typography scales, layout rules and "
                "UI components for the Sourcewright prototype."
            ),
            "breadcrumbs": BREADCRUMBS.get("styleguide", []),
        },
    )


def legacy_html_redirect(request, url_name: str, fragment: str = ""):
    """Issue a 301 redirect from legacy .html routes to clean URLs."""
    target = reverse(url_name)
    qs = request.META.get("QUERY_STRING", "")
    if qs:
        target = f"{target}?{qs}"
    if fragment:
        target = f"{target}#{fragment}"
    return HttpResponsePermanentRedirect(target)


def robots_txt(request):
    return render(request, "robots.txt", content_type="text/plain; charset=utf-8")


def favicon_svg(request):
    path = finders.find("favicon.svg")
    if not path:
        raise Http404("favicon.svg not found")
    with open(path, "rb") as fh:
        return HttpResponse(fh.read(), content_type="image/svg+xml")


def custom_404(request, exception=None):
    return render(
        request,
        "pages/404.html",
        {
            "meta_title": "Page not found | Sourcewright Advisory",
            "meta_description": "The page you are looking for does not exist or has moved.",
        },
        status=404,
    )


def custom_500(request):
    return render(
        request,
        "pages/500.html",
        {
            "meta_title": "Server error | Sourcewright Advisory",
            "meta_description": "Something went wrong on our end. Please try again shortly.",
        },
        status=500,
    )
