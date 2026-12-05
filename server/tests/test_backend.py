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
    monkeypatch.delenv("RENDER_EXTERNAL_URL", raising=False)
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
    from leads.models import LeadSequence

    year = timezone.now().year
    worker_count = 10

    for run_idx in range(5):
        if run_idx % 2 == 0:
            # Exercise the cold-start race where no LeadSequence row exists yet
            LeadSequence.objects.filter(year=year).delete()

        refs = []
        errors = []
        lock = threading.Lock()
        barrier = threading.Barrier(worker_count, timeout=10)

        def worker():
            try:
                barrier.wait()
                r = next_lead_reference(year)
                with lock:
                    refs.append(r)
            except Exception as exc:
                with lock:
                    errors.append(exc)
            finally:
                connections.close_all()

        threads = [threading.Thread(target=worker) for _ in range(worker_count)]
        for t in threads:
            t.start()
        for t in threads:
            t.join()

        assert not errors, f"Run {run_idx + 1} errors: {errors}"
        assert len(refs) == worker_count
        assert len(set(refs)) == worker_count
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
    visitor_msg = next(m for m in mail.outbox if m.subject == f"We have your request, {ref}")
    deletion_line = "To have your details deleted, reply to this email and we will remove them."
    assert deletion_line in visitor_msg.body
    assert deletion_line in visitor_msg.alternatives[0][0]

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
    assert "Decision they are facing: Evaluating finishing partner vs second spray booth." in lead.message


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


def test_intake_email_and_admin_readable_labels(db, client):
    from core.emails import send_intake_team_email

    lead = Lead.objects.create(
        reference="SW-2026-0991",
        full_name="Asha Kulkarni",
        company="Kulkarni Timber Works",
        phone="9810009991",
        email="asha@kulkarnitimber.in",
        source="intake",
        is_demo=False,
        consent_given=True,
        consent_text_version="2026-10-01",
        consent_at=timezone.now(),
    )
    draft = IntakeDraft.objects.create(
        lead=lead,
        resume_token_hash=hash_token("tok-admin-1"),
        current_step=6,
        status="submitted",
        skipped_steps=[],
        is_demo=False,
        data={
            "step1": {"inputs": {"p1-business-name": "Kulkarni Timber Works", "p1-location": "Pune, Maharashtra"}},
            "step2": {"inputs": {"p2-monthly-orders": "180"}},
            "step3": {
                "inputs": {
                    "inhouse_stages": ["Component production", "Finishing"],
                    "p3-skill-components": "Strong",
                    "p3-skill-finishing": "Adequate",
                    "spare-capacity": "10 to 25%",
                    "supervisor": "Yes, for all stages",
                }
            },
            "step4": {"inputs": {"p4-machinery-budget": "Rs 30 Lakhs"}},
            "step5": {"inputs": {"p5-defect-rate": "1.5%"}},
            "step6": {"inputs": {"p6-cost-per-piece": "Rs 9,200"}},
        },
    )

    mail.outbox.clear()
    with override_settings(
        DEMO_MODE=False,
        EMAIL_BACKEND="django.core.mail.backends.locmem.EmailBackend",
        LEAD_NOTIFY_EMAILS=["hello@sourcewright.in"],
    ):
        send_intake_team_email(draft)

    assert len(mail.outbox) == 1
    msg = mail.outbox[0]
    html_body = msg.alternatives[0][0]
    for expected in (
        "Business name: Kulkarni Timber Works",
        "Location: Pune, Maharashtra",
        "Average monthly orders: 180",
        "In-house stages: Component production, Finishing",
        "Skill level: Finishing: Adequate",
        "Spare capacity: 10 to 25%",
        "Supervisor availability: Yes, for all stages",
        "Machinery investment budget: Rs 30 Lakhs",
        "Return or defect rate: 1.5%",
        "Estimated manufacturing cost per piece: Rs 9,200",
    ):
        assert expected in msg.body
    for raw_id in ("p1-business-name", "p2-monthly-orders", "p4-machinery-budget", "p6-cost-per-piece"):
        assert raw_id not in msg.body
        assert raw_id not in html_body
    for label in ("Business name", "Average monthly orders", "Spare capacity", "Supervisor availability"):
        assert label in html_body

    su = User.objects.create_superuser(username="admin_d", email="admin@sourcewright.in", password="pw")
    client.force_login(su)
    admin_resp = client.get(f"/manage/intake/intakedraft/{draft.pk}/change/")
    assert admin_resp.status_code == 200
    admin_html = admin_resp.content.decode("utf-8")
    assert "Average monthly orders" in admin_html
    assert "Supervisor availability" in admin_html
    assert "Raw JSON" in admin_html
    assert "collapse" in admin_html
    assert "p2-monthly-orders" in admin_html


