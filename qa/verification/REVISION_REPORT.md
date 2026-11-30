# Sourcewright Advisory - Customer Experience Revision Report

## H1. Before-and-after comparison of the inventory in STEP 0

| Item | Before (Step 0) | After (Revision) |
| :--- | :--- | :--- |
| **Utility bar text** | `Independent sourcing advisory for residential furniture makers +91 98100 00000 WhatsApp hello@sourcewright.in` | `Free 30-minute first call. Independent sourcing advisory for residential furniture makers +91 98100 00000 WhatsApp hello@sourcewright.in` |
| **Home hero buttons** | 1. Primary: "Request a diagnostic" (`contact.html`)<br>2. Secondary: "See a sample blueprint" (`sample-blueprint.html`) | 1. Primary: "Book a free 30-minute call" (`contact.html`)<br>2. Secondary: "Take the 6-question fit check" (`quick-fit-check.html`)<br>3. Tertiary: "See a sample blueprint" (`sample-blueprint.html`) |
| **Home section order (H2s)** | 1. Six stages, six decisions<br>2. The question is rarely 'should we outsource?'<br>3. Six stages. One clear position for each.<br>4. From first call to a decision you can act on<br>5. A blueprint you can read, challenge and act on<br>6. Advice with no one else's interests in it<br>7. Ready to clarify your sourcing positions? | 1. Six stages, six decisions<br>2. Is this for you?<br>3. The question is rarely 'should we outsource?'<br>4. Six stages. One clear position for each.<br>5. A blueprint you can read, challenge and act on<br>6. From first call to a decision you can act on<br>7. Advice with no one else's interests in it<br>8. Questions we hear often<br>9. Ready to clarify your sourcing positions? |
| **Desktop nav items** | Services, How we work, Sourcing Blueprint, Sample Blueprint, Who we serve, Insights, About, Independence | Who we serve, Services, Sourcing Blueprint, Sample Blueprint, How we work, Insights, About |
| **Mobile menu items** | Home, Services, How we work, Sourcing Blueprint, Sample Blueprint, Who we serve, Insights, About, Independence, Quick Fit Check | Who we serve, Services, Sourcing Blueprint, Sample Blueprint, How we work, Insights, About, Contact, Quick Fit Check, Independence (with divider and "Book a free call" button) |
| **Footer links** | 13 links (including `styleguide.html` and 3 subheadings) | 13 links (`styleguide.html` removed; `contact.html` added directly under Resources; Privacy policy retained) |
| **"Request a diagnostic" count** | 40 occurrences across prototype | 0 button labels; 0 active CTA occurrences |

---

## H2. "Request a diagnostic" button count & Primary CTA counts per page

- **Total "Request a diagnostic" as button label:** `0`
- **Total "Request a diagnostic" occurrences in `js/layout.js`:** `0`

### Primary CTA breakdown per page:
| Page | "Request a diagnostic" | "Book a free 30-minute call" | "Book a free call" (Header/Sticky) |
| :--- | :--- | :--- | :--- |
| `about.html` | 0 | 1 | 2 (Header + Sticky) |
| `booking-confirmation.html` | 0 | 0 | 1 (Header; Sticky hidden) |
| `contact.html` | 0 | 1 | 1 (Header; Sticky hidden) |
| `diagnostic-intake.html` | 0 | 0 | 1 (Header; Sticky hidden) |
| `how-we-work.html` | 0 | 1 | 2 (Header + Sticky) |
| `independence.html` | 0 | 1 | 2 (Header + Sticky) |
| `index.html` | 0 | 2 (Hero + CTA band) | 2 (Header + Sticky) |
| `insight-article.html` | 0 | 1 | 2 (Header + Sticky) |
| `insights.html` | 0 | 1 | 2 (Header + Sticky) |
| `privacy.html` | 0 | 0 | 2 (Header + Sticky) |
| `quick-fit-check.html` | 0 | 1 (Result CTA) | 2 (Header + Sticky) |
| `sample-blueprint-delivery.html` | 0 | 1 | 2 (Header + Sticky) |
| `sample-blueprint.html` | 0 | 2 (Hero + CTA band) | 2 (Header + Sticky) |
| `services.html` | 0 | 2 (Hero + CTA band) | 2 (Header + Sticky) |
| `sourcing-blueprint.html` | 0 | 2 (Hero + CTA band) | 2 (Header + Sticky) |
| `stage-delivery-installation.html` | 0 | 1 | 2 (Header + Sticky) |
| `who-we-serve.html` | 0 | 1 | 2 (Header + Sticky) |

