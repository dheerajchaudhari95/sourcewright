# Sourcewright Advisory - Operations Guide

## 1. Environment Variables (`server/.env.example`)

| Variable | Default (Dev) | Prod Requirement | Purpose |
| :--- | :--- | :--- | :--- |
| `DJANGO_SECRET_KEY` | `dev-only-insecure-secret-key` | Required unique secret | Django cryptographic signing key (dev/example placeholders rejected in `prod.py`) |
| `DJANGO_DEBUG` | `True` (`dev.py`) | `False` (`prod.py`) | Debug mode toggle |
| `DJANGO_ALLOWED_HOSTS` | `localhost,127.0.0.1` | Comma list (+ auto `RENDER_EXTERNAL_HOSTNAME`) | Allowed `Host` header values |
| `SITE_URL` | `http://127.0.0.1:8000` | Required public origin | Canonical URL, sitemap, email links, `CSRF_TRUSTED_ORIGINS` |
| `DATABASE_URL` | `sqlite:///db.sqlite3` | PostgreSQL URI | Database URL (`conn_max_age=60`, `conn_health_checks=True`, SSL required for remote hosts) |
| `ALLOW_STYLEGUIDE` | `True` (`dev.py`) | `False` | Expose `/styleguide/` to anonymous visitors |
| `DEMO_MODE` | `True` | Set `False` for launch | Shows top demo banner, sets `noindex` + `Disallow: /` + empty sitemap, suppresses visitor emails |
| `SW_API_MODE` | `live` | `live` | Set `mock` only for isolated browser-storage mode |
| `ADMIN_URL_PATH` | `manage/` | Custom unguessable path | Admin URL mount path (`/{ADMIN_URL_PATH}`) |
| `PRIVACY_POLICY_VERSION` | `2026-10-01` | Current version string | Stored on lead and subscriber consent records |
| `DATA_RETENTION_MONTHS` | `24` | `24` | Age threshold for `purge_expired_data` |
| `IP_HASH_SALT` | `dev-only-ip-hash-salt` | Required unique secret | Salt for SHA-256 IP hashing (`hash_ip`) |
| `TRUSTED_PROXY_COUNT` | `0` | `1` on Render | Trusted proxy hop count for `X-Forwarded-For` (`get_client_ip` and DRF `NUM_PROXIES`) |
| `REDIS_URL` | Empty | Optional Redis URI | Uses Redis cache in `prod.py` when set; otherwise falls back to `DatabaseCache` |
| `SECURE_HSTS_SECONDS` | `3600` | `3600` -> `31536000` | HSTS duration (increase to `31536000` after 1 week of stable HTTPS) |
| `CSP_REPORT_ONLY` | `True` | `True` initially | Emits `Content-Security-Policy-Report-Only`; set `False` to enforce |
| `SENTRY_DSN` | Empty | Optional Sentry DSN | Initializes Sentry with `send_default_pii=False` and PII scrubber |
| `LEAD_NOTIFY_EMAILS` | `hello@sourcewright.in` | Team inbox list | Comma-separated internal alert recipients |
| `DEFAULT_FROM_EMAIL` | `Sourcewright Advisory <hello@sourcewright.in>` | Verified sender | Outbound `From` header |
| `EMAIL_BACKEND` | Dev uses console backend | SMTP or `django-anymail` backend | Set `anymail.backends.resend.EmailBackend` or `anymail.backends.brevo.EmailBackend` on Render free plan |
| `EMAIL_HOST` / `EMAIL_PORT` / `EMAIL_HOST_USER` / `EMAIL_HOST_PASSWORD` / `EMAIL_USE_TLS` | Empty | SMTP credentials (paid/non-blocked hosts) | Standard Django SMTP settings |
| `EMAIL_SEND_TO_VISITORS` | `False` | `True` when live | Enables visitor email confirmations (forced `False` while `DEMO_MODE=True`) |
| `RESEND_API_KEY` / `BREVO_API_KEY` | Empty | Optional API token | Used automatically when `EMAIL_BACKEND` starts with `anymail.` |
| `TURNSTILE_SITE_KEY` / `TURNSTILE_SECRET_KEY` | Empty (disabled) | Optional keys | Enables Cloudflare Turnstile verification when set |
| `THROTTLE_LEADS` / `THROTTLE_NEWSLETTER` / `THROTTLE_INTAKE` / `THROTTLE_FIT_CHECKS` / `THROTTLE_CSP_REPORT` | `5/hour`, `5/hour`, `120/hour`, `60/hour`, `60/minute` | Same | Per-IP rate limits |

