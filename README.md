# Sourcewright Advisory

A static, deployable website prototype for **Sourcewright Advisory Pvt. Ltd.** (an independent sourcing advisory for residential furniture makers in India), structured with a clean frontend-to-backend seam, automated QA suite, and authoritative copy source.

> [!NOTE]
> **Project Status:** Prototype (frontend only). Forms and draft persistence currently run in `mock` mode via `web/assets/js/core/api.js` using browser storage; no backend server is implemented yet. Firm, partners, clients, and figures are fictional.

---

## Folder Map

| Path | Purpose |
| :--- | :--- |
| `web/` | Deployable static site root (`*.html`, `404.html`, `favicon.svg`, `robots.txt`, `sitemap.xml`) |
| `web/assets/css/` | Design tokens (`tokens.css`), base typography/reset (`base.css`), UI components (`components.css`), and A4 client document (`document.css`) |
| `web/assets/fonts/` | Self-hosted WOFF2 fonts (`Inter` and `Source Serif 4`) |
| `web/assets/js/core/` | Shared chrome (`layout.js`), UI interactions (`main.js`), runtime config (`config.js`), and API seam (`api.js`) |
| `web/assets/js/pages/` | Page-specific scripts (`contact.js`, `booking-confirmation.js`, `diagnostic-intake.js`, `insights.js`, `quick-fit-check.js`, `insight-article.js`, `blueprint-document.js`) |
| `content/` | Authoritative copy source (`copy-source.txt`) |
| `tools/` | Dev server (`serve.js`), cache-version bumper (`bump-versions.js`), copy audit (`audit_copy.py`), em-dash check (`check-em-dash.py`), sitemap generator (`gen-sitemap.js`), and QA runner (`qa/run-all.js`) |
| `server/` | Placeholder for future backend API implementation (`README.md`) |
| `docs/` | Architecture (`architecture.md`), API contract (`api-contract.md`), design file (`design/SourceWright.fig`), and archived QA history (`qa-history/`) |

---

## How to Run

1. Install QA/dev dependencies (only `puppeteer-core` and `axe-core`):
   ```bash
   npm install
   ```
2. Start the local dev server (serves `web/` on port `8000` with `Cache-Control: no-cache`, clean `/page` URLs, and `404.html`):
   ```bash
   npm run serve
   ```
   Open `http://localhost:8000/`.

---

## How to Test

Run the full automated QA suite (starts its own server, runs link/asset crawl, multi-viewport overflow at 1440/1024/768/390, 12-page document geometry, axe-core accessibility audit, canonical copy audit, and em-dash scan):
```bash
npm run qa
```

Run the canonical copy audit standalone:
```bash
npm run audit:copy
```

---

## Cache Busting & Content

- **Cache versions:** Bump the `?v=YYYYMMDD` query string on all CSS and JS includes across `web/*.html` whenever static assets change:
  ```bash
  npm run bump
  ```
- **Where content lives:** `content/copy-source.txt` is the authoritative copy source for all pages, checked by `tools/audit_copy.py`.