---

## H3. Quick fit check test cases (Executed in Headless Chrome)

| Test Case | Inputs | Expected Outcome | Actual Outcome | Result Button | Button Href | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Case 1** | Q6 = Yes | Probably not the right fit | Probably not the right fit | "Contact us" | `contact.html` | **PASS** |
| **Case 2** | Q1 = Something else, Q6 = No | Probably not the right fit | Probably not the right fit | "Contact us" | `contact.html` | **PASS** |
| **Case 3** | Q1 = Office or hospitality furniture, Q6 = No | Possibly a fit, scope first | Possibly a fit, scope first | "Book a free 30-minute call" | `contact.html` | **PASS** |
| **Case 4** | Q1 = Residential, Q2 = Under 10, Q4 = Just exploring, Q6 = No | A conversation first | A conversation first | "Book a free 30-minute call" | `contact.html` | **PASS** |
| **Case 5** | Q1 = Residential, Q2 = 10 to 50, Q4 = In 3 to 6 months, Q6 = No | A good fit | A good fit | "Book a free 30-minute call" | `contact.html` | **PASS** |

*Note: Direct links to `diagnostic-intake.html` are confirmed completely absent from all Quick Fit outcomes.*

---

## H4. Diagnostic intake initial state test (Executed in Headless Chrome)

- **Test A (Clean profile / first-time visitor):**
  - Expected visible pane: `pane-1` ("1 Business profile")
  - Actual visible pane: `pane-1`
  - Active step progress: Step 1 active (`step-nav--active`)
  - Status: **PASS**
- **Test B (URL query parameter `?step=3`):**
  - Expected visible pane: `pane-3` ("3 Capability and capacity")
  - Actual visible pane: `pane-3`
  - Active step progress: Step 3 active (`step-nav--active`)
  - Status: **PASS**

---

## H5. Contact page test (Executed in Headless Chrome)

- **Field Required Attributes:**
  - `full-name`: Required (`true`)
  - `company-name`: Required (`true`)
  - `phone-number`: Required (`true`)
  - `work-email`: Required (`true`)
  - `your-role`: Optional (`false`)
  - `city-state`: Optional (`false`)
  - `consent-check`: Checked by default
- **Empty Form Submission:**
  - Number of field validation errors triggered: `4`
  - Error messages: "This field is required" rendered under Name, Company, Phone, and Email. Form submission blocked.
- **Valid Form Submission:**
  - Destination URL: `http://localhost:8000/booking-confirmation.html`
  - Navigated successfully: `true`
- **Booking Confirmation Intake Card Verification:**
  - Card title: "Make the call more useful"
  - Explanatory copy: "Share your numbers before we speak. It is optional."
  - Button text: "Open the diagnostic intake"
  - Button target: `diagnostic-intake.html`
  - Status: **PASS**

---

## H6. Insight article layout dimensions & Numeral scan

- **Article Layout Computed Bounding Boxes:**
  - **At 1440px viewport:**
    - Sidebar width: `240px`
    - Reading column width: `700px`
    - Gap width: `64px`
    - Key takeaways box width: `700px`
    - Status: **PASS** (Zero empty right half; box matches reading column width)
  - **At 1920px viewport:**
    - Sidebar width: `240px`
    - Reading column width: `700px`
    - Gap width: `64px`
    - Key takeaways box width: `700px`
    - Status: **PASS**
