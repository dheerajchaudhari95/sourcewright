import re
import xml.etree.ElementTree as ET
from bs4 import BeautifulSoup
from django.contrib.auth.models import User
from django.test import override_settings
from django.urls import reverse
import pytest

from pages.sitemaps import PUBLIC_SITEMAP_NAMES
from pages.urls import LEGACY_HTML_REDIRECTS, PAGE_SPECS

ALL_ROUTE_NAMES = [name for _, name, _, _, _ in PAGE_SPECS] + ["styleguide"]
NOINDEX_PATHS = ["/styleguide/", "/booking-confirmation/", "/this-page-does-not-exist-404/"]


@pytest.mark.parametrize("url_name", ALL_ROUTE_NAMES)
def test_page_status_heading_seo_and_raw_chrome(client, url_name):
    url = reverse(url_name)
    resp = client.get(url)
    assert resp.status_code == 200, f"{url} returned {resp.status_code}"

    html = resp.content.decode("utf-8")
    assert "<header" in html
    assert "<nav" in html
    assert "<footer" in html

    soup = BeautifulSoup(html, "html.parser")
    html_tag = soup.find("html")
    assert html_tag is not None and html_tag.get("lang") == "en-IN"

    h1_tags = soup.find_all("h1")
    assert len(h1_tags) == 1, f"{url} has {len(h1_tags)} h1 tags"
    h1_text = re.sub(r"\s+", " ", h1_tags[0].get_text(strip=True))
    assert h1_text and h1_text in re.sub(r"\s+", " ", html)

    canonical = soup.find("link", rel="canonical")
    assert canonical and canonical.get("href", "").endswith(url)

    og_title = soup.find("meta", property="og:title")
    og_url = soup.find("meta", property="og:url")
    assert og_title and og_title.get("content")
    assert og_url and og_url.get("content", "").endswith(url)

    ld_json = soup.find("script", type="application/ld+json")
    assert ld_json and "Sourcewright Advisory Pvt. Ltd." in ld_json.string

    for a in soup.find_all("a", href=True):
        href = a["href"]
        if href.startswith(("http://", "https://", "mailto:", "tel:", "#")):
            continue
        path_only = href.split("#")[0].split("?")[0]
        assert not path_only.endswith(".html"), f"Internal .html link on {url}: {href}"


@pytest.mark.parametrize("old_file,target_name,fragment", LEGACY_HTML_REDIRECTS)
def test_legacy_html_redirects(client, old_file, target_name, fragment):
    resp = client.get(f"/{old_file}", follow=False)
    assert resp.status_code == 301
    expected = reverse(target_name)
    if fragment:
        expected = f"{expected}#{fragment}"
    assert resp["Location"] == expected


@override_settings(DEBUG=False)
def test_custom_404_page(client):
    resp = client.get("/nonexistent-route-xyz/")
    assert resp.status_code == 404
    html = resp.content.decode("utf-8")
    assert "<header" in html
    assert "<nav" in html
    assert "<footer" in html
    assert "Page not found" in html
    assert "The page you are looking for does not exist or has moved." in html
    soup = BeautifulSoup(html, "html.parser")
    robots = soup.find("meta", attrs={"name": "robots"})
    assert robots and "noindex" in robots.get("content", "")


@pytest.mark.parametrize("path", NOINDEX_PATHS)
def test_noindex_pages(client, path):
    resp = client.get(path)
    soup = BeautifulSoup(resp.content.decode("utf-8"), "html.parser")
    robots = soup.find("meta", attrs={"name": "robots"})
    assert robots and "noindex" in robots.get("content", ""), f"Missing noindex on {path}"


@override_settings(DEBUG=False, ALLOW_STYLEGUIDE=False)
def test_styleguide_access_control_in_prod(client, db):
    resp_anon = client.get("/styleguide/")
    assert resp_anon.status_code == 404

    staff_user = User.objects.create_user(username="staff", password="pw", is_staff=True)
    client.force_login(staff_user)
    resp_staff = client.get("/styleguide/")
    assert resp_staff.status_code == 200


@override_settings(DEMO_MODE=False)
def test_sitemap_xml(client):
    resp = client.get("/sitemap.xml")
    assert resp.status_code == 200
    root = ET.fromstring(resp.content)
    ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    locs = [el.text for el in root.findall(".//sm:loc", ns)]
    assert len(locs) == len(PUBLIC_SITEMAP_NAMES)
    for name in PUBLIC_SITEMAP_NAMES:
        expected_path = reverse(name)
        assert any(loc.endswith(expected_path) for loc in locs), f"Missing {expected_path} in sitemap"
    assert not any(loc.endswith("/styleguide/") for loc in locs)
    assert not any(loc.endswith("/booking-confirmation/") for loc in locs)


@override_settings(DEMO_MODE=True)
def test_sitemap_xml_empty_in_demo_mode(client):
    resp = client.get("/sitemap.xml")
    assert resp.status_code == 200
    root = ET.fromstring(resp.content)
    ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    locs = [el.text for el in root.findall(".//sm:loc", ns)]
    assert locs == []


@override_settings(SITE_URL="https://www.sourcewright.in", DEMO_MODE=False)
def test_robots_txt(client):
    resp = client.get("/robots.txt")
    assert resp.status_code == 200
    body = resp.content.decode("utf-8")
    assert "Disallow: /styleguide/" in body
    assert "Disallow: /booking-confirmation/" in body
    assert "Sitemap: https://www.sourcewright.in/sitemap.xml" in body


@override_settings(SITE_URL="https://www.sourcewright.in", DEMO_MODE=True)
def test_robots_txt_disallow_all_in_demo_mode(client):
    resp = client.get("/robots.txt")
    assert resp.status_code == 200
    body = resp.content.decode("utf-8")
    assert "Disallow: /" in body
    assert "Allow: /" not in body


def test_demo_banner_and_noindex_flag(client):
    with override_settings(DEMO_MODE=True):
        demo_html = client.get(reverse("home")).content.decode("utf-8")
        soup_demo = BeautifulSoup(demo_html, "html.parser")
        robots_demo = soup_demo.find("meta", attrs={"name": "robots"})
        assert robots_demo and robots_demo.get("content") == "noindex"
        banner = soup_demo.select_one(".demo-banner")
        assert banner and "Concept project for an academic assignment. Firm, people and figures are fictional." in banner.get_text()

    with override_settings(DEMO_MODE=False):
        live_html = client.get(reverse("home")).content.decode("utf-8")
        soup_live = BeautifulSoup(live_html, "html.parser")
        robots_live = soup_live.find("meta", attrs={"name": "robots"})
        assert robots_live and robots_live.get("content") == "index,follow"
        assert soup_live.select_one(".demo-banner") is None


def test_chrome_visibility_rules(client):
    # Header CTA hidden on contact & booking-confirmation
    for name in ("contact", "booking_confirmation"):
        html = client.get(reverse(name)).content.decode("utf-8")
        soup = BeautifulSoup(html, "html.parser")
        actions = soup.select_one(".header__actions")
        assert actions is not None
        assert actions.select_one("a.btn") is None, f"Header CTA unexpectedly shown on {name}"

    # Sticky bar hidden on contact, booking-confirmation, diagnostic-intake
    for name in ("contact", "booking_confirmation", "diagnostic_intake"):
        html = client.get(reverse(name)).content.decode("utf-8")
        assert "mobile-sticky-bar" not in html
        assert "has-sticky-bar" not in html

    # Sticky bar present on home
    home_html = client.get(reverse("home")).content.decode("utf-8")
    assert "mobile-sticky-bar" in home_html
    assert "has-sticky-bar" in home_html