def test_firm_settings_propagated_across_outputs(client):
    from bs4 import BeautifulSoup

    with override_settings(
        FIRM_NAME="Teakline Craft Advisory Pvt. Ltd.",
        FIRM_EMAIL="desk@teakline.example",
        FIRM_PHONE_DISPLAY="+91 99111 22222",
    ):
        resp = client.get("/")
        assert resp.status_code == 200
        html = resp.content.decode("utf-8")
        soup = BeautifulSoup(html, "html.parser")
        ld_json = json.loads(soup.find("script", type="application/ld+json").string)
        assert ld_json["name"] == "Teakline Craft Advisory Pvt. Ltd."
        assert ld_json["email"] == "desk@teakline.example"
        assert ld_json["telephone"] == "+91 99111 22222"
        assert "desk@teakline.example" in soup.select_one("footer").get_text()
        assert "+91 99111 22222" in html
        assert '"email": "desk@teakline.example"' in html


def test_prod_hardening_settings_and_render_hosts(monkeypatch):
    monkeypatch.setenv("SITE_URL", "https://www.sourcewright.in")
    monkeypatch.setenv("IP_HASH_SALT", "prod-unique-salt-value-12345")
    monkeypatch.setenv("DATABASE_URL", "postgres://u:p@db.example.com:5432/sourcewright")

    monkeypatch.setenv("DJANGO_SECRET_KEY", "dev-only-insecure-secret-key")
    sys.modules.pop("config.settings.prod", None)
    with pytest.raises(ImproperlyConfigured):
        importlib.import_module("config.settings.prod")

    monkeypatch.setenv("DJANGO_SECRET_KEY", "a-long-unique-prod-secret-key-0123456789abcdef0123456789")
    monkeypatch.setenv("DJANGO_ALLOWED_HOSTS", "www.sourcewright.in")
    monkeypatch.setenv("RENDER_EXTERNAL_HOSTNAME", "sourcewright-web.onrender.com")
    monkeypatch.setenv("EMAIL_BACKEND", "anymail.backends.resend.EmailBackend")
    monkeypatch.setenv("RESEND_API_KEY", "re_dummy_key")
    sys.modules.pop("config.settings.prod", None)
    prod = importlib.import_module("config.settings.prod")

    assert prod.DEBUG is False
    assert "www.sourcewright.in" in prod.ALLOWED_HOSTS
    assert "sourcewright-web.onrender.com" in prod.ALLOWED_HOSTS
    assert "https://www.sourcewright.in" in prod.CSRF_TRUSTED_ORIGINS
    assert "https://sourcewright-web.onrender.com" in prod.CSRF_TRUSTED_ORIGINS
    assert prod.SECURE_PROXY_SSL_HEADER == ("HTTP_X_FORWARDED_PROTO", "https")
    assert prod.SECURE_SSL_REDIRECT is True
    assert prod.SECURE_REDIRECT_EXEMPT == [r"^healthz/$"]
    assert prod.SESSION_COOKIE_SECURE is True
    assert prod.CSRF_COOKIE_SECURE is True
    assert prod.SECURE_HSTS_SECONDS == 3600
    assert prod.DATABASES["default"]["CONN_MAX_AGE"] == 60
    assert prod.DATABASES["default"]["CONN_HEALTH_CHECKS"] is True
    assert prod.DATABASES["default"]["OPTIONS"].get("sslmode") == "require"
    assert "anymail" in prod.INSTALLED_APPS
    assert prod.ANYMAIL["RESEND_API_KEY"] == "re_dummy_key"


