# Sourcewright Advisory - Architecture

## 1. Directory Tree

```text
d:/DPM/
├── server/                                # Django 5 project root
│   ├── config/
│   │   ├── settings/
│   │   │   ├── base.py                    # Shared apps, middleware, WhiteNoise, template context
│   │   │   ├── dev.py                     # SQLite, DEBUG=True, ALLOW_STYLEGUIDE=True
│   │   │   └── prod.py                    # PostgreSQL via DATABASE_URL, TLS/HSTS, ManifestStaticFilesStorage
│   │   ├── asgi.py
│   │   ├── urls.py                        # Clean routes, robots.txt, sitemap.xml, favicon.svg, 404/500 handlers
│   │   └── wsgi.py
│   ├── core/
│   │   ├── api_base.py                    # CSRF-enforced DRF base view, throttles, size/spam checks
│   │   ├── context_processors.py          # Site info, active nav/mobile/footer links, canonical URL, JSON-LD, SW_CONFIG
│   │   ├── emails.py                      # Transaction-safe email helpers (console in DEMO_MODE)
│   │   ├── navigation.py                  # Single source of truth for navigation, chrome toggles, breadcrumbs
│   │   └── security.py                    # Salted IP hashing, SHA-256 token utils, signed timestamps, Turnstile
│   ├── leads/                             # Lead, LeadSequence, FitCheckResult models, API, admin, commands
│   ├── newsletter/                        # NewsletterSubscriber double opt-in & unsubscribe models, API, views, admin
│   ├── intake/                            # 6-step IntakeDraft server persistence models, API, admin
│   ├── pages/
│   │   ├── sitemaps.py                    # Public pages sitemap (excludes styleguide & booking-confirmation)
│   │   ├── urls.py                        # Clean URLs with trailing slashes + 301 legacy .html redirects
│   │   └── views.py                       # StaticPageView (CSRF cookie), styleguide access gate, 301 redirects, 404/500
│   ├── templates/
│   │   ├── base.html                      # Shared layout, SEO meta, Open Graph, JSON-LD, window.SW_CONFIG, chrome
│   │   ├── emails/                        # Text and HTML email templates (lead, newsletter, intake)
│   │   ├── robots.txt                     # Rendered with SITE_URL and utility Disallow directives
│   │   ├── partials/                      # _utility_bar, _header, _mobile_menu, _footer, _sticky_bar, _cta_band, _breadcrumb, _verdict_chip, _confidence_meter, _faq_item, _preview_frame
│   │   └── pages/                         # Server-rendered page templates + 404, 500, newsletter confirmed/unsubscribed
│   ├── static/
│   │   ├── css/                           # tokens.css, base.css, components.css, document.css
│   │   ├── fonts/                         # Self-hosted WOFF2 fonts (Inter & Source Serif 4)
│   │   ├── js/
│   │   │   ├── core/                      # config.js, api.js, main.js
│   │   │   └── pages/                     # Page-specific behavior modules
│   │   └── favicon.svg
│   ├── tests/                             # pytest-django functional, API, security, admin, & SEO tests
│   ├── requirements/                      # base.txt, dev.txt, prod.txt
│   ├── .env.example
│   ├── manage.py
│   └── pytest.ini
├── content/
│   └── copy-source.txt                    # Authoritative copy source
├── tools/
│   ├── qa/
│   │   ├── golden/                        # Parity baseline JSON snapshots
│   │   └── run-all.js                     # Unified automated QA runner (boots Django dev server)
│   ├── audit_copy.py                      # Canonical copy audit against rendered pages
│   ├── check-em-dash.py                   # Em-dash scanner
│   └── run-py.js                          # Virtualenv-aware Python launcher for npm scripts
├── docs/
│   ├── api-contract.md                    # /api/v1 JSON contract
│   ├── architecture.md                    # This document
│   ├── data-model.md                      # Database tables and field specifications
│   ├── operations.md                      # Env vars, admin setup, commands, demo-to-live checklist
│   ├── design/
│   │   └── SourceWright.fig               # Original Figma design file
│   └── qa-history/                        # Archived static closeout reports
├── package.json
└── README.md
```

---

## 2. Key Architectural Decisions (Phase A)

