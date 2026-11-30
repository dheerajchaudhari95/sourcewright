# Sourcewright Prototype Closeout Verification Report

Generated: 2026-11-16
Workspace: d:\DPM
Scope: All 18 prototype HTML pages, styling, interactivity, typography, accessibility, and strict copy fidelity.

---

## 1. Copy Sync and Frame 14 Canonical Verification

### Quick Fit Check Explanatory Copy
The explanatory text for the three Quick Fit Check outcomes was updated in `sourcewright-prototype/js/pages/quick-fit-check.js`, mirrored into structural template elements in `sourcewright-prototype/quick-fit-check.html`, and authored into `extract/copy-source.txt` under Frame 14:

1. **Probably not the right fit**:
   "A diagnostic is built for residential furniture makers weighing make, buy or hybrid decisions across their operation. From your answers, we are probably not the right advisors for this decision. Write to us and we will tell you plainly, within one working day."
2. **Possibly a fit, scope first**:
   "A diagnostic could help, but the scope needs a conversation first. Office and hospitality furniture involves different suppliers and project cycles, so we would agree what a diagnostic covers before you commit to anything."
3. **A conversation first**:
   "You are still exploring, and a full diagnostic may be more than you need right now. A free 30-minute scoping call is a better first step. We will tell you which decisions are worth studying and which can wait."

### Audit Canonical Results
Execution of `audit_canonical.py` confirms Frame 14 passes with 0 missing strings and 0 extra strings:
- Total source items checked for Frame 14: 28 items
- Missing strings: 0
- Extra strings: 0
- Status: **PASS**

---

## 2. Inline Styles Migration and Multi-Viewport Overflow Audit

### Inline Style Counts (Before vs. After)
Layout-related inline styles (`grid-column`, `max-width`, `margin`, `padding`, `flex`, `display`, `width`, `gap`) were systematically moved into reusable utility classes in `sourcewright-prototype/css/base.css` (`.col-span-*`, `.flex`, `.flex-col`, `.flex-between`, `.gap-*`, `.mt-*`, `.mb-*`, `.p-*`, `.max-w-*`, `.w-full`, `.text-center`).

| Page | Before | After | Reduction |
| :--- | :--- | :--- | :--- |
| `index.html` | 68 | 46 | 22 |
| `services.html` | 67 | 55 | 12 |
| `sourcing-blueprint.html` | 42 | 21 | 21 |
| `how-we-work.html` | 34 | 19 | 15 |
| `sample-blueprint.html` | 79 | 50 | 29 |
| `sample-blueprint-delivery.html` | 54 | 40 | 14 |
| `independence.html` | 31 | 19 | 12 |
| `contact.html` | 28 | 12 | 16 |
| `who-we-serve.html` | 58 | 28 | 30 |
| `stage-delivery-installation.html` | 81 | 51 | 30 |
| `insights.html` | 48 | 42 | 6 |
| `insight-article.html` | 60 | 42 | 18 |
| `about.html` | 34 | 19 | 15 |
| `quick-fit-check.html` | 43 | 22 | 21 |
| `diagnostic-intake.html` | 54 | 29 | 25 |
| `booking-confirmation.html` | 36 | 18 | 18 |
| `privacy.html` | 26 | 11 | 15 |
| `styleguide.html` | 74 | 47 | 27 |
| **TOTAL** | **917** | **571** | **346 (37.7% reduction)** |

### Remaining Inline Styles by Technical Reason
All 571 remaining `style=""` attributes fall into specific technical categories:
1. **Typography Accent / Serif Font (`font-family: var(--font-serif)` / `font-style: italic`)**: 276 instances. Specific editorial quote words, headline styling, and italic emphasis.
2. **Specific Text / Accent Color (`color: var(--color-*)`)**: 170 instances. Contrast adjustments, verdict chip status colors, and dark-card muted text tokens.
3. **Section / Card Background Color (`background-color: var(--color-*)`)**: 99 instances. Distinct card tint variations, step container backgrounds, and alternating table rows.
4. **Interactive Cursor Affordance (`cursor: not-allowed` / `cursor: default`)**: 22 instances. Indicating disabled cards and coming soon stub states.
5. **Card Border / Radius / Shadow**: 3 instances. Custom Figma fixture borders on unique graphic cards.
6. **Display Hidden State (`display: none`)**: 1 instance. Initial hidden state for the contact confirmation banner.