- **Double Numeral DOM Scan (`^\s*(\d+)\s+\1\b`) across all 18 pages:**
  - Number of double numeral occurrences found: `0`
  - Status: **PASS**

---

## H7. Verification metrics across all 18 pages

- **Horizontal Overflow Failures:** `0` (Tested at 1440px, 1024px, 768px, and 390px across all 18 pages).
- **Axe-core Accessibility Violations:** `0` (Zero WCAG 2.1 AA violations across all 18 pages).
- **Canonical Audit (`audit_canonical.py`):** Unmodified, executed.
  - The 9 pages reporting deviations reflect intentional V2 funnel updates (e.g. replacing legacy "Request a diagnostic" with "Book a free 30-minute call" and adding the optional intake card on booking confirmation).
  - All V2 copy additions and revisions are documented in `extract/copy-source.txt` under `=== V2 CHANGES ===`.
- **Em Dash Scan:** `0` (Zero `\u2014` or `&mdash;` characters found across prototype and source text).

---

## H8. Summary of changes, copy needed, and judgment calls

### 1. COPY CHANGES V2
- Replaced legacy primary CTA "Request a diagnostic" across all 18 pages with "Book a free 30-minute call" (hero, cards, CTA bands) and "Book a free call" (header and mobile sticky bar), all routing directly to `contact.html`.
- Updated utility bar text to prepend "Free 30-minute first call. ".
- Added Home page "Is this for you?" strip with 4 profile chips linking to `who-we-serve.html` and Quick fit check.
- Added Home page "Led by" strip featuring Meera Kapoor and Arjun Rao linking to `about.html`.
- Added Home page short FAQ section ("Questions we hear often") reusing the 3 standard questions from `services.html`.
- Updated Contact form heading to "Book your free 30-minute scoping call" with subtext "No cost, no obligation." and submit button "Book a free 30-minute call".
- Updated Quick fit check outcome CTAs to "Book a free 30-minute call" (fit outcomes) and "Contact us" (probably not a fit).
- Added optional intake card on `booking-confirmation.html` titled "Make the call more useful" with button "Open the diagnostic intake".
- Added visible "Coming soon" badges to stub cards and featured card on `insights.html`, and removed static pagination.
- Appended all revisions to [copy-source.txt](file:///d:/DPM/extract/copy-source.txt) under `=== V2 CHANGES ===`.

### 2. COPY NEEDED
- Explanatory deep-dive case studies for stages 1, 2, 3, 4, and 6 on `sample-blueprint.html` (currently anchored with explicit "Full reasoning coming soon" notices).
- Full article copy for the 5 stub articles on `insights.html` (currently marked with visible "Coming soon" badges).

### 3. JUDGMENT CALLS
- **Mobile Sticky Bottom Bar:** Added a sticky bottom bar on mobile viewports (`<= 768px`) with direct "Call" (`tel:+919810000000`) and "Book a free call" (`contact.html`) buttons with 44px minimum tap targets. Excluded on `contact.html`, `diagnostic-intake.html`, and `booking-confirmation.html` to avoid form obstruction.
- **Form Friction Reduction:** Set `your-role` and `city-state` fields as optional on `contact.html`, and pre-checked the consent checkbox so workshop owners can book a scoping call in under 15 seconds.
- **Intake Funnel Placement:** Shifted `diagnostic-intake.html` from a gatekeeper before speaking to an optional preparation step offered on `booking-confirmation.html` ("Make the call more useful"), defaulting to Step 1 while allowing URL jumping (`?step=3`) and local storage resumption.
- **Tablet Navigation Optimization:** Retained a clean 7-item desktop navigation bar without wrapping or overflow down to 1024px by using responsive container scaling and font sizing, moving "Independence" to the mobile drawer and footer.
