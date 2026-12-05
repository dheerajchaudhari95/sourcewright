# Sourcewright Advisory - Render Deployment Guide

Follow these steps to deploy Sourcewright Advisory to Render using the Blueprint in [`render.yaml`](../render.yaml).

## 1. Push Code to a Private GitHub Repository

1. Create a **private** repository on GitHub (never commit `.env`, SQLite files, or real secrets).
2. Add the GitHub remote and push `main`:
   ```bash
   git remote add origin https://github.com/<your-org-or-user>/<your-repo>.git
   git push -u origin main
   ```
3. Update the CI badge URL at the top of [`README.md`](../README.md) with your GitHub `<owner>/<repo>`.

## 2. Create the Render Blueprint

1. Open the Render Dashboard -> **New +** -> **Blueprint**.
2. Connect your private GitHub repository and select branch **`main`**.
3. Render automatically reads [`render.yaml`](../render.yaml), creating:
   - PostgreSQL database: **`sourcewright-db`** (`plan: free`)
   - Python web service: **`sourcewright-web`** (`runtime: python`, `plan: free`, `buildCommand: ./build.sh`, `healthCheckPath: /healthz/`, `PYTHON_VERSION: 3.13`, `autoDeployTrigger: checksPass`)
4. Review the Blueprint prompt:
   - Enter the initial admin credentials requested (`sync: false`): **`ADMIN_BOOTSTRAP_USERNAME`**, **`ADMIN_BOOTSTRAP_EMAIL`**, and **`ADMIN_BOOTSTRAP_PASSWORD`**.
   - Auto-generated variables (`DJANGO_SECRET_KEY`, `IP_HASH_SALT`), database wiring (`DATABASE_URL`), and initial demo seed (`SEED_DEMO_ON_DEPLOY=true`) are configured automatically by the Blueprint.
5. Click **Apply** to start the first build (`SITE_URL` is not needed manually on first deploy because `prod.py` falls back to Render's automatic `RENDER_EXTERNAL_URL` and accepts `RENDER_EXTERNAL_HOSTNAME`).

## 3. Verify `/healthz/` and Clean Up First-Deploy Variables

1. Once status shows **Live**, open `<RENDER_EXTERNAL_URL>/healthz/`. Expected response:
   ```json
   {"status": "ok"}
   ```
2. **Immediately open `sourcewright-web` -> Environment:**
   - **Delete `ADMIN_BOOTSTRAP_PASSWORD`** so the temporary bootstrap password is not stored in service config.
   - Change **`SEED_DEMO_ON_DEPLOY`** from `true` to `false`.

## 4. Create Additional Admin Users Later (If Needed)

- On paid instances (with Render Shell), run `python server/manage.py createsuperuser` from the web service Shell.
- Your initial superuser is already created on the first free-plan deploy from `ADMIN_BOOTSTRAP_*` (via `python server/manage.py bootstrap_admin` in `build.sh`). Sign in at `<RENDER_EXTERNAL_URL>/manage/` (or your custom `ADMIN_URL_PATH`).

## 5. Seeded Demo Data Note

When `DEMO_MODE=true` and `SEED_DEMO_ON_DEPLOY=true`, `build.sh` runs `python server/manage.py seed_demo_data` once. `seed_demo_data` is idempotent: if any `is_demo=True` lead already exists, it prints `demo data already present` and exits without inserting duplicates. Setting `SEED_DEMO_ON_DEPLOY=false` after the first deploy avoids unnecessary command checks on future builds.

## 6. Custom Domain Setup

1. In **sourcewright-web** -> **Settings** -> **Custom Domains**, add `www.sourcewright.in` (and apex `sourcewright.in` redirect if desired) and create the CNAME/ALIAS DNS records shown by Render.
2. Wait for Render's automatic TLS certificate provisioning to show **Verified / Issued**.
3. Update Environment variables:
   - `SITE_URL` = `https://www.sourcewright.in`
   - `DJANGO_ALLOWED_HOSTS` = `www.sourcewright.in,sourcewright.in`
4. Redeploy and confirm `<SITE_URL>/healthz/` and `<SITE_URL>/` load over HTTPS with valid canonical tags.

## 7. Security Tightening Schedule

1. **HSTS (`3600` -> `31536000`):** Keep `SECURE_HSTS_SECONDS=3600` for at least 7 days after custom domain HTTPS is verified. Once confirmed stable, set `SECURE_HSTS_SECONDS=31536000` and redeploy.
2. **CSP (`Content-Security-Policy-Report-Only` -> `Content-Security-Policy`):** Review Render runtime logs for any `CSP violation:` entries from `/csp-report/`. Only after confirming zero unexpected violations across public pages (and verifying admin compatibility), set `CSP_REPORT_ONLY=False` and redeploy.

## 8. Demo-to-Live Launch Checklist

- [ ] Upgrade Render PostgreSQL from `free` to a paid plan (free Postgres expires in 30 days and has no backups) and configure automated backups / off-host `pg_dump`.
- [ ] Upgrade Render web service from `free` to `starter` (prevents idle spin-down and enables Render Shell + scheduled Cron Jobs for daily `purge_expired_data`).
- [ ] Verify DNS records (**SPF**, **DKIM**, **DMARC**) for your sending domain with your HTTP email API provider (Resend or Brevo).
- [ ] Set email environment variables: `EMAIL_BACKEND`, `RESEND_API_KEY` (or `BREVO_API_KEY`), `DEFAULT_FROM_EMAIL`, `LEAD_NOTIFY_EMAILS`, and `EMAIL_SEND_TO_VISITORS=true`.
- [ ] Update firm settings if needed (`FIRM_*` or `DEFAULT_FROM_EMAIL`) and set `DEMO_MODE=false` (removes demo top banner, switches `robots.txt` to `Allow: /`, populates `sitemap.xml`, switches `<meta name="robots">` back to `index,follow`, and activates live visitor emails).
- [ ] Set a non-obvious `ADMIN_URL_PATH` (e.g., `ops-portal-94a/`), ensure `ALLOW_STYLEGUIDE=false`, and delete any `Lead.objects.filter(is_demo=True)` / demo subscribers / drafts before opening traffic.
- [ ] Optionally set `SENTRY_DSN`, `REDIS_URL`, and Cloudflare `TURNSTILE_SITE_KEY` / `TURNSTILE_SECRET_KEY`.
