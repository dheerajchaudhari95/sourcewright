from django.contrib.sitemaps.views import sitemap
from django.urls import include, path

from pages.sitemaps import StaticPagesSitemap
from pages.views import favicon_svg, robots_txt

sitemaps = {
    "static": StaticPagesSitemap,
}

handler404 = "pages.views.custom_404"
handler500 = "pages.views.custom_500"

urlpatterns = [
    path("robots.txt", robots_txt, name="robots_txt"),
    path("sitemap.xml", sitemap, {"sitemaps": sitemaps}, name="django.contrib.sitemaps.views.sitemap"),
    path("favicon.svg", favicon_svg, name="favicon_svg"),
    path("", include("pages.urls")),
]
