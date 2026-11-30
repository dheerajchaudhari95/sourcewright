# Sourcewright Advisory - Architecture

## 1. Directory Tree

```text
d:/DPM/
├── web/                                   # Deployable static frontend root
│   ├── assets/
│   │   ├── css/
│   │   │   ├── tokens.css
│   │   │   ├── base.css
│   │   │   ├── components.css
│   │   │   └── document.css
│   │   ├── fonts/
│   │   │   ├── inter-400.woff2
│   │   │   ├── inter-500.woff2
│   │   │   ├── inter-600.woff2
│   │   │   ├── source-serif-4-600.woff2
│   │   │   └── source-serif-4-700.woff2
│   │   └── js/
│   │       ├── core/
│   │       │   ├── api.js                 # Mock / live API abstraction
│   │       │   ├── config.js              # API_BASE and MODE configuration
│   │       │   ├── layout.js              # Shared utility bar, header, footer, sticky bar
│   │       │   └── main.js                # Accordions, mobile menu, preview scaling
│   │       └── pages/
│   │           ├── blueprint-document.js
│   │           ├── booking-confirmation.js
│   │           ├── contact.js
│   │           ├── diagnostic-intake.js
│   │           ├── insight-article.js
│   │           ├── insights.js
│   │           └── quick-fit-check.js
│   ├── *.html                             # Public pages + 404.html
│   ├── favicon.svg
│   ├── robots.txt
│   └── sitemap.xml
├── content/
│   └── copy-source.txt                    # Authoritative copy source
├── tools/
│   ├── qa/
│   │   └── run-all.js                     # Unified automated QA suite
│   ├── audit_copy.py                      # Canonical copy audit
│   ├── bump-versions.js                   # ?v=YYYYMMDD cache-busting updater
│   ├── check-em-dash.py                   # Em-dash scanner
│   ├── gen-sitemap.js                     # sitemap.xml generator
│   └── serve.js                           # Zero-dependency local HTTP server
├── server/
│   └── README.md                          # Planned backend API notes
├── docs/
│   ├── api-contract.md                    # /api/v1 JSON contract
│   ├── architecture.md                    # This document
│   ├── design/
│   │   └── SourceWright.fig               # Original Figma design file (0.90 MB)
│   └── qa-history/
│       ├── CLOSEOUT_REPORT.md
│       ├── REVISION_REPORT.md
│       └── evidence-archive.zip
├── package.json
├── package-lock.json
└── README.md
```

---

## 2. Key Architectural Decisions

- **Static root at `web/`:** HTML pages remain at the root of `web/` so all existing relative URLs (`contact.html`, `sample-blueprint-document.html#page-9`) continue to resolve cleanly. `tools/serve.js` also supports extensionless `/contact` routes.
- **Zero-build vanilla frontend:** Self-hosted WOFF2 fonts, pure CSS custom properties (`tokens.css`), and modular vanilla JS keep deployment trivial (any static CDN/host) while remaining backend-ready.
- **Backend seam (`config.js` + `api.js`):** All storage and form-submission calls live in `web/assets/js/core/api.js`. Page scripts never touch `sessionStorage` or `localStorage` directly; switching `SW_CONFIG.API_BASE` from `""` to a live API URL routes all forms to `/api/v1` without changing page logic.
- **Client document isolation:** `sample-blueprint-document.html` uses a separate `document.css` stylesheet for fixed A4 paper sheets (`794px x 1123px`), print fallback, and `?embed=1&page=N` iframe previews.
- **Single QA entrypoint:** `npm run qa` (`tools/qa/run-all.js`) boots `tools/serve.js` and runs link/asset crawling, responsive overflow checks, A4 document geometry, axe-core accessibility, copy auditing, and em-dash scanning in one command.

---

## 3. Planned Backend Integration

The frontend is designed to pair with any stack-agnostic JSON API served under `/api/v1` (see `docs/api-contract.md` for full schemas and validation rules):

| Page / Form | Action | Endpoint |
| :--- | :--- | :--- |
| `contact.html` | Submit scoping call request | `POST /api/v1/leads` |
| `booking-confirmation.html` | Fetch reference confirmation | `GET /api/v1/confirmations/{reference}?token=...` |
| `insights.html` | Subscribe to newsletter | `POST /api/v1/newsletter` |
| `diagnostic-intake.html` | Save multi-step draft | `PUT /api/v1/intake/{draftId}` |
| `diagnostic-intake.html` | Submit completed intake | `POST /api/v1/intake/{draftId}/submit` |
| `quick-fit-check.html` | Client-side rule evaluation | Local only (`QUICK_FIT_RULES`, no network) |

---

## 4. Phase 2 Roadmap

1. **Build-time partials:** Replace runtime JS injection in `layout.js` with build-time templates (e.g., Eleventy or Astro) for shared header, utility bar, and footer partials.
2. **Structured content data:** Move stage data, FAQs, and article metadata from HTML into JSON/YAML data files consumed by templates.
3. **Inline style reduction:** Extract remaining utility/layout inline `style=""` attributes into dedicated CSS classes.
4. **Security headers & CSP:** Add `Content-Security-Policy`, `X-Frame-Options: SAMEORIGIN` (allowing local `?embed=1` preview iframes), `X-Content-Type-Options: nosniff`, and `Referrer-Policy` at the CDN/reverse-proxy layer.
5. **Hashed asset filenames:** Replace manual `?v=YYYYMMDD` query strings with content-hashed filenames generated during the Phase 2 build step.