- **Django 5 server-rendered foundation (`server/`):** All HTML pages are rendered server-side using template inheritance (`base.html`) and reusable `partials/`. Header, utility bar, navigation, mobile drawer, footer, and mobile sticky bar are present in the initial HTTP response for SEO and zero-JS resilience, eliminating `layout.js`.
- **Single navigation source (`core/navigation.py`):** Top-level nav items, active-state mappings, mobile drawer extras, footer columns, and breadcrumbs live in Python (`core/navigation.py`) and are injected via `core.context_processors.site_context`.
- **Clean URLs and 301 preservation:** All routes use trailing slashes (`/services/`, `/stages/delivery-and-installation/`, `/insights/the-60-km-question/`). All 19 legacy `.html` URLs return HTTP 301 permanent redirects to their new URLs, including preserving `#page-9` for `sample-blueprint-delivery.html`.
- **SEO & crawlability:** `base.html` emits `canonical` URLs and Open Graph metadata from `SITE_URL`, plus `Organization` JSON-LD matching footer contact details. `sitemap.xml` uses `django.contrib.sitemaps` for public pages only; `/styleguide/`, `/booking-confirmation/`, and `404` emit `noindex`. `/styleguide/` is gated in `prod.py` to staff users or `ALLOW_STYLEGUIDE=True`.
- **Split settings & static assets:** `config/settings/{base,dev,prod}.py` isolate dev SQLite defaults from production PostgreSQL (`dj-database-url`), strict cookie/TLS flags, initial `SECURE_HSTS_SECONDS = 3600`, `SECURE_REFERRER_POLICY = "strict-origin-when-cross-origin"`, `X_FRAME_OPTIONS = "SAMEORIGIN"` (required for same-origin `?embed=1` document preview iframes), and WhiteNoise `CompressedManifestStaticFilesStorage` (content-hashed filenames replace `?v=` query strings).
- **Deferred CSP:** Content-Security-Policy headers are intentionally deferred until later inline `style=""` attributes and the `?embed=1` inline head script are replaced or nonce-protected.
- **Backend seam (`SW_CONFIG` + `api.js` + DRF `/api/v1/`):** `base.html` emits `window.SW_CONFIG` with server-resolved URLs, mode, demo toggle, privacy version, and a signed form timestamp. All form endpoints live in `leads`, `newsletter`, and `intake` with CSRF protection, rate limits, honeypot, timing trap, salted IP hashing, and SHA-256 token hashes.
- **Client document isolation:** `/sample-blueprint/document/` loads `document.css` for fixed A4 paper sheets (`794px x 1123px`), print styles, and `?embed=1&page=N` iframe previews.

---

## 3. Live Backend Endpoints

See `docs/api-contract.md` and `docs/data-model.md` for full schemas, validation rules, and persistence models:

| Page / Form | Action | Endpoint |
| :--- | :--- | :--- |
| `/contact/` | Submit scoping call request | `POST /api/v1/leads/` |
| `/booking-confirmation/` | Fetch reference confirmation | `GET /api/v1/confirmations/{reference}/?token=...` |
| `/insights/` | Subscribe to newsletter | `POST /api/v1/newsletter/` |
| `/diagnostic-intake/` | Create, save, resume, and submit 6-step draft | `POST /api/v1/intake/`, `GET`/`PUT /api/v1/intake/{draftId}/`, `POST /api/v1/intake/{draftId}/submit/` |
| `/quick-fit-check/` | Anonymous result persistence | `POST /api/v1/fit-checks/` |

---

## 4. Phase Roadmap

1. **Phase A (Completed):** Convert static prototype into Django 5 with server-rendered templates, partials, clean URLs, 301 legacy redirects, sitemap/robots SEO, split dev/prod settings, WhiteNoise hashed static files, `pytest-django` tests, and live-server QA parity.
2. **Phase B (Completed):** Implement `leads`, `newsletter`, and `intake` models, DRF API endpoints with CSRF + spam protection + throttles, transactional emails, Django admin customizations, management commands, and live JS wiring.
3. **Phase C (Security & Content Hardening):** Extract remaining inline styles into `components.css`, add nonce-based Content-Security-Policy middleware, and optionally move stage/FAQ/insight copy into structured models or CMS-managed data.
