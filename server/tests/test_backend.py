import importlib
import json
import os
import re
import sys
import threading
import time
from datetime import timedelta
from io import StringIO

from django.contrib.auth.models import Group, User
from django.core import mail
from django.core.exceptions import ImproperlyConfigured
from django.core.management import call_command
from django.test import override_settings
from django.urls import reverse
from django.utils import timezone
import pytest
from rest_framework.test import APIClient

from core.security import hash_ip, hash_token, sign_form_timestamp
from intake.models import IntakeDraft
from leads.models import FitCheckResult, Lead, next_lead_reference
from newsletter.models import NewsletterSubscriber


def _old_ts() -> str:
    return sign_form_timestamp(now=time.time() - 10)


def _fresh_ts() -> str:
    return sign_form_timestamp(now=time.time())


@pytest.mark.parametrize(
    "bad_site_url",
    ["", "http://localhost:8000", "http://127.0.0.1:8000", "https://localhost"],
)
def test_prod_rejects_missing_or_local_site_url(monkeypatch, bad_site_url):
    monkeypatch.setenv("DJANGO_SECRET_KEY", "test-prod-secret")
    monkeypatch.setenv("IP_HASH_SALT", "test-prod-salt")
    monkeypatch.setenv("DATABASE_URL", "sqlite:///tmp.sqlite3")
    if bad_site_url:
        monkeypatch.setenv("SITE_URL", bad_site_url)
    else:
        monkeypatch.delenv("SITE_URL", raising=False)

    sys.modules.pop("config.settings.prod", None)
    with pytest.raises(ImproperlyConfigured):
        importlib.import_module("config.settings.prod")


def test_lead_validation_required_fields_phone_and_email(db):
    client = APIClient()
    # Missing required fields & consent
    resp = client.post(
        "/api/v1/leads/",
        {"formStartedAt": _old_ts()},
        format="json",
    )
    assert resp.status_code == 400
    fields = resp.json()["fields"]
    for req in ("fullName", "company", "phone", "email", "consent"):
        assert fields[req] == "This field is required"

    # Invalid phone and email
    resp_bad = client.post(
        "/api/v1/leads/",
        {
            "fullName": "Rohit <b>Malhotra</b>",
            "company": "Malhotra Home Furnishings",
            "phone": "123",
            "email": "not-an-email",
            "consent": True,
            "formStartedAt": _old_ts(),
        },
        format="json",
    )
    assert resp_bad.status_code == 400
    assert resp_bad.json()["fields"]["email"] == "Enter a valid email address"
    assert "phone" in resp_bad.json()["fields"]


@pytest.mark.parametrize(
    "valid_phone",
    ["9810000000", "+91 98100 00000", "+91-98100-00000", "09810000000"],
)
def test_lead_indian_phone_formats_and_token_ip_hashing(db, valid_phone):
    client = APIClient()
    resp = client.post(
        "/api/v1/leads/",
        {
            "fullName": "Rohit <b>Malhotra</b>",
            "company": "Malhotra Home Furnishings",
            "phone": valid_phone,
            "email": "rohit@malhotrafurnishings.in",
            "consent": True,
            "formStartedAt": _old_ts(),
        },
        format="json",
        REMOTE_ADDR="203.0.113.42",
    )
    assert resp.status_code == 201
    body = resp.json()
    assert re.match(r"^SW-\d{4}-\d{4}$", body["reference"])
    assert body["firstName"] == "Rohit"

    lead = Lead.objects.get(reference=body["reference"])
    assert lead.full_name == "Rohit Malhotra"  # HTML stripped
    assert lead.confirmation_token_hash != body["confirmationToken"]
    assert lead.confirmation_token_hash == hash_token(body["confirmationToken"])
    assert lead.ip_hash != "203.0.113.42"
    assert lead.ip_hash == hash_ip("203.0.113.42")


def test_confirmation_endpoint_requires_matching_token(db):
    client = APIClient()
    create_resp = client.post(
        "/api/v1/leads/",
        {
            "fullName": "Neha Bansal",
            "company": "Oakline Living",
            "phone": "+91 98100 00002",
            "email": "neha@oaklineliving.in",
            "consent": True,
            "formStartedAt": _old_ts(),
        },
        format="json",
    )
    data = create_resp.json()
    ref = data["reference"]
    tok = data["confirmationToken"]

    assert client.get(f"/api/v1/confirmations/{ref}/").status_code == 404
    assert client.get(f"/api/v1/confirmations/{ref}/?token=wrong-token").status_code == 404

    ok = client.get(f"/api/v1/confirmations/{ref}/?token={tok}")
    assert ok.status_code == 200
    assert ok.json() == {
        "firstName": "Neha",
        "email": "neha@oaklineliving.in",
        "reference": ref,
    }