def test_no_pii_in_captured_logs_and_json_formatter(db, caplog):
    import logging
    from core.logging import JsonConsoleFormatter

    formatter = JsonConsoleFormatter()
    rec = logging.LogRecord("sourcewright.leads", logging.INFO, __file__, 1, "Lead recorded reference=%s", ("SW-2026-0001",), None)
    parsed_json = json.loads(formatter.format(rec))
    assert parsed_json["level"] == "INFO"
    assert parsed_json["message"] == "Lead recorded reference=SW-2026-0001"

    caplog.set_level(logging.INFO)
    client = APIClient()
    pii_email = "vikram.pii@craftwood.example"
    pii_phone = "+91 98111 22334"
    pii_name = "Vikramaditya Kulkarni"
    resp = client.post(
        "/api/v1/leads/",
        {
            "fullName": pii_name,
            "company": "Craftwood Guild",
            "phone": pii_phone,
            "email": pii_email,
            "consent": True,
            "formStartedAt": _old_ts(),
        },
        format="json",
    )
    assert resp.status_code == 201
    log_text = caplog.text
    assert "Lead recorded reference=" in log_text
    assert pii_email not in log_text
    assert "98111" not in log_text
    assert pii_name not in log_text


def test_csp_report_only_header_nonces_and_report_endpoint(client, caplog):
    import logging
    from bs4 import BeautifulSoup
    from django.core.cache import cache

    cache.clear()
    resp = client.get("/")
    assert resp.status_code == 200
    assert resp["Permissions-Policy"] == "camera=(), microphone=(), geolocation=(), payment=()"
    csp = resp["Content-Security-Policy-Report-Only"]
    for directive in (
        "default-src 'self'",
        "style-src 'self' 'unsafe-inline'",
        "img-src 'self' data:",
        "font-src 'self'",
        "connect-src 'self'",
        "frame-src 'self'",
        "base-uri 'self'",
        "form-action 'self'",
        "frame-ancestors 'self'",
        "report-uri /csp-report/",
    ):
        assert directive in csp

    nonce_m = re.search(r"script-src 'self' 'nonce-([^']+)'", csp)
    assert nonce_m is not None
    nonce = nonce_m.group(1)

    soup = BeautifulSoup(resp.content.decode("utf-8"), "html.parser")
    inline_scripts = [s for s in soup.find_all("script") if not s.get("src")]
    assert len(inline_scripts) == 2
    for s in inline_scripts:
        assert s.get("nonce") == nonce

    # Document embed inline script also shares the per-request nonce
    doc_resp = client.get("/sample-blueprint/document/")
    doc_csp = doc_resp["Content-Security-Policy-Report-Only"]
    doc_nonce = re.search(r"script-src 'self' 'nonce-([^']+)'", doc_csp).group(1)
    doc_soup = BeautifulSoup(doc_resp.content.decode("utf-8"), "html.parser")
    for s in [el for el in doc_soup.find_all("script") if not el.get("src")]:
        assert s.get("nonce") == doc_nonce

    # /csp-report/ logs only directive and stripped blocked URI
    caplog.set_level(logging.WARNING, logger="sourcewright.security")
    caplog.clear()
    rep = client.post(
        "/csp-report/",
        data=json.dumps({
            "csp-report": {
                "document-uri": "https://www.sourcewright.in/contact/?secret=tok123",
                "referrer": "https://evil.example/?email=a@b.com",
                "violated-directive": "script-src-elem",
                "blocked-uri": "https://cdn.example.com/bad.js?token=secret999",
            }
        }),
        content_type="application/csp-report",
    )
    assert rep.status_code == 204
    assert "directive=script-src-elem" in caplog.text
    assert "blocked_uri=https://cdn.example.com/bad.js" in caplog.text
    assert "secret999" not in caplog.text
    assert "tok123" not in caplog.text


