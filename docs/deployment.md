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
   - Python web service: **`sourcewright-web`** (`runtime: python`, `plan: free`, `buildCommand: ./build.sh`, `healthCheckPath: /healthz/`, `PYTHON_VERSION: 3.13`)
4. Review the Blueprint prompt:
   - **`SITE_URL`** (`sync: false`): enter a temporary placeholder like `https://sourcewright-web.onrender.com` (or fill it immediately after the first URL is assigned).
   - Auto-generated variables (`DJANGO_SECRET_KEY`, `IP_HASH_SALT`) and database wiring (`DATABASE_URL`) are filled automatically by Render.
5. Click **Apply** to start the first build.

## 3. Fill `SITE_URL` & Verify `/healthz/`

1. Copy the exact URL assigned on the **`sourcewright-web`** service header (for example, `https://sourcewright-web.onrender.com`).
2. Go to **sourcewright-web** -> **Environment** -> edit **`SITE_URL`** to that exact `https://...` URL (without trailing slash) -> **Save Changes**.
3. Trigger **Manual Deploy** -> **Deploy latest commit** (or wait for the env-change redeploy). Note: `RENDER_EXTERNAL_HOSTNAME` is automatically accepted in `ALLOWED_HOSTS`, and `SITE_URL` populates `CSRF_TRUSTED_ORIGINS` and canonical/email URLs.
4. Once status shows **Live**, open `<SITE_URL>/healthz/`. Expected response:
   ```json
   {"status": "ok"}
   ```

## 4. Create the Admin User

### Option A: Paid Instance (Render Shell available)
1. Open **sourcewright-web** -> **Shell**.
2. Run:
   ```bash
   python server/manage.py createsuperuser
   ```
   Follow the prompts for username, email, and password.

### Option B: Free Plan (No interactive shell)
1. Go to **sourcewright-web** -> **Environment** -> add these temporary variables:
   - `ADMIN_BOOTSTRAP_USERNAME`: e.g. `admin`
   - `ADMIN_BOOTSTRAP_EMAIL`: e.g. `hello@sourcewright.in`
   - `ADMIN_BOOTSTRAP_PASSWORD`: choose a strong temporary password
2. Click **Save Changes** and run **Manual Deploy** -> **Deploy latest commit**. `build.sh` runs `python server/manage.py bootstrap_admin`, creating the superuser only if no superuser exists yet.
3. **Immediately return to Environment and DELETE `ADMIN_BOOTSTRAP_PASSWORD`** (and optionally `ADMIN_BOOTSTRAP_USERNAME` / `ADMIN_BOOTSTRAP_EMAIL`) so the password is not left stored in service config.
4. Sign in at `<SITE_URL>/manage/` (or your custom `ADMIN_URL_PATH`).

## 5. Optional Demo Data Seeding

While `DEMO_MODE` is `true`, you can populate realistic demo leads (`is_demo=True`) without a shell:
1. Add `SEED_DEMO_ON_DEPLOY` = `true` in **Environment** -> **Save Changes**.
2. Redeploy (`build.sh` runs `python server/manage.py seed_demo_data` only when both `DEMO_MODE=true` and `SEED_DEMO_ON_DEPLOY=true`).
3. Remove `SEED_DEMO_ON_DEPLOY` afterwards if you want subsequent deploys not to re-seed deleted demo rows.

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