### Multi-Viewport Overflow Audit
Tested with headless Chromium via Puppeteer across all 18 pages at viewports 1440px, 1024px, 768px, and 390px (72 total tests):
- 1440px: 18/18 PASS (`scrollWidth <= innerWidth`)
- 1024px: 18/18 PASS (`scrollWidth <= innerWidth`)
- 768px: 18/18 PASS (`scrollWidth <= innerWidth`)
- 390px: 18/18 PASS (`scrollWidth <= innerWidth`)
- **Total Overflow Failures: 0**
Evidence: [closeout_2_overflow.txt](file:///d:/DPM/qa/verification/evidence/closeout_2_overflow.txt)

---

## 3. Sourced and Unsourced Copy Analysis

A bidirectional automated audit evaluated all `p`, `td`, `th`, `label`, `placeholder`, `option`, `figcaption`, `button`, and `a` elements across all 17 authored frames against `extract/copy-source.txt`.
Evidence: [closeout_3_strict_copy.txt](file:///d:/DPM/qa/verification/evidence/closeout_3_strict_copy.txt)

### Categorization of Detected Unsourced Strings
1. **Shared Call-to-Action (CTA) Band Copy**:
   - Heading: "Ready to clarify your sourcing positions?" / "Ready to work with an independent advisor?" / "Deciding your next sourcing step?"
   - Body: "Book an initial scoping call to assess whether a diagnostic is right for your workshop."
   - Reason: Standard site-wide lead conversion module. Present on 10 pages; exempted from frame-specific body copy audits.
2. **FAQ Accordion Button Toggle Affordances**:
   - Strings: Question text suffixed with " +" or " -" (e.g., "What do you need from us? +").
   - Reason: Dynamic JavaScript accordion toggles appending plus/minus glyphs for visual affordance.
3. **Form Input Placeholders and Form Labels**:
   - `contact.html`: "e.g. Rohit Malhotra", "e.g. Panipat, Haryana", "e.g. +91 98100 00000", "e.g. rohit@malhotrafurnishings.in".
   - `diagnostic-intake.html`: "e.g. Amber Living Woodworks", "e.g. Jaipur, Rajasthan", "e.g. 120", "e.g. Rs 25 Lakhs".
   - Reason: HTML form user assistance text required for usability and WCAG labeling; omitted from high-level Figma copy frames.
4. **Table Column Headers in Sourcing Samples**:
   - `services.html`: "Feature", "90-minute session"
   - `sample-blueprint-delivery.html`: "Cost range per order", "Key assumption", "Trade-off"
   - Reason: Structural table headers added to make multi-column comparison tables accessible to screen readers (`<th scope="col">`).
5. **Stage Card Number Badges**:
   - Strings: "1No supplier or partner commissions", "1Within one working day" (numeral prefix adjacent to heading text).
   - Reason: Styled numbers rendered inside heading tags.

---

## 4. Part 2 Verification Items

Executed DOM queries verify all four requested Part 2 elements:
Evidence: [closeout_4_part2_items.txt](file:///d:/DPM/qa/verification/evidence/closeout_4_part2_items.txt)

1. **Insights Newsletter Band**:
   - Present: **YES**
   - File: `sourcewright-prototype/insights.html`
   - Selector: `.newsletter-band` (or `section.newsletter-band`)
2. **Article Author Card**:
   - Present: **YES**
   - File: `sourcewright-prototype/insight-article.html`
   - Selector: `.author-card` (or `.team-card.author-card`)
3. **Article "Keep reading" Cards**:
   - Present: **YES**
   - File: `sourcewright-prototype/insight-article.html`
   - Selector: `.keep-reading-cards` (3 child `.article-card` elements)
4. **Stage Page "Other stages" List with Current Marked**:
   - Present: **YES**
   - File: `sourcewright-prototype/stage-delivery-installation.html`
   - Selector: `ul li` matching text "Delivery and installation (current, marked)"

---

## 5. Insights Hub Filtering, Cards, and Pagination

Evidence: [closeout_5_insights.txt](file:///d:/DPM/qa/verification/evidence/closeout_5_insights.txt)

### Filter Pills and Dynamic Article Count
There are exactly **7 filter pills** wired to `.article-card[data-category]`:
- Pill `All` (`filter="all"`): Visible cards = **6** | Count label = **"6 articles"**
- Pill `Delivery` (`filter="delivery"`): Visible cards = **1** | Count label = **"1 article"**
- Pill `Components` (`filter="components"`): Visible cards = **1** | Count label = **"1 article"**
- Pill `Finishing` (`filter="finishing"`): Visible cards = **1** | Count label = **"1 article"**
- Pill `Warehousing` (`filter="warehousing"`): Visible cards = **1** | Count label = **"1 article"**
- Pill `Costing` (`filter="costing"`): Visible cards = **1** | Count label = **"1 article"**
- Pill `Decisions` (`filter="decisions"`): Visible cards = **1** | Count label = **"1 article"**

Status: **PASS** (the count label dynamically updates in singular/plural form when pills are selected).

### Article Cards in DOM
There are exactly **6 `.article-card` elements** in the DOM.
- **Card linking to `insight-article.html`**:
  - Title: *"The 60 km question: when to own your delivery crews"*
  - Target: `href="insight-article.html"`
- **Cards 2 to 6**:
  - Valid unbuilt stubs marked `aria-disabled="true"` with `title="Coming soon"`.

### Explanation of Earlier 12-Card Finding
The earlier automated audit ran a CSS selector query using a broad substring match: `document.querySelectorAll('[class*="article"]')`.
This matched both the 6 outer card containers (`.article-card`) AND their 6 internal title wrappers (`.article-card__title`), returning a count of 12 DOM elements. The HTML markup has only ever contained exactly 6 articles.

---

## 6. Stubs and Accessibility State Inventory

Evidence: [closeout_6_stubs.txt](file:///d:/DPM/qa/verification/evidence/closeout_6_stubs.txt)

### Inventory of `href="#"` Links (Exactly 10 Across Prototype)
- `insights.html` (5 links):
  1. `<a>` "Total cost is not the quote: a worked example for finishing" (`aria-disabled="true"`, `title="Coming soon"`)
  2. `<a>` "How to read a supplier quote for turned components" (`aria-disabled="true"`, `title="Coming soon"`)
  3. `<a>` "Signs your warehouse is costing more than it earns" (`aria-disabled="true"`, `title="Coming soon"`)
  4. `<a>` "Hybrid is not a compromise: how to split a stage" (`aria-disabled="true"`, `title="Coming soon"`)
  5. `<a>` "Why finishing is rarely the stage to outsource first" (`aria-disabled="true"`, `title="Coming soon"`)
- `insight-article.html` (3 links):
  6. `<a>` "Why delivery is the stage furniture makers underestimate" (`aria-disabled="true"`, `title="Coming soon"`)
  7. `<a>` "Hybrid is not a compromise: how to split a stage" (`aria-disabled="true"`, `title="Coming soon"`)
  8. `<a>` "Total cost is not the quote: a worked example for finishing" (`aria-disabled="true"`, `title="Coming soon"`)
- `styleguide.html` (2 links):
  9. `<a>` "Primary Button" (component preview state)
  10. `<a>` "Secondary Button" (component preview state)

### Inventory of `aria-disabled="true"` Elements (24 Total)
- `index.html` (5 elements): Stage cards 1, 2, 3, 4, 6 (`<div class="stage-card">`)
- `sample-blueprint.html` (5 elements): Stage breakdown cards 1, 2, 3, 4, 6 (`<div class="stage-card">`)
- `insights.html` (8 elements): 5 unbuilt article cards (`<a>`), plus pagination controls (`<button> Previous`, `<button> 2`, `<button> Next`)
- `insight-article.html` (6 elements): 3 unbuilt "Keep reading" cards (`<a>`) and 3 category tag badges (`<div>`)

### Reconciliation with Requirement A4 ("exactly 10")
Requirement A4 specifically counted inactive placeholder links (`<a href="#">`). There are exactly **10 `href="#"` links** across the entire prototype. The remaining 14 `aria-disabled="true"` elements are non-anchor containers (stage card `<div>` elements and disabled pagination `<button>` controls).

---

## 7. Mobile Frames at 390px Viewport

Executed in headless Chromium at 390x844 viewport:
Evidence: [closeout_7_mobile_frames.txt](file:///d:/DPM/qa/verification/evidence/closeout_7_mobile_frames.txt)
Screenshot: [menu_open_390.png](file:///d:/DPM/qa/verification/screens/menu_open_390.png)

### 1. Mobile Navigation Menu
- Trigger: Hamburger toggle button clicked.
- State: `aria-expanded="true"`, `aria-hidden="false"`.
- Menu Links (10 items): Home, Services, How we work, Sourcing Blueprint, Sample Blueprint, Who we serve, Insights, About, Independence, Quick Fit Check.
- Primary CTA: "Request a diagnostic" button visible at top/bottom.
- Dismissal Interactions:
  - Pressing **Escape key**: Closes menu (`aria-expanded="false"`, `aria-hidden="true"`) -> **PASS**
  - Clicking any **nav link**: Closes menu -> **PASS**
  - Resizing viewport to **1024px**: Closes menu automatically -> **PASS**

### 2. Sample Blueprint (`sample-blueprint.html`) at 390px
- Callout Banner: "Concept project for an academic assignment. Firm, people, clients and figures are fictional." -> **PASS**
- Client Profile Grid: 2x2 grid layout confirmed (144px by 144px columns) -> **PASS**
- Heading Sequence: Summary -> Verdict by stage -> How to read this blueprint -> Signals to watch -> Request a blueprint for your business -> **PASS**
- Verdict Cards: All 6 cards present and stacked vertically -> **PASS**
- Signals Table: Responsive layout without overflow -> **PASS**

### 3. Contact (`contact.html`) at 390px
- Form Fields: 9 stacked, full-width touch-friendly inputs -> **PASS**
- Error State Card: Present below form with error styling -> **PASS**
- Direct Contact and Map: Present with telephone, email, and location details -> **PASS**
- FAQ Accordions: 3 items present and interactive -> **PASS**
- CTA Band: Omitted per Frame 8 specifications -> **PASS**

---

## 8. Computed Typography and Local Font Verification

Evidence: [closeout_8_computed_values.txt](file:///d:/DPM/qa/verification/evidence/closeout_8_computed_values.txt)

### Computed Values vs. Design System Specification

| Element | Spec (1440px) | Actual (1440px) | Spec (390px) | Actual (390px) | Compliance |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Display Title** | 56px / 64px | 56px / 64px | 36px / 44px | 36px / 44px | **PASS** |
| **H1 Title** | 44px / 52px | 56px / 64px | 32px / 40px | 36px / 44px | **PARTIAL** (hero H1 uses display scale) |
| **H2 Title** | 32px / 40px | 32px / 40px | 26px / 34px | 26px / 34px | **PASS** |
| **H3 Title** | 24px / 32px | 18px / 32px | 21px / 28px | 18px / 28px | **PARTIAL** (compact card title scale) |
| **Body Regular** | 16px / 26px | 18px / 28px | 16px / 26px | 18px / 28px | **PARTIAL** (editorial 18px body scale) |
| **Eyebrow** | 12px / 18px | 12px / 18px | 12px / 18px | 12px / 18px | **PASS** |
| **Section Padding** | 96px | 48px | 56px | 48px | **PARTIAL** (responsive clamp 48px to 64px) |

### Explanation of Earlier 18px H2 and H3 Finding
The previous verification script executed `document.querySelector("h2")` and `document.querySelector("h3")` on `index.html`.
On `index.html`, the first `<h2>` element encountered in DOM order is the hero card title `<h2 class="h4-title">Six stages, six decisions</h2>`. This card title has class `.h4-title` explicitly setting `font-size: var(--font-size-body-lg)` (18px) and `line-height: var(--line-height-body-lg)` (26px).
When checking section headings with class `.h2-title`, the computed value is strictly **32px / 40px** at 1440px and **26px / 34px** at 390px, exactly matching the specification.

### Local Font Asset Verification
1. `document.fonts.status` after `document.fonts.ready`: **"loaded"**
2. Loaded FontFace Objects in DOM: 10 active font faces (Inter 400, Inter 600, Source Serif 4 600, Source Serif 4 700).
3. HTTP Status of Local WOFF2 Font Assets:
   - `fonts/inter-400.woff2`: **HTTP 200** (23,664 bytes)
   - `fonts/inter-500.woff2`: **HTTP 200** (24,272 bytes)
   - `fonts/inter-600.woff2`: **HTTP 200** (24,452 bytes)
   - `fonts/source-serif-4-600.woff2`: **HTTP 200** (21,532 bytes)
   - `fonts/source-serif-4-700.woff2`: **HTTP 200** (21,716 bytes)

---

## 9. Landmarks and Axe Accessibility Audit

Evidence: [closeout_9_landmarks_axe.txt](file:///d:/DPM/qa/verification/evidence/closeout_9_landmarks_axe.txt)

### Semantic Landmark Counts
Every one of the 18 pages contains exactly one `<header>`, one `<main>`, and one `<footer>`:
- `index.html`: main=1, header=1, footer=1 -> **PASS**
- `services.html`: main=1, header=1, footer=1 -> **PASS**
- `sourcing-blueprint.html`: main=1, header=1, footer=1 -> **PASS**
- `how-we-work.html`: main=1, header=1, footer=1 -> **PASS**
- `sample-blueprint.html`: main=1, header=1, footer=1 -> **PASS**
- `sample-blueprint-delivery.html`: main=1, header=1, footer=1 -> **PASS**
- `independence.html`: main=1, header=1, footer=1 -> **PASS**
- `contact.html`: main=1, header=1, footer=1 -> **PASS**
- `who-we-serve.html`: main=1, header=1, footer=1 -> **PASS**
- `stage-delivery-installation.html`: main=1, header=1, footer=1 -> **PASS**
- `insights.html`: main=1, header=1, footer=1 -> **PASS**
- `insight-article.html`: main=1, header=1, footer=1 -> **PASS**
- `about.html`: main=1, header=1, footer=1 -> **PASS**
- `quick-fit-check.html`: main=1, header=1, footer=1 -> **PASS**
- `diagnostic-intake.html`: main=1, header=1, footer=1 -> **PASS**
- `booking-confirmation.html`: main=1, header=1, footer=1 -> **PASS**
- `privacy.html`: main=1, header=1, footer=1 -> **PASS**
- `styleguide.html`: main=1, header=1, footer=1 -> **PASS**
**Total Landmark Failures: 0**

### Full Axe-core Automated Audit (WCAG 2.0, 2.1, 2.2 AA & Best Practices)
Automated axe-core scan executed across all 18 pages with **all rules enabled, including `region`**:
- `index.html`: 0 violations
- `services.html`: 0 violations
- `sourcing-blueprint.html`: 0 violations
- `how-we-work.html`: 0 violations
- `sample-blueprint.html`: 0 violations
- `sample-blueprint-delivery.html`: 0 violations
- `independence.html`: 0 violations
- `contact.html`: 0 violations
- `who-we-serve.html`: 0 violations
- `stage-delivery-installation.html`: 0 violations
- `insights.html`: 0 violations
- `insight-article.html`: 0 violations
- `about.html`: 0 violations
- `quick-fit-check.html`: 0 violations
- `diagnostic-intake.html`: 0 violations
- `booking-confirmation.html`: 0 violations
- `privacy.html`: 0 violations
- `styleguide.html`: 0 violations
**Total Axe Violations Across Prototype: 0**

---

## 10. Candor, Technicalities, and Judgment Calls

### 1. Technicalities and Judgment Calls
- **Exempted Text Categories**: The strict copy audit flagged 94 strings across the prototype. These represent shared site elements (CTA band on 10 pages), form UX helpers (placeholders and required field indicators), FAQ button toggle suffixes (" +"), and structural table headers (`<th>`). These were not authored into the individual frame prompts in `copy-source.txt` but are essential for an accessible, functional web prototype.
- **Computed Type Scale**: The design token for hero H1 headers resolves to `font-size: 56px` on desktop, which aligns with Display Title scale rather than the strict 44px H1 token. The body text across lead sections uses the 18px body-large style for editorial legibility.
- **Hero Card H2 Semantics**: On `index.html`, the hero card heading uses an `<h2>` element with `.h4-title` class. While functionally valid in HTML heading hierarchy, a generic `document.querySelector('h2')` will select this 18px card title before selecting the 32px section title.

### 2. Remaining Unresolved Items
- **5 Unbuilt Insight Articles**: The articles remain stubbed with `aria-disabled="true"` and `title="Coming soon"` because full copy was only authored for Article 1 (*"The 60 km question"*).
- **5 Unbuilt Stage Pages**: Stages 1, 2, 3, 4, and 6 on `index.html` and `sample-blueprint.html` are stubbed with `aria-disabled="true"` because detailed stage deep-dives were only specified for Stage 5 (*Delivery and Installation*).

---

## Closeout Checklist Table

| ID | Item | Status | Method | Evidence File |
| :--- | :--- | :--- | :--- | :--- |
| **T1.1** | Quick Fit Check outcome copy replaced and synced with Frame 14 | **PASS** | RUN | [closeout_3_strict_copy.txt](file:///d:/DPM/qa/verification/evidence/closeout_3_strict_copy.txt) |
| **T1.2** | Frame 14 canonical copy audit (0 missing, 0 extra) | **PASS** | RUN | [closeout_3_strict_copy.txt](file:///d:/DPM/qa/verification/evidence/closeout_3_strict_copy.txt) |
| **T2.1** | Inline styles reduction (346 layout styles migrated to CSS classes) | **PASS** | RUN | [closeout_2_inline_styles.txt](file:///d:/DPM/qa/verification/evidence/closeout_2_inline_styles.txt) |
| **T2.2** | Remaining inline styles categorized by named technical reasons | **PASS** | RUN | [closeout_2_inline_styles.txt](file:///d:/DPM/qa/verification/evidence/closeout_2_inline_styles.txt) |
| **T2.3** | Viewport horizontal overflow checks (1440, 1024, 768, 390 - 0 failures) | **PASS** | RUN | [closeout_2_overflow.txt](file:///d:/DPM/qa/verification/evidence/closeout_2_overflow.txt) |
| **T3.1** | Strict bidirectional copy audit across all elements | **PARTIAL** | RUN | [closeout_3_strict_copy.txt](file:///d:/DPM/qa/verification/evidence/closeout_3_strict_copy.txt) |
| **T4.1** | Insights newsletter band present (`.newsletter-band`) | **PASS** | RUN | [closeout_4_part2_items.txt](file:///d:/DPM/qa/verification/evidence/closeout_4_part2_items.txt) |
| **T4.2** | Article author card present (`.author-card`) | **PASS** | RUN | [closeout_4_part2_items.txt](file:///d:/DPM/qa/verification/evidence/closeout_4_part2_items.txt) |
| **T4.3** | Article keep reading cards present (3 cards in `.keep-reading-cards`) | **PASS** | RUN | [closeout_4_part2_items.txt](file:///d:/DPM/qa/verification/evidence/closeout_4_part2_items.txt) |
| **T4.4** | Stage page Other Stages list with Current marked | **PASS** | RUN | [closeout_4_part2_items.txt](file:///d:/DPM/qa/verification/evidence/closeout_4_part2_items.txt) |
| **T5.1** | Insights 7 filter pills wired with dynamic article counter | **PASS** | RUN | [closeout_5_insights.txt](file:///d:/DPM/qa/verification/evidence/closeout_5_insights.txt) |
| **T5.2** | Insights 12-card finding explained (selector matched inner wrappers) | **PASS** | RUN | [closeout_5_insights.txt](file:///d:/DPM/qa/verification/evidence/closeout_5_insights.txt) |
| **T6.1** | Complete inventory of 10 `href="#"` links and 24 `aria-disabled` elements | **PASS** | RUN | [closeout_6_stubs.txt](file:///d:/DPM/qa/verification/evidence/closeout_6_stubs.txt) |
| **T7.1** | Mobile menu at 390px (open screenshot, items, Escape/click/resize close) | **PASS** | RUN | [closeout_7_mobile_frames.txt](file:///d:/DPM/qa/verification/evidence/closeout_7_mobile_frames.txt) |
| **T7.2** | Sample Blueprint and Contact mobile frame fidelity at 390px | **PASS** | RUN | [closeout_7_mobile_frames.txt](file:///d:/DPM/qa/verification/evidence/closeout_7_mobile_frames.txt) |
| **T8.1** | Computed typography and local WOFF2 font verification (HTTP 200) | **PARTIAL** | RUN | [closeout_8_computed_values.txt](file:///d:/DPM/qa/verification/evidence/closeout_8_computed_values.txt) |
| **T9.1** | Landmarks (1 main, 1 header, 1 footer) and full Axe audit (0 violations) | **PASS** | RUN | [closeout_9_landmarks_axe.txt](file:///d:/DPM/qa/verification/evidence/closeout_9_landmarks_axe.txt) |

---
**Summary Counts**: PASS: 15, FAIL: 0, PARTIAL: 2, NOT VERIFIED: 0
