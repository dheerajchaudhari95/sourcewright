# Sourcewright Advisory

A Django 5 website for **Sourcewright Advisory Pvt. Ltd.** (an independent sourcing advisory for residential furniture makers in India), structured with server-rendered templates, clean URLs, automated QA checks, and an authoritative copy source.

> [!NOTE]
> **Project Status (Phase A):** Server-rendered Django foundation serving all pages cleanly with zero database models yet. Forms and draft persistence continue to run in `mock` mode via `server/static/js/core/api.js` using browser storage until Phase B connects `/api/v1` endpoints. Firm, partners, clients, and figures are fictional.

---

## Folder Map

| Path | Purpose |
| :--- | :--- |
| `server/config/` | Django settings (`settings/base.py`, `dev.py`, `prod.py`), WSGI/ASGI entrypoints, root `urls.py` |
| `server/core/` | Shared navigation/breadcrumb data (`navigation.py`) and template context processor (`context_processors.py`) |
| `server/pages/` | Page views (`views.py`), URL routes + 301 legacy redirects (`urls.py`), and `sitemaps.py` |
| `server/templates/` | `base.html`, reusable `partials/`, `pages/` templates, `robots.txt` |
| `server/static/` | Self-hosted WOFF2 fonts, CSS (`tokens.css`, `base.css`, `components.css`, `document.css`), vanilla JS, `favicon.svg` |
| `server/tests/` | `pytest-django` suite verifying routes, clean URLs, SEO tags, 301 redirects, `robots.txt`, and `sitemap.xml` |
| `server/requirements/` | `base.txt`, `dev.txt`, and `prod.txt` (`gunicorn`, `whitenoise`, `psycopg`) |
| `content/` | Authoritative copy source (`copy-source.txt`) |
| `tools/` | QA suite (`qa/run-all.js`, `qa/golden/`), copy audit (`audit_copy.py`), em-dash check (`check-em-dash.py`) |
| `docs/` | Architecture (`architecture.md`), API contract (`api-contract.md`), Figma source (`design/SourceWright.fig`), archived QA (`qa-history/`) |

---

## Local Setup (Windows)

1. Create and activate a Python virtual environment, then install Django + QA dev dependencies:
   ```powershell
   py -m venv .venv
   .venv\Scripts\activate
   pip install -r server/requirements/dev.txt
   npm install
   ```
   (If working inside `server/`, run `pip install -r requirements/dev.txt`.)

2. Optionally copy `server/.env.example` to `server/.env` and customize `DJANGO_SECRET_KEY` or `SITE_URL`.

3. Start the Django development server on `http://127.0.0.1:8000/`:
   ```powershell
   python server/manage.py runserver
   ```
   Or using npm:
   ```powershell
   npm run dev
   ```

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