def test_sentry_before_send_strips_pii():
    from core.security import sanitize_sentry_event

    dirty = {
        "event_id": "abc",
        "user": {"email": "a@b.com", "ip_address": "1.2.3.4"},
        "request": {
            "url": "https://www.sourcewright.in/api/v1/leads/",
            "data": {"fullName": "Rohit"},
            "cookies": {"csrftoken": "secret"},
            "headers": {"Authorization": "Bearer x"},
            "query_string": "token=secret",
        },
    }
    clean = sanitize_sentry_event(dirty)
    assert "user" not in clean
    assert "data" not in clean["request"]
    assert "cookies" not in clean["request"]
    assert "headers" not in clean["request"]
    assert "query_string" not in clean["request"]


def test_healthz_ok_and_db_failure_returns_503(db, client, monkeypatch):
    ok_r = client.get("/healthz/")
    assert ok_r.status_code == 200
    assert ok_r.json() == {"status": "ok"}

    from django.db import connection

    def broken_cursor():
        raise RuntimeError("DB offline")

    with monkeypatch.context() as m:
        m.setattr(connection, "cursor", broken_cursor)
        err_r = client.get("/healthz/")
    assert err_r.status_code == 503
    assert err_r.json() == {"status": "error"}


def test_bootstrap_admin_command(db, monkeypatch):
    monkeypatch.delenv("ADMIN_BOOTSTRAP_USERNAME", raising=False)
    monkeypatch.delenv("ADMIN_BOOTSTRAP_EMAIL", raising=False)
    monkeypatch.delenv("ADMIN_BOOTSTRAP_PASSWORD", raising=False)
    out = StringIO()
    call_command("bootstrap_admin", stdout=out)
    assert User.objects.filter(is_superuser=True).count() == 0

    monkeypatch.setenv("ADMIN_BOOTSTRAP_USERNAME", "boot_admin")
    monkeypatch.setenv("ADMIN_BOOTSTRAP_EMAIL", "boot@sourcewright.in")
    monkeypatch.setenv("ADMIN_BOOTSTRAP_PASSWORD", "StrongTempPass!123")
    call_command("bootstrap_admin", stdout=out)
    u = User.objects.get(username="boot_admin")
    assert u.is_superuser is True

    # Idempotent: does not create a second superuser when one already exists
    monkeypatch.setenv("ADMIN_BOOTSTRAP_USERNAME", "second_admin")
    call_command("bootstrap_admin", stdout=out)
    assert not User.objects.filter(username="second_admin").exists()


def test_prod_site_url_and_render_fallback(monkeypatch):
    monkeypatch.setenv("DJANGO_SECRET_KEY", "prod-unique-secret-key-at-least-fifty-characters-long-0123456")
    monkeypatch.setenv("IP_HASH_SALT", "prod-unique-salt-12345")
    monkeypatch.setenv("DATABASE_URL", "sqlite:///tmp.sqlite3")
    monkeypatch.delenv("DJANGO_ALLOWED_HOSTS", raising=False)

    # 1. Only RENDER_EXTERNAL_URL set
    monkeypatch.delenv("SITE_URL", raising=False)
    monkeypatch.setenv("RENDER_EXTERNAL_URL", "https://sourcewright-web.onrender.com/")
    monkeypatch.setenv("RENDER_EXTERNAL_HOSTNAME", "sourcewright-web.onrender.com")
    sys.modules.pop("config.settings.prod", None)
    prod_render = importlib.import_module("config.settings.prod")
    assert prod_render.SITE_URL == "https://sourcewright-web.onrender.com"
    assert "sourcewright-web.onrender.com" in prod_render.ALLOWED_HOSTS
    assert "https://sourcewright-web.onrender.com" in prod_render.CSRF_TRUSTED_ORIGINS

    # 2. Both SITE_URL and RENDER_EXTERNAL_URL set -> SITE_URL takes precedence
    monkeypatch.setenv("SITE_URL", "https://www.sourcewright.in")
    sys.modules.pop("config.settings.prod", None)
    prod_custom = importlib.import_module("config.settings.prod")
    assert prod_custom.SITE_URL == "https://www.sourcewright.in"
    assert "https://www.sourcewright.in" in prod_custom.CSRF_TRUSTED_ORIGINS

    # 3. RENDER_EXTERNAL_URL pointing to localhost raises
    monkeypatch.delenv("SITE_URL", raising=False)
    monkeypatch.setenv("RENDER_EXTERNAL_URL", "http://localhost:8000")
    sys.modules.pop("config.settings.prod", None)
    with pytest.raises(ImproperlyConfigured):
        importlib.import_module("config.settings.prod")

    # 4. Neither set raises
    monkeypatch.delenv("RENDER_EXTERNAL_URL", raising=False)
    sys.modules.pop("config.settings.prod", None)
    with pytest.raises(ImproperlyConfigured):
        importlib.import_module("config.settings.prod")


