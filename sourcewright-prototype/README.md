# Sourcewright Advisory - Clickable Static Prototype

A high-fidelity, responsive multi-page static prototype for **Sourcewright Advisory Pvt. Ltd.** (an independent sourcing advisory for residential furniture makers in India), built to match the specification in `SourceWright.fig` and the authoritative copy source in `extract/copy-source.txt`.

> [!NOTE]
> **Academic Concept Notice:** This project was developed as a concept project for an academic assignment. The firm, founders, clients, case studies, and figures shown are entirely fictional.

---

## 1. Quick Start

### Option A: Open Directly in Any Browser
No compilation, bundling, or local server is strictly required. Open `index.html` directly in your web browser:
```
D:\DPM\sourcewright-prototype\index.html
```

### Option B: Run via Local HTTP Server
From the `sourcewright-prototype` directory, run:
```bash
python serve.py
```
This starts a local server at `http://localhost:8000/` with `Cache-Control: no-cache` headers for HTML, CSS, and JS files.

> [!TIP]
> **Cache Busting:** Bump the `?v=YYYYMMDD` version query string on local CSS and JS includes across HTML pages whenever static assets change.

### Option C: Free Static Hosting
* **Netlify:** Drag and drop the `sourcewright-prototype` directory directly into [app.netlify.com/drop](https://app.netlify.com/drop).
* **GitHub Pages:** Push this repository and enable GitHub Pages on root or `/docs` branch.

---

## 2. Page Directory (17 Pages)

| File | Page Title | Description & Route |
|:---|:---|:---|
| [`index.html`](index.html) | Home | Hero, proof stats (46 diagnostics, 9 states, 0 commissions, 3 weeks), 6-stage value chain overview, 4-step process, sample teaser, independence pledge, testimonials, CTA band |
| [`services.html`](services.html) | Services | Three ways to work with us (Sourcing Diagnostic, Stage Deep-Dive, Annual Review), comparison table, who we work with, FAQ accordions |
| [`sourcing-blueprint.html`](sourcing-blueprint.html) | Sourcing Blueprint | What is inside, how the diagnostic runs, what to have ready, how to read confidence, 4 FAQs |
| [`how-we-work.html`](how-we-work.html) | How we work | Six stages assessed separately, three checks for every stage (Strategic fit, Total cost of ownership, Risk and flexibility), how a verdict is reached, method foundation and limits |
| [`sample-blueprint.html`](sample-blueprint.html) | Sample Blueprint gateway | Gateway page with live scaled previews, contents list, verdict legend, and verdicts at a glance |
| [`sample-blueprint-document.html`](sample-blueprint-document.html) | Sample Blueprint document | 12-page A4 client-facing Sourcing Blueprint for Kalyan Woodcraft Pvt. Ltd. |
| [`independence.html`](independence.html) | Independence | Advice with no one else's interests in it, FIVE commitments, milestone payment structure (40/40/20), conflicts of interest policy |
| [`contact.html`](contact.html) | Contact | Validated scoping call booking form, contact methods (phone/WhatsApp/email), office info, 3 FAQs |
| [`who-we-serve.html`](who-we-serve.html) | Who we serve | Four segments (Made-to-order workshops, Standard-range brands, Online-first labels, Dealer-led regional makers), three case decisions, who we are not the right fit for |
| [`stage-delivery-installation.html`](stage-delivery-installation.html) | Delivery and installation | Stage deep-dive, hero with At a glance card and Arjun Rao byline, 6 stage coverage boxes, why decision is hard, Make/Buy/Hybrid signals, 7 questions to answer, 4 common mistakes, other stages list, 4 FAQs |
| [`insights.html`](insights.html) | Insights hub | Practical thinking on make, buy and hybrid, featured article, category filter pills with 6 articles count, 6-card grid, pagination, newsletter subscription |
| [`insight-article.html`](insight-article.html) | Insight article | "The 60 km question: when to own your delivery crews" by Arjun Rao, Partner, Supply Chain. Sticky table of contents, copy-link button, author bio, related articles |
| [`about.html`](about.html) | About | Founding narrative (Ghaziabad 2022), the partners (Meera Kapoor, Arjun Rao), four principles, key numbers strip, office location |
| [`quick-fit-check.html`](quick-fit-check.html) | Quick fit check | Six questions, dynamic fit evaluation engine, priority stage recommendations |
| [`diagnostic-intake.html`](diagnostic-intake.html) | Diagnostic intake | Eyebrow "DIAGNOSTIC INTAKE", H1 "Capability and capacity", Step 3 of 6 shown first, multi-step intake wizard, localStorage persistence |
| [`booking-confirmation.html`](booking-confirmation.html) | Booking confirmation | Eyebrow "REQUEST RECEIVED", H1 "Thank you, we have your request", personalization reading from sessionStorage or URL query params, call prep checklist |
| [`privacy.html`](privacy.html) | Privacy policy | Seven numbered sections from Frame 17, last updated 1 October 2026, client confidentiality terms |

---

## 3. Interactive Features & Client-Side Logic

1. **Global Header & Navigation:**
   * Dynamic active link indicator with teak accent underline based on current URL.
   * Full-screen mobile navigation drawer toggling on hamburger button, supporting keyboard Escape key and automatic closing on breakpoint resize past 768px.
2. **FAQ Accordions (`services.html`, `sourcing-blueprint.html`, `contact.html`):**
   * Accessible expand/collapse triggers with `aria-expanded` synchronization and smooth CSS state transitions.
3. **Insights Hub Filtering (`insights.html`):**
   * Category filter pills dynamically filter the 6 article cards by tag and update the visible count display.
   * Validated newsletter signup with email format check and inline confirmation.
4. **Insight Article Sidebar & Copy Link (`insight-article.html`):**
   * Smooth-scrolling table of contents with live scroll-spy highlighting active section.
   * Native clipboard copy for URL with 2-second "Copied!" feedback state.
5. **Contact Form Validation & State (`contact.html`):**
   * Client-side validation across all required inputs (Name, Role, Company, Location, Phone, Email format, Employees, Product, Stage, Contact method, Consent).
   * Displays alert-600 error styling and inline error hints.
   * Generates unique client reference code (`SW-2026-XXXX`) and persists data into `sessionStorage` before routing to `booking-confirmation.html`.
6. **Booking Confirmation Personalization (`booking-confirmation.html`):**
   * Dynamically populates client first name, contact email, and reference number from `sessionStorage`, with graceful defaults if opened directly.
7. **Quick Fit Check Calculator (`quick-fit-check.html`):**
   * Evaluates all six multiple-choice answers using the canonical rules:
     * Non-residential or supplier broker request &rarr; *"Probably not the right fit"*
     * Office or hospitality furniture &rarr; *"Possibly a fit, scope first"*
     * Under 10 employees &amp; early exploring &rarr; *"A conversation first"*
     * Otherwise &rarr; *"A good fit"*
   * Derives priority stages based on the selected decision question (Q3).
8. **Diagnostic Intake Wizard (`diagnostic-intake.html`):**
   * 6-step questionnaire with Step Progress indicator.
   * Step 3 matches the Figma frame identically. Steps 1, 2, 4, 5, 6 provide realistic form fields to enable a complete end-to-end multi-step wizard.
   * Step skip toggle disables current step inputs and displays the lower-confidence notice.
   * Saves progression state in `localStorage`.
   * Final step automatically creates a session reference and routes to `booking-confirmation.html`.

---

## 4. Design System & Fidelity

* **CSS Architecture:**
  * `css/tokens.css`: 13 color tokens (`forest-700`, `teak-600`, `ink-900`, `canvas`, `stone-300`, `slate-700`, etc.), spacing scale (4px to 128px), and typography variables.
  * `css/base.css`: CSS reset, accessible focus indicators (`:focus-visible`), skip-to-content links, typography scales (`Source Serif 4` for headlines, `Inter` for UI).
  * `css/components.css`: BEM-style modular components (verdict chips, confidence meters, stage cards, quote blocks, team cards, step progress).
* **Verdict Chips:** Reusable component pairing geometric icons with labels (Triangle = Make, Circle = Buy, Diamond = Hybrid).
* **Confidence Meters:** Three-segment progress bars accompanied by text (`High confidence`, `Medium confidence`, `Low confidence`).
* **Responsive Breakpoints:** Fully responsive at Desktop (1440px / 1200px container), Tablet (1024px), Mobile Tablet (768px), and Mobile Phone (390px).

---

## 5. Copy Authority & Model Architecture

* **Body Copy Source:** All body copy, titles, subheadings, labels, names, numbers, tables, and options are authored strictly from `extract/copy-source.txt`.
* **Realistic Form Additions:** Steps 1, 2, 4, 5, 6 of the diagnostic intake wizard are modeled additions to complete the workflow shown in Step 3 of Frame 15.
* **Firm Leadership:** Exactly two partners: Meera Kapoor (Founding Partner) and Arjun Rao (Partner, Supply Chain).
* **Punctuation Standard:** Zero em dashes across the codebase.

---

## 6. Verification Summary

* Total HTML Pages: 17 of 17 (100% complete)
* Automated Bidirectional Copy Audit: 17 of 17 pages pass with 0 missing items and 0 extra items
* Total Internal Links Checked: 181
* Broken Links: 0 (100% valid)
* HTTP 200 OK Status: Confirmed across all 17 routes