---

## 2. Production Security Posture, Headers, & Deploy Checks

### Documented `manage.py check --deploy` Warnings
Running `python server/manage.py check --deploy` with `DJANGO_SETTINGS_MODULE=config.settings.prod` passes cleanly (exit code `0`) with three intentional, documented warnings:

1. **`security.W005` (`SECURE_HSTS_INCLUDE_SUBDOMAINS` is `False`):** Left `False` intentionally because `*.onrender.com` is a shared platform domain and custom domains may host unrelated mail or verification subdomains over plain HTTP/non-HTTPS services. Only enable if every subdomain under your apex domain is guaranteed HTTPS.
2. **`security.W019` (`X_FRAME_OPTIONS` is `"SAMEORIGIN"` instead of `"DENY"`):** Intentionally set to `"SAMEORIGIN"` because `/sourcing-blueprint/` and `/sample-blueprint/` embed `/sample-blueprint/document/?embed=1` in a same-origin `<iframe>`. `Content-Security-Policy` also specifies `frame-ancestors 'self'`.
3. **`security.W021` (`SECURE_HSTS_PRELOAD` is `False`):** Intentionally `False` while rolling out HTTPS cleanly (`SECURE_HSTS_SECONDS=3600`). Browser HSTS preload submission is effectively irreversible and requires `max-age >= 31536000` plus `includeSubDomains`.

### SSL Redirect Exemption for `/healthz/`
`SECURE_REDIRECT_EXEMPT = [r"^healthz/$"]` is set in `prod.py` alongside `SECURE_SSL_REDIRECT = True`. Render's internal health probe calls `/healthz/` directly over HTTP without an `X-Forwarded-Proto: https` header; exempting only `/healthz/` prevents a `301` redirect loop while keeping HTTPS mandatory for every other route.

### Content-Security-Policy (Report-Only -> Enforcing)
- `SecurityHeadersMiddleware` emits a per-request cryptographic nonce on every response (`request.csp_nonce`) matching both inline scripts in `base.html` (Organization JSON-LD and `window.SW_CONFIG`) and the embed initialization script in `sample-blueprint-document.html`.
- `style-src 'self' 'unsafe-inline'` is retained temporarily as tracked tech debt because `674` inline `style=` attributes remain in page templates (`3` in partials and `19` in email templates). Moving these to utility classes is tracked as future cleanup.
- Browser violation reports POSTed to `/csp-report/` log only the sanitized `directive` and query-stripped `blocked_uri` (no PII, `document-uri`, cookies, or headers) and are rate limited (`60/minute`).
- **Switching from Report-Only to Enforcing:**
  1. Monitor application logs for any `CSP violation:` warnings after deploying with `CSP_REPORT_ONLY=True`.
  2. Resolve any unexpected external hosts or inline violations. (If enabling Cloudflare Turnstile, add `https://challenges.cloudflare.com` to `script-src` and `frame-src`.)
  3. Check Django admin (`/manage/`) inline scripts if enforcing globally, then set `CSP_REPORT_ONLY=False` in the Render Environment tab and redeploy so the header changes from `Content-Security-Policy-Report-Only` to `Content-Security-Policy`.

### Staged HSTS Rollout
`SECURE_HSTS_SECONDS` defaults to `3600` (1 hour) so DNS/TLS mistakes recover quickly. After running stably over HTTPS for one full week with custom domain TLS active, set `SECURE_HSTS_SECONDS=31536000` (1 year) in Render environment variables and redeploy.

---

## 3. Render Free Plan Limits & Email Delivery

When hosting on Render's free tier (`render.yaml`), account for these platform constraints before going live:

- **PostgreSQL 30-day expiry:** Render Free PostgreSQL instances expire and are deleted 30 days after creation (or 90 days on older legacy tiers; check your Render dashboard countdown). Upgrade to a paid PostgreSQL plan before launch or export regularly via `pg_dump`.
- **No automated backups on Free Postgres:** Manual `pg_dump` exports are the only backup mechanism until upgrading to a paid Render Postgres plan.
- **Web service spin-down:** Free web services spin down after 15 minutes of inactivity, causing a cold-start delay (often 15 to 50 seconds) on the next request.
- **Outbound SMTP ports blocked:** Render blocks outbound SMTP ports (`25`, `465`, `587`) on free web services (and restricts SMTP broadly). Live transactional emails should use an HTTP API provider via `django-anymail`.