def test_seed_demo_data_idempotent(db):
    out1 = StringIO()
    call_command("seed_demo_data", stdout=out1)
    counts_after_first = (
        Lead.objects.count(),
        NewsletterSubscriber.objects.count(),
        IntakeDraft.objects.count(),
    )
    assert counts_after_first[0] == 2

    out2 = StringIO()
    call_command("seed_demo_data", stdout=out2)
    assert "demo data already present" in out2.getvalue()
    assert (
        Lead.objects.count(),
        NewsletterSubscriber.objects.count(),
        IntakeDraft.objects.count(),
    ) == counts_after_first


def test_dev_vs_prod_static_and_page_cache_control(client, tmp_path):
    from django.contrib.staticfiles.storage import staticfiles_storage
    from django.http import HttpResponse
    from django.test import RequestFactory
    from whitenoise.middleware import WhiteNoiseMiddleware

    # Dev page and static responses carry Cache-Control: no-cache
    page_r = client.get("/")
    assert page_r.status_code == 200
    assert page_r["Cache-Control"] == "no-cache"

    static_r = client.get("/static/js/pages/quick-fit-check.js")
    assert static_r.status_code == 200
    assert static_r["Cache-Control"] == "no-cache"

    # Production uses CompressedManifestStaticFilesStorage + hashed long cache lifetimes (not no-cache)
    prod_static_root = tmp_path / "staticfiles"
    with override_settings(
        DEBUG=False,
        DEV_NO_CACHE=False,
        STATIC_ROOT=str(prod_static_root),
        STORAGES={
            "default": {"BACKEND": "django.core.files.storage.FileSystemStorage"},
            "staticfiles": {"BACKEND": "whitenoise.storage.CompressedManifestStaticFilesStorage"},
        },
        WHITENOISE_USE_FINDERS=False,
        WHITENOISE_AUTOREFRESH=False,
        WHITENOISE_MAX_AGE=60,
        WHITENOISE_ADD_HEADERS_FUNCTION=None,
        WHITENOISE_STATIC_PREFIX="/static/",
    ):
        call_command("collectstatic", "--noinput", verbosity=0)
        wn = WhiteNoiseMiddleware(lambda req: HttpResponse("fallback"))
        hashed_files = [u for u in wn.files if "/static/css/base." in u and u.endswith(".css") and u != "/static/css/base.css"]
        assert hashed_files, "Expected hashed base.<hash>.css in CompressedManifestStaticFilesStorage output"
        rf = RequestFactory()
        prod_req = rf.get(hashed_files[0])
        prod_static_resp = wn.serve(wn.files[hashed_files[0]], prod_req)
        assert "no-cache" not in prod_static_resp["Cache-Control"]
        assert "immutable" in prod_static_resp["Cache-Control"]

        prod_page_resp = client.get("/")
        assert prod_page_resp.get("Cache-Control") != "no-cache"
