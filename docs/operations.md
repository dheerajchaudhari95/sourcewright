# Sourcewright Advisory - Operations Guide

## 1. Environment Variables (`server/.env.example`)

| Variable | Default (Dev) | Prod Requirement | Purpose |
| :--- | :--- | :--- | :--- |
| `DJANGO_SECRET_KEY` | `dev-only-insecure-secret-key` | Required | Django cryptographic signing key |
| `DJANGO_DEBUG` | `True` (`dev.py`) | `False` (`prod.py`) | Debug mode toggle |
| `DJANGO_ALLOWED_HOSTS` | `localhost,127.0.0.1` | Required | Comma-separated allowed hostnames |
| `DATABASE_URL` | `sqlite:///db.sqlite3` | PostgreSQL URI | Database connection string (`dj-database-url`) |
| `SITE_URL` | `http://127.0.0.1:8000` | Required, public origin | Canonical URL, sitemap, email links (must not contain `localhost` or `127.0.0.1` in `prod.py`) |
| `ALLOW_STYLEGUIDE` | `True` (`dev.py`) | `False` | Expose `/styleguide/` to anonymous visitors |
| `DEMO_MODE` | `True` | Set `False` for launch | Shows demo notices, suppresses external emails, keeps example booking state |
| `SW_API_MODE` | `live` | `live` | Set `mock` only for isolated browser-storage mode |
| `ADMIN_URL_PATH` | `manage/` | Custom unguessable path | Admin URL mount path (`/{ADMIN_URL_PATH}`) |
| `PRIVACY_POLICY_VERSION` | `2026-10-01` | Current version string | Stored on lead and subscriber consent records |
| `DATA_RETENTION_MONTHS` | `24` | `24` | Age threshold for `purge_expired_data` |
| `IP_HASH_SALT` | `dev-only-ip-hash-salt` | Required non-empty secret | Salt for SHA-256 IP hashing (`hash_ip`) |
| `TRUSTED_PROXY_COUNT` | `0` | Reverse proxy hop count | Number of trusted proxy hops for `X-Forwarded-For` (`get_client_ip` and DRF `NUM_PROXIES`) |
| `REDIS_URL` | Empty | Optional Redis URI | Uses Redis cache in `prod.py` when set; otherwise falls back to `DatabaseCache` |
| `LEAD_NOTIFY_EMAILS` | `hello@sourcewright.in` | Team inbox list | Comma-separated internal alert recipients |
| `DEFAULT_FROM_EMAIL` | `Sourcewright Advisory <hello@sourcewright.in>` | Verified sender | Outbound `From` header |
| `EMAIL_HOST` / `EMAIL_PORT` / `EMAIL_HOST_USER` / `EMAIL_HOST_PASSWORD` / `EMAIL_USE_TLS` | Dev uses console backend | SMTP credentials | Outbound SMTP transport in `prod.py` |
| `EMAIL_SEND_TO_VISITORS` | `False` | `True` when live | Enables visitor email confirmations (forced `False` while `DEMO_MODE=True`) |
| `TURNSTILE_SITE_KEY` / `TURNSTILE_SECRET_KEY` | Empty (disabled) | Optional keys | Enables Cloudflare Turnstile verification when set |
| `THROTTLE_LEADS` | `5/hour` | `5/hour` | Per-IP rate limit on `POST /api/v1/leads/` |
| `THROTTLE_NEWSLETTER` | `5/hour` | `5/hour` | Per-IP rate limit on `POST /api/v1/newsletter/` |
| `THROTTLE_INTAKE` | `120/hour` | `120/hour` | Per-IP rate limit on `/api/v1/intake/` |
| `THROTTLE_FIT_CHECKS` | `60/hour` | `60/hour` | Per-IP rate limit on `POST /api/v1/fit-checks/` |

---

## 2. Admin Access & Groups

Create a superuser for Django admin (`http://127.0.0.1:8000/manage/`):
```powershell
python server/manage.py migrate
python server/manage.py createsuperuser
```

Migration `leads/0002_create_sales_group.py` automatically creates the **Sales** group with `view_lead` and `change_lead` permissions. Assign non-admin team members `is_staff=True` plus the **Sales** group for read/update lead access without superuser privileges.

---

## 3. Operational Management Commands

- **Seed demo records (`is_demo=True`):**
  ```powershell
  python server/manage.py seed_demo_data
  ```
- **Retention purge (older than `DATA_RETENTION_MONTHS`):**
  ```powershell
  python server/manage.py purge_expired_data --dry-run
  python server/manage.py purge_expired_data
  ```
- **Export a lead and its linked intake drafts (JSON):**
  ```powershell
  python server/manage.py export_lead SW-2026-0001
  ```
- **Delete a lead and its linked intake drafts (right to erasure):**
  ```powershell
  python server/manage.py delete_lead SW-2026-0001
  ```

- **Check cache configuration and database cache table:**
  ```powershell
  python server/manage.py createcachetable
  python server/manage.py check_cache
  ```
- **Run test suite against PostgreSQL (Docker one-liner):**
  macOS/Linux:
  ```bash
  docker run --rm --name sw-pg -e POSTGRES_PASSWORD=postgres -e POSTGRES_DB=sourcewright -p 5432:5432 -d postgres:16 && sleep 3 && DATABASE_URL=postgres://postgres:postgres@127.0.0.1:5432/sourcewright pytest server; docker stop sw-pg
  ```
  Windows PowerShell:
  ```powershell
  docker run --rm --name sw-pg -e POSTGRES_PASSWORD=postgres -e POSTGRES_DB=sourcewright -p 5432:5432 -d postgres:16; Start-Sleep 3; $env:DATABASE_URL="postgres://postgres:postgres@127.0.0.1:5432/sourcewright"; python -m pytest server; docker stop sw-pg
  ```

---

## 4. Backup, Retention, and Demo-to-Live Switch

- **Runtime parity:** Production and CI use Python `3.13` (`.python-version`).
- **Backups:** Schedule automated daily PostgreSQL dumps (`pg_dump`) in production and store encrypted backups outside the web host.
- **Retention:** Schedule `python server/manage.py purge_expired_data` weekly via cron/worker; run `--dry-run` before changing `DATA_RETENTION_MONTHS`.
- **Canonical copy audit note:** The copy audit checks frames with `DEMO_MODE=True` (default in dev and QA).
- **Switching from Demo to Live (`DEMO_MODE=False`):**
  1. Set `DJANGO_SETTINGS_MODULE=config.settings.prod`, a strong `DJANGO_SECRET_KEY`, a unique `IP_HASH_SALT`, PostgreSQL `DATABASE_URL`, and public `SITE_URL`.
  2. Set `DEMO_MODE=False`, `EMAIL_SEND_TO_VISITORS=True`, SMTP credentials, `LEAD_NOTIFY_EMAILS`, and `TRUSTED_PROXY_COUNT` matching your load balancer.
  3. Set a non-obvious `ADMIN_URL_PATH` and set `ALLOW_STYLEGUIDE=False`.
  4. Run `python server/manage.py migrate`, `python server/manage.py createcachetable` (if `REDIS_URL` is unset), `python server/manage.py check_cache`, `python server/manage.py collectstatic --noinput`, and purge any earlier demo records (`Lead.objects.filter(is_demo=True)`).