### Optional HTTP Email API (`django-anymail`)
`django-anymail` is included in `server/requirements/prod.txt` and remains inactive unless switched via environment variables:

- **Resend:**
  - `EMAIL_BACKEND=anymail.backends.resend.EmailBackend`
  - `RESEND_API_KEY=re_xxxxxxxxx`
- **Brevo:**
  - `EMAIL_BACKEND=anymail.backends.brevo.EmailBackend`
  - `BREVO_API_KEY=xkeysib-xxxxxxxxx`
- Set `DEFAULT_FROM_EMAIL` to an address on your verified domain (for example, `Sourcewright Advisory <hello@sourcewright.in>`) and `EMAIL_SEND_TO_VISITORS=True` (when `DEMO_MODE=False`).

### DNS Records for Live Email
Before switching `DEMO_MODE=False`, configure these DNS TXT/CNAME records on your sending domain through your email provider (Resend, Brevo, or SMTP host):
- **SPF (`TXT`):** Lists authorized mail servers/IPs that may send mail for your domain (prevents spoofing).
- **DKIM (`TXT` or `CNAME`):** Cryptographic public keys used by receiving servers to verify email integrity and domain ownership.
- **DMARC (`TXT` at `_dmarc.<domain>`):** Policy (`p=quarantine` or `p=reject`) telling inbox providers how to handle mail failing SPF/DKIM alignment and where to send aggregate reports.

---

## 4. Admin Access & Groups

Create a superuser locally (`http://127.0.0.1:8000/manage/`):
```powershell
python server/manage.py migrate
python server/manage.py createsuperuser
python server/manage.py changepassword <username>
```

On Render's free tier (where interactive SSH/shell is unavailable), use `python server/manage.py bootstrap_admin` via `ADMIN_BOOTSTRAP_USERNAME`, `ADMIN_BOOTSTRAP_EMAIL`, and `ADMIN_BOOTSTRAP_PASSWORD`, then delete `ADMIN_BOOTSTRAP_PASSWORD` immediately afterwards (see [`docs/deployment.md`](deployment.md)).

Migration `leads/0002_create_sales_group.py` creates the **Sales** group with `view_lead` and `change_lead` permissions. Assign non-admin team members `is_staff=True` plus the **Sales** group for lead handling without superuser rights.

---

## 5. Operational Management Commands & Maintenance

- **Retention purge (`DATA_RETENTION_MONTHS`, default `24`):**
  Run daily via a Render Cron Job (paid plans) calling `cd server && python manage.py purge_expired_data`, or run manually from your workstation against an external/admin database connection while on the free tier:
  ```powershell
  python server/manage.py purge_expired_data --dry-run
  python server/manage.py purge_expired_data
  ```
- **Seed demo records (`is_demo=True`, only when `DEMO_MODE=True`):**
  ```powershell
  python server/manage.py seed_demo_data
  ```
- **Export / Delete a lead by reference (right to access / erasure):**
  ```powershell
  python server/manage.py export_lead SW-2026-0001
  python server/manage.py delete_lead SW-2026-0001
  ```
- **Cache verification (`DatabaseCache` or `RedisCache`):**
  ```powershell
  python server/manage.py createcachetable
  python server/manage.py check_cache
  ```
- **Backup & Restore (Paid Render PostgreSQL or external Postgres):**
  Export using the External Database URL from the Render dashboard:
  ```bash
  pg_dump --format=custom --no-owner --no-acl "$EXTERNAL_DATABASE_URL" -f sourcewright_backup.dump
  ```
  Restore into an empty target database:
  ```bash
  pg_restore --no-owner --no-acl --dbname="$TARGET_DATABASE_URL" sourcewright_backup.dump
  ```
- **Run test suite against PostgreSQL locally (Docker one-liner):**
  macOS/Linux:
  ```bash
  docker run --rm --name sw-pg -e POSTGRES_PASSWORD=postgres -e POSTGRES_DB=sourcewright -p 5432:5432 -d postgres:16 && sleep 3 && DATABASE_URL=postgres://postgres:postgres@127.0.0.1:5432/sourcewright pytest server; docker stop sw-pg
  ```
  Windows PowerShell:
  ```powershell
  docker run --rm --name sw-pg -e POSTGRES_PASSWORD=postgres -e POSTGRES_DB=sourcewright -p 5432:5432 -d postgres:16; Start-Sleep 3; $env:DATABASE_URL="postgres://postgres:postgres@127.0.0.1:5432/sourcewright"; python -m pytest server; docker stop sw-pg
  ```
