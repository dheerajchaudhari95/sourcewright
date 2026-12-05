# Sourcewright Advisory

[![CI](https://github.com/OWNER/REPO/actions/workflows/ci.yml/badge.svg)](https://github.com/OWNER/REPO/actions/workflows/ci.yml)

> [!TIP]
> Update `OWNER/REPO` in the CI badge URL above to match your private GitHub repository slug after pushing.

A Django 5 website for **Sourcewright Advisory Pvt. Ltd.** (an independent sourcing advisory for residential furniture makers in India), structured with server-rendered templates, clean URLs, automated QA checks, and an authoritative copy source.

Production and CI use Python `3.13` (`.python-version`).

> [!NOTE]
> **Project Status (Phase B):** Server-rendered Django 5.2 application backed by SQLite (dev) / PostgreSQL (prod) with DRF `/api/v1/` endpoints, CSRF + spam protection, email templates, admin views, and operations commands. `DEMO_MODE=True` is enabled by default so forms display demo notices and suppress external visitor emails. Firm, partners, clients, and figures are fictional.

---

## Folder Map

| Path | Purpose |
| :--- | :--- |
| `server/config/` | Django settings (`settings/base.py`, `dev.py`, `prod.py`), WSGI/ASGI entrypoints, root `urls.py` |
| `server/core/` | Shared navigation/breadcrumbs (`navigation.py`), context processor, security helpers, email dispatch |
| `server/pages/` | Page views (`views.py`), URL routes + 301 legacy redirects (`urls.py`), and `sitemaps.py` |
| `server/leads/` | Lead, LeadSequence, FitCheckResult models, API views, admin, management commands |
| `server/newsletter/` | Double opt-in NewsletterSubscriber models, API/confirm/unsubscribe views, admin |
| `server/intake/` | Multi-step IntakeDraft server persistence models, API views, admin |
| `server/templates/` | `base.html`, reusable `partials/`, `pages/` templates, `emails/` templates, `robots.txt` |
| `server/static/` | Self-hosted WOFF2 fonts, CSS (`tokens.css`, `base.css`, `components.css`, `document.css`), vanilla JS, `favicon.svg` |
| `server/tests/` | `pytest-django` suite covering routes, SEO, API validation, spam controls, emails, and commands |
| `server/requirements/` | `base.txt`, `dev.txt`, and `prod.txt` (`gunicorn`, `whitenoise`, `psycopg`) |
| `content/` | Authoritative copy source (`copy-source.txt`) |
| `tools/` | QA suite (`qa/run-all.js`, `qa/golden/`), copy audit (`audit_copy.py`), em-dash check (`check-em-dash.py`) |
| `docs/` | Architecture (`architecture.md`), API contract (`api-contract.md`), data model (`data-model.md`), operations (`operations.md`), Figma source (`design/SourceWright.fig`), archived QA (`qa-history/`) |

---

## Local Setup

Production and CI run Python `3.13` (pinned in `.python-version`).

### Windows PowerShell

```powershell
py -m venv .venv
.venv\Scripts\activate
pip install -r server/requirements/dev.txt
npm install
Copy-Item server\.env.example server\.env
python server/manage.py migrate
python server/manage.py createsuperuser
python server/manage.py changepassword <username>
python server/manage.py runserver
```

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r server/requirements/dev.txt
npm install
cp server/.env.example server/.env
python server/manage.py migrate
python server/manage.py createsuperuser
python server/manage.py changepassword <username>
python server/manage.py runserver
```

(`changepassword` sets or resets a local admin password whenever needed; omit it if you set the password interactively during `createsuperuser`.)

Open `http://127.0.0.1:8000/` for the site and `http://127.0.0.1:8000/manage/` for Django admin. For Render production deployment instructions, see [`docs/deployment.md`](docs/deployment.md).

---

## Testing and QA

Run the `pytest-django` test suite:
```powershell
npm run test
```

Run the full automated QA suite (boots Django `runserver` on a free port, crawls all clean URLs and static assets, checks overflow at 1440/1024/768/390, verifies 12-page A4 document geometry, runs axe-core accessibility, runs the canonical copy audit, and scans for em dashes):
```powershell
npm run qa
```

Run the canonical copy audit standalone:
```powershell
npm run audit:copy
```