def test_lead_reference_concurrent_uniqueness(transactional_db):
    from django.db import connections

    refs = []
    errors = []
    lock = threading.Lock()
    year = timezone.now().year

    def worker():
        try:
            r = next_lead_reference(year)
            with lock:
                refs.append(r)
        except Exception as exc:
            with lock:
                errors.append(exc)
        finally:
            connections.close_all()

    threads = [threading.Thread(target=worker) for _ in range(10)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()

    assert not errors
    assert len(refs) == 10
    assert len(set(refs)) == 10
    for r in refs:
        assert re.match(rf"^SW-{year}-\d{{4}}$", r)


def test_honeypot_time_trap_and_csrf(db):
    csrf_client = APIClient(enforce_csrf_checks=True)
    no_csrf = csrf_client.post(
        "/api/v1/leads/",
        {
            "fullName": "A",
            "company": "B",
            "phone": "9810000000",
            "email": "a@b.com",
            "consent": True,
            "formStartedAt": _old_ts(),
        },
        format="json",
    )
    assert no_csrf.status_code == 403

    client = APIClient()
    # Honeypot filled returns fake 201 and stores nothing
    hp = client.post(
        "/api/v1/leads/",
        {
            "fullName": "Bot User",
            "company": "Bot Co",
            "phone": "9810000000",
            "email": "bot@example.com",
            "consent": True,
            "website": "http://spam.example",
            "formStartedAt": _old_ts(),
        },
        format="json",
    )
    assert hp.status_code == 201
    assert Lead.objects.count() == 0

    # Time trap (< 3s) rejected cleanly
    fast = client.post(
        "/api/v1/leads/",
        {
            "fullName": "Fast User",
            "company": "Fast Co",
            "phone": "9810000000",
            "email": "fast@example.com",
            "consent": True,
            "formStartedAt": _fresh_ts(),
        },
        format="json",
    )
    assert fast.status_code == 400
    assert Lead.objects.count() == 0


def test_rate_limit_returns_429(db):
    from django.core.cache import cache

    cache.clear()
    client = APIClient()
    for idx in range(5):
        r = client.post(
            "/api/v1/newsletter/",
            {
                "email": f"rate{idx}@example.com",
                "consent": True,
                "formStartedAt": _old_ts(),
            },
            format="json",
        )
        assert r.status_code == 202

    blocked = client.post(
        "/api/v1/newsletter/",
        {
            "email": "rate_blocked@example.com",
            "consent": True,
            "formStartedAt": _old_ts(),
        },
        format="json",
    )
    assert blocked.status_code == 429
    cache.clear()


@override_settings(
    DEMO_MODE=False,
    EMAIL_SEND_TO_VISITORS=True,
    EMAIL_BACKEND="django.core.mail.backends.locmem.EmailBackend",
    LEAD_NOTIFY_EMAILS=["team@sourcewright.in"],
)
def test_emails_sent_in_live_mode_and_newsletter_double_opt_in(db, django_capture_on_commit_callbacks):
    from django.core.cache import cache

    cache.clear()
    mail.outbox.clear()
    client = APIClient()

    with django_capture_on_commit_callbacks(execute=True):
        lead_resp = client.post(
            "/api/v1/leads/",
            {
                "fullName": "Arjun Mehta",
                "company": "Mehta Interiors",
                "phone": "+91 98100 12345",
                "email": "arjun@mehtainteriors.in",
                "consent": True,
                "formStartedAt": _old_ts(),
            },
            format="json",
        )
    assert lead_resp.status_code == 201
    assert len(mail.outbox) == 2
    subjects = [m.subject for m in mail.outbox]
    ref = lead_resp.json()["reference"]
    assert f"We have your request, {ref}" in subjects
    assert f"New request {ref}: Mehta Interiors" in subjects

    mail.outbox.clear()
    with django_capture_on_commit_callbacks(execute=True):
        sub_resp = client.post(
            "/api/v1/newsletter/",
            {
                "email": "SUB@Example.com",
                "consent": True,
                "formStartedAt": _old_ts(),
            },
            format="json",
        )
    assert sub_resp.status_code == 202
    assert len(mail.outbox) == 1
    body_text = mail.outbox[0].body
    confirm_m = re.search(r"/newsletter/confirm/([^/\s]+)/", body_text)
    unsub_m = re.search(r"/newsletter/unsubscribe/([^/\s]+)/", body_text)
    assert confirm_m and unsub_m

    sub = NewsletterSubscriber.objects.get(email="sub@example.com")
    assert sub.status == "pending"

    c_resp = client.get(f"/newsletter/confirm/{confirm_m.group(1)}/", follow=False)
    assert c_resp.status_code == 302
    assert c_resp["Location"] == "/newsletter/confirmed/"
    sub.refresh_from_db()
    assert sub.status == "confirmed"
    assert sub.confirmed_at is not None

    u_resp = client.get(f"/newsletter/unsubscribe/{unsub_m.group(1)}/", follow=False)
    assert u_resp.status_code == 302
    assert u_resp["Location"] == "/newsletter/unsubscribed/"
    sub.refresh_from_db()
    assert sub.status == "unsubscribed"


@override_settings(
    DEMO_MODE=True,
    EMAIL_SEND_TO_VISITORS=True,
    EMAIL_BACKEND="django.core.mail.backends.locmem.EmailBackend",
)
def test_emails_not_sent_to_outbox_in_demo_mode(db, django_capture_on_commit_callbacks):
    from django.core.cache import cache

    cache.clear()
    mail.outbox.clear()
    client = APIClient()
    with django_capture_on_commit_callbacks(execute=True):
        r = client.post(
            "/api/v1/leads/",
            {
                "fullName": "Demo Person",
                "company": "Demo Woodworks",
                "phone": "9810000009",
                "email": "demo@example.com",
                "consent": True,
                "formStartedAt": _old_ts(),
            },
            format="json",
        )
    assert r.status_code == 201
    assert len(mail.outbox) == 0
    lead = Lead.objects.get(reference=r.json()["reference"])
    assert lead.confirmation_email_status == "logged_demo"
    assert lead.is_demo is True


def test_intake_lifecycle_and_fit_check_no_pii(db):
    client = APIClient()
    # Create draft
    c = client.post("/api/v1/intake/", {}, format="json")
    assert c.status_code == 201
    draft_id = c.json()["draftId"]
    resume_tok = c.json()["resumeToken"]

    # Unauthorized without token
    assert client.get(f"/api/v1/intake/{draft_id}/").status_code == 404

    # Save step 3 skipped
    put_resp = client.put(
        f"/api/v1/intake/{draft_id}/",
        {"step": 3, "data": {"inputs": {"spare-capacity": "Under 10%"}}, "skipped": True},
        format="json",
        HTTP_X_RESUME_TOKEN=resume_tok,
    )
    assert put_resp.status_code == 200
    assert put_resp.json()["skippedSteps"] == [3]

    # Resume draft
    get_resp = client.get(f"/api/v1/intake/{draft_id}/", HTTP_X_RESUME_TOKEN=resume_tok)
    assert get_resp.status_code == 200
    assert get_resp.json()["currentStep"] == 3
    assert get_resp.json()["data"]["step3"]["inputs"]["spare-capacity"] == "Under 10%"

    # Submit creating lead from contact details
    sub_resp = client.post(
        f"/api/v1/intake/{draft_id}/submit/",
        {
            "fullName": "Kiran Patel",
            "company": "Patel Craft",
            "phone": "9811122233",
            "email": "kiran@patelcraft.in",
            "consent": True,
        },
        format="json",
        HTTP_X_RESUME_TOKEN=resume_tok,
    )
    assert sub_resp.status_code == 200
    ref = sub_resp.json()["reference"]
    draft = IntakeDraft.objects.get(draft_id=draft_id)
    assert draft.status == "submitted"
    assert draft.lead.reference == ref
    assert draft.lead.source == "intake"

    # Quick fit check stores anonymous result
    fit_resp = client.post(
        "/api/v1/fit-checks/",
        {
            "answers": {"q1": "Residential furniture", "q2": "10 to 30"},
            "result": "A good fit",
            "recommendedStages": ["Delivery and installation", "Finishing"],
        },
        format="json",
    )
    assert fit_resp.status_code == 201
    assert FitCheckResult.objects.count() == 1


def test_sales_group_permissions_and_management_commands(db, client):
    sales_group = Group.objects.get(name="Sales")
    codenames = set(sales_group.permissions.values_list("codename", flat=True))
    assert codenames == {"view_lead", "change_lead"}

    sales_user = User.objects.create_user(username="sales1", password="pw", is_staff=True)
    sales_user.groups.add(sales_group)
    client.force_login(sales_user)
    assert client.get("/manage/leads/lead/").status_code == 200
    assert client.get("/manage/newsletter/newslettersubscriber/").status_code == 403

    # Seed, export, purge (dry-run & real), delete commands
    call_command("seed_demo_data")
    first_lead = Lead.objects.order_by("created_at").first()
    assert first_lead is not None

    out_export = StringIO()
    call_command("export_lead", first_lead.reference, stdout=out_export)
    exported = json.loads(out_export.getvalue())
    assert exported["reference"] == first_lead.reference

    # Age a lead past retention cutoff
    old_time = timezone.now() - timedelta(days=30 * 30)
    Lead.objects.filter(pk=first_lead.pk).update(created_at=old_time)

    dry_out = StringIO()
    call_command("purge_expired_data", "--dry-run", stdout=dry_out)
    assert "leads=1" in dry_out.getvalue()
    assert Lead.objects.filter(pk=first_lead.pk).exists()

    purge_out = StringIO()
    call_command("purge_expired_data", stdout=purge_out)
    assert "leads=1" in purge_out.getvalue()
    assert not Lead.objects.filter(pk=first_lead.pk).exists()

    # Delete remaining lead via right-to-erasure command
    remaining = Lead.objects.first()
    assert remaining is not None
    call_command("delete_lead", remaining.reference)
    assert not Lead.objects.filter(pk=remaining.pk).exists()


@pytest.mark.parametrize(
    "route,expected_h1",
    [
        ("/newsletter/confirmed/", "You are subscribed"),
        ("/newsletter/unsubscribed/", "You have been unsubscribed"),
    ],
)
def test_new_newsletter_pages(client, route, expected_h1):
    resp = client.get(route)
    assert resp.status_code == 200
    html = resp.content.decode("utf-8")
    assert expected_h1 in html
    assert '<meta name="robots" content="noindex">' in html
    assert "<header" in html and "<nav" in html and "<footer" in html


def test_decision_facing_appended_to_lead_message(db):
    client = APIClient()
    resp = client.post(
        "/api/v1/leads/",
        {
            "fullName": "Suresh Gupta",
            "company": "Gupta Furnishers",
            "phone": "9810011223",
            "email": "suresh@guptafurnishers.in",
            "decisionFacing": "Evaluating finishing partner vs second spray booth.",
            "consent": True,
            "formStartedAt": _old_ts(),
        },
        format="json",
    )
    assert resp.status_code == 201
    lead = Lead.objects.get(reference=resp.json()["reference"])
    assert "Decision facing us: Evaluating finishing partner vs second spray booth." in lead.message


def test_intake_submit_without_lead_or_contact_returns_400(db):
    client = APIClient()
    create_r = client.post("/api/v1/intake/", {}, format="json")
    assert create_r.status_code == 201
    draft_id = create_r.json()["draftId"]
    resume_tok = create_r.json()["resumeToken"]

    sub_r = client.post(
        f"/api/v1/intake/{draft_id}/submit/",
        {"businessName": "Only Name", "data": {"inputs": {"p1-business-name": "Only Name"}}},
        format="json",
        HTTP_X_RESUME_TOKEN=resume_tok,
    )
    assert sub_r.status_code == 400
    assert sub_r.json() == {"error": "A contact request is needed before the intake can be submitted."}


def test_newsletter_demo_confirm_url_reissues_and_hidden_in_live(db):
    from django.core.cache import cache

    cache.clear()
    client = APIClient()
    with override_settings(DEMO_MODE=True):
        r1 = client.post(
            "/api/v1/newsletter/",
            {"email": "demo.nl@example.com", "consent": True, "formStartedAt": _old_ts()},
            format="json",
        )
        assert r1.status_code == 202
        url1 = r1.json().get("demoConfirmUrl")
        assert url1 and url1.startswith("/newsletter/confirm/")

        r2 = client.post(
            "/api/v1/newsletter/",
            {"email": "demo.nl@example.com", "consent": True, "formStartedAt": _old_ts()},
            format="json",
        )
        url2 = r2.json().get("demoConfirmUrl")
        assert url2 and url2 != url1
        # Old token no longer valid, new token confirms cleanly
        assert client.get(url1).status_code == 404
        assert client.get(url2).status_code == 302
        sub = NewsletterSubscriber.objects.get(email="demo.nl@example.com")
        assert sub.status == "confirmed"
        assert sub.consent_text_version == "newsletter-2026-12-05"

        # Already confirmed subscriber does not leak status or return demoConfirmUrl
        r3 = client.post(
            "/api/v1/newsletter/",
            {"email": "demo.nl@example.com", "consent": True, "formStartedAt": _old_ts()},
            format="json",
        )
        assert r3.status_code == 202
        assert "demoConfirmUrl" not in r3.json()

    cache.clear()
    with override_settings(DEMO_MODE=False, EMAIL_BACKEND="django.core.mail.backends.locmem.EmailBackend"):
        r_live = client.post(
            "/api/v1/newsletter/",
            {"email": "live.nl@example.com", "consent": True, "formStartedAt": _old_ts()},
            format="json",
        )
        assert r_live.status_code == 202
        assert "demoConfirmUrl" not in r_live.json()


def test_trusted_proxy_ip_extraction_and_throttle_sharing():
    from django.test import RequestFactory
    from core.security import get_client_ip
    from core.api_base import LeadsThrottle

    rf = RequestFactory()
    req = rf.get("/", HTTP_X_FORWARDED_FOR="1.1.1.1, 2.2.2.2, 3.3.3.3", REMOTE_ADDR="10.0.0.9")

    with override_settings(TRUSTED_PROXY_COUNT=0):
        assert get_client_ip(req) == "10.0.0.9"
        assert LeadsThrottle().get_ident(req) == "10.0.0.9"

    with override_settings(TRUSTED_PROXY_COUNT=1):
        assert get_client_ip(req) == "3.3.3.3"
        assert LeadsThrottle().get_ident(req) == "3.3.3.3"

    with override_settings(TRUSTED_PROXY_COUNT=2):
        assert get_client_ip(req) == "2.2.2.2"
        assert LeadsThrottle().get_ident(req) == "2.2.2.2"


def test_prod_cache_selection_and_check_cache_command(monkeypatch):
    monkeypatch.setenv("DJANGO_SECRET_KEY", "test-prod-secret")
    monkeypatch.setenv("IP_HASH_SALT", "test-prod-salt")
    monkeypatch.setenv("SITE_URL", "https://www.sourcewright.in")
    monkeypatch.setenv("DATABASE_URL", "sqlite:///tmp.sqlite3")

    monkeypatch.delenv("REDIS_URL", raising=False)
    sys.modules.pop("config.settings.prod", None)
    prod_db = importlib.import_module("config.settings.prod")
    assert prod_db.CACHES["default"]["BACKEND"] == "django.core.cache.backends.db.DatabaseCache"

    monkeypatch.setenv("REDIS_URL", "redis://127.0.0.1:6379/1")
    sys.modules.pop("config.settings.prod", None)
    prod_redis = importlib.import_module("config.settings.prod")
    assert prod_redis.CACHES["default"]["BACKEND"] == "django.core.cache.backends.redis.RedisCache"

    out = StringIO()
    call_command("check_cache", stdout=out)
    assert "Cache check passed" in out.getvalue()


def test_security_headers_and_token_route_cache_control(db, client):
    from django.core.cache import cache

    cache.clear()
    # Home title, Referrer-Policy, footer h2
    home_r = client.get("/")
    assert home_r.status_code == 200
    assert home_r["Referrer-Policy"] == "strict-origin-when-cross-origin"
    home_html = home_r.content.decode("utf-8")
    assert "<title>Independent sourcing advice for furniture makers | Sourcewright Advisory</title>" in home_html
    assert '<h2 class="footer__heading">' in home_html

    # Token-bearing routes must emit Cache-Control no-store
    bc_r = client.get("/booking-confirmation/")
    assert "no-store" in bc_r["Cache-Control"]
    assert bc_r["Referrer-Policy"] == "strict-origin-when-cross-origin"

    api = APIClient()
    l_r = api.post(
        "/api/v1/leads/",
        {
            "fullName": "Cache Check",
            "company": "Cache Wood",
            "phone": "9810099887",
            "email": "cache@wood.in",
            "consent": True,
            "formStartedAt": _old_ts(),
        },
        format="json",
    )
    ref = l_r.json()["reference"]
    tok = l_r.json()["confirmationToken"]
    conf_r = api.get(f"/api/v1/confirmations/{ref}/?token={tok}")
    assert "no-store" in conf_r["Cache-Control"]

    nl_r = api.post(
        "/api/v1/newsletter/",
        {"email": "cache.nl@example.com", "consent": True, "formStartedAt": _old_ts()},
        format="json",
    )
    sub = NewsletterSubscriber.objects.get(email="cache.nl@example.com")
    confirm_url = nl_r.json()["demoConfirmUrl"]
    nc_r = client.get(confirm_url, follow=False)
    assert "no-store" in nc_r["Cache-Control"]

    # Create fresh unsub token to test unsubscribe route header directly
    from core.security import generate_token
    unsub_plain, unsub_hash = generate_token()
    sub.unsubscribe_token_hash = unsub_hash
    sub.save(update_fields=["unsubscribe_token_hash"])
    nu_r = client.get(f"/newsletter/unsubscribe/{unsub_plain}/", follow=False)
    assert "no-store" in nu_r["Cache-Control"]
