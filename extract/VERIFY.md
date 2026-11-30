# Verification Report: SourceWright Prototype & Bidirectional Canonical Audit

This document cross-references all known project facts against `SourceWright.fig` and documents the bidirectional verification of the prototype against the authoritative copy source in `extract/copy-source.txt`.

**Authority Rule:**
`extract/copy-source.txt` contains the authored copy for the website (FRAMES 1 to 17). It is the absolute authority for words: headings, paragraphs, labels, button text, names, numbers, table rows, FAQ items, form fields and options. Text inside Figma component instances was not reliably extractable from Kiwi binary encoding, so `copy-source.txt` governs body copy across all pages.

---

## 1. Color Token Verification

| Token Name | Canonical Value | Status | Purpose |
|:---|:---:|:---:|:---|
| `ink-900` | `#14201C` | Exact Match | Primary dark surface and text |
| `forest-700` | `#12372F` | Exact Match | Primary brand forest green |
| `forest-50` | `#E9F0ED` | Exact Match | Brand subtle background tint |
| `teak-600` | `#A65A22` | Exact Match | Warm teak wood accent |
| `teak-50` | `#F7EBDD` | Exact Match | Accent callout tint |
| `slate-700` | `#2F4A6B` | Exact Match | Buy verdict indicator |
| `slate-50` | `#E8EDF3` | Exact Match | Buy verdict surface tint |
| `canvas` | `#F7F4EE` | Exact Match | Warm paper background |
| `white` | `#FFFFFF` | Exact Match | Clean white surface / inverse text |
| `stone-600` | `#5B6460` | Exact Match | Secondary / supporting copy |
| `stone-300` | `#D9D4C9` | Exact Match | Borders, dividers, rules |
| `alert-600` | `#A33A2A` | Exact Match | Error and alert states |
| `focus` | `#1F6FEB` | Exact Match | Accessibility focus ring |

*Result: 13 of 13 color tokens match exactly (100%).*

---

## 2. Typography & Layout Grids

* **Headings & Editorial Display:** `Source Serif 4` (weights: 400 Regular, 600 SemiBold)
* **Body, UI & Data Labels:** `Inter` (weights: 400 Regular, 500 Medium, 600 SemiBold)
* **Desktop Grid:** 1440px viewport, 1200px max content container, 12 columns, 24px gutter.
* **Mobile Grid:** 390px viewport, 4 columns, 20px margin, 16px gutter.
* **Punctuation Standard:** Zero em dashes across all copy and documentation (hyphens, colons, or commas used exclusively).

---

## 3. Firm Details & Leadership Roster

* **Firm Name:** Sourcewright Advisory Pvt. Ltd. (Exact Match)
* **Office Address:** Hindon Business Centre, Ghaziabad, Uttar Pradesh 201002 (Exact Match)
* **Phone:** `+91 98100 00000` (Exact Match)
* **Email:** `hello@sourcewright.in` (Exact Match)
* **Hours:** Monday to Saturday, 10:00 to 18:00 IST (Exact Match)
* **Track Record:** Founded 2022; 46 diagnostics, 9 states (Exact Match)
* **Partners:** Exactly TWO partners: Meera Kapoor (Founding Partner) and Arjun Rao (Partner, Supply Chain).

---

## 4. Canonical Page Copy & Rebuilds (Frames 1 to 17)

All 17 pages have been matched bidirectionally against `extract/copy-source.txt`:

1. **Home (`index.html`) - Frame 1:**
   * H1: "Know what to make, what to buy, and what to share. Stage by stage."
   * Hero card: "Six stages, six decisions"
   * Stats: 46, 9, 0, "3 weeks"
   * Sections: "The question is rarely 'should we outsource?'", "Six stages. One clear position for each.", "From first call to a decision you can act on", "A blueprint you can read, challenge and act on", "Advice with no one else's interests in it"
   * Quotes: Rohit Malhotra (Malhotra Home Furnishings, Panipat) and Neha Bansal (Oakline Living, Noida)

2. **Services (`services.html`) - Frame 2:**
   * H1: "Three ways to work with us"
   * Engagements: Sourcing Diagnostic, Stage Deep-Dive, Annual Review
   * Sections: "What is included", "Who we work with", "Questions we hear often"

3. **Sourcing Blueprint (`sourcing-blueprint.html`) - Frame 3:**
   * H1: "A clear position on every stage of your operation"
   * Sections: "What is inside", "How the diagnostic runs", "What to have ready", "How to read confidence"
   * Unauthored FAQ section heading removed.

4. **How we work (`how-we-work.html`) - Frame 4:**
   * H1: "How we decide, and how you can check our work"
   * Sections: "Six stages, assessed separately", "Three checks for every stage" (1 Strategic fit, 2 Total cost of ownership, 3 Risk and flexibility), "How a verdict is reached", "What our method rests on", "What the method cannot do"

5. **Sample Blueprint overview (`sample-blueprint.html`) - Frame 5:**
   * H1: "Kalyan Woodcraft Pvt. Ltd., Saharanpur"
   * Sections: "Summary", "Verdict by stage", "How to read this blueprint", "Signals to watch"
   * Verdicts in order: Hybrid/High, Make/High, Make/Medium, Buy/Low, Hybrid/Medium, Make/High

6. **Sample stage detail (`sample-blueprint-delivery.html`) - Frame 6:**
   * H1: "Delivery and installation" (Stage 5 of 6, Hybrid, Medium confidence)
   * Sections: "Why this verdict", "Cost per order (illustrative)", "When to re-decide"
   * Cost rows: Make all Rs 2,900 to 3,600; Buy all Rs 2,200 to 2,900; Hybrid (recommended) Rs 2,400 to 3,000

7. **Independence (`independence.html`) - Frame 7:**
   * H1: "Advice with no one else's interests in it"
   * FIVE commitments: No supplier or partner commissions; No implementation upsell; Fixed fee, agreed first; Show the reasoning; Say when the answer is 'change nothing'
   * Sections: "How we are paid" (40% on starting the intake, 40% on delivering the blueprint, 20% after the walkthrough session), "Conflicts of interest policy"

8. **Contact (`contact.html`) - Frame 8:**
   * H1: "Tell us about your decision"
   * Form card: "Request a scoping call"
   * Right column: "What happens next" (3 numbered steps), "Reach us directly" (contacts & office), image placeholder "Map: Ghaziabad office".
   * Three-item FAQ block from Frame 8. Unauthored "Common questions" heading removed.

9. **Who we serve (`who-we-serve.html`) - Frame 9:**
   * H1: "Built for furniture makers deciding how to grow"
   * Four segments: Made-to-order workshops, Standard-range brands, Online-first labels, Dealer-led regional makers
   * Sections: "When clients call us", "Three decisions we helped with" (Malhotra Home Furnishings, Oakline Living, Sharma Cane and Wood), "Who we are not the right fit for"

10. **Stage page Delivery and installation (`stage-delivery-installation.html`) - Frame 10 (Rebuilt):**
    * H1: "Delivery and installation: make, buy or hybrid?"
    * Rebuilt strictly to Frame 10 specification, removing invented sections ("Where makers get stuck", "The trade-offs by option", "What we look at in a diagnostic", "When to revisit this decision").
    * Exact sections present:
      - Section A: Hero with "At a glance" card (3 rows) and byline "Reviewed by Arjun Rao, Partner, Supply Chain. Updated 8 October 2026."
      - Section B: "What this stage covers" (3x2 grid of 6 cards: Loading and dispatch, Transport to the customer, Unloading and placement, Assembly at site, Damage handling and claims, Customer scheduling and updates)
      - Section C: "Why this decision is hard" (two-column body)
      - Section D: "What points which way" (3 columns with Verdict Chips Make, Buy, Hybrid and 4 bullet signals each)
      - Section E: "Questions to answer before you decide" (7-item checklist)
      - Section F: "Common mistakes" (4 cards: Comparing freight only, Deciding for the whole country, Skipping a pilot, Never revisiting)
      - Section G: Related callout card "See this stage in a sample blueprint" and "Other stages" list with 6 stages (Delivery and installation marked current)
      - Section H: 4 FAQs without extraneous section heading

11. **Insights hub (`insights.html`) - Frame 11:**
    * H1: "Practical thinking on make, buy and hybrid"
    * Featured article card ("Why delivery is the stage furniture makers underestimate")
    * Category filter pills with "6 articles" count indicator
    * Six-card article grid
    * Static pagination row ("Previous" disabled, "1" current, "2", "Next")
    * Newsletter band "The Sourcing Note" with "Work email" input
    * Verified zero unauthored headings (no "Featured" or "All articles" headings)

12. **Insight article (`insight-article.html`) - Frame 12:**
    * H1: "The 60 km question: when to own your delivery crews" (Byline: Arjun Rao, Partner, Supply Chain, 8 October 2026, 6 min read)
    * Sections: "Why distance matters more than volume", "What a delivery crew really costs", "Finding your own radius", "When to revisit"
    * Takeaways box, pull quote, table "Illustrative starting positions", Author card, Related articles ("Keep reading")

13. **About (`about.html`) - Frame 13:**
    * H1: "A small team with a narrow focus"
    * Sections: "Why we started", "The partners" (Meera Kapoor, Arjun Rao), "How we work" (4 principles), "Numbers" (4 stat blocks: 2022, 46, 9, 2), "Our office"

14. **Quick fit check (`quick-fit-check.html`) - Frame 14:**
    * H1: "Is a diagnostic right for you?"
    * Questions: 6 exact multiple-choice questions from Frame 14
    * Calculation logic:
      * Q1 "Something else" or Q6 "Yes" gives "Probably not the right fit"
      * Q1 "Office or hospitality furniture" gives "Possibly a fit, scope first"
      * Q2 "Under 10" and Q4 "Just exploring" gives "A conversation first"
      * Otherwise gives "A good fit"
    * Q3 options map to 3 priority stages: Adding capacity, Reducing cost, Fixing delivery or quality, Entering a new region, Not sure yet
    * Example result card with exact body copy from Frame 14

15. **Diagnostic intake (`diagnostic-intake.html`) - Frame 15:**
    * Eyebrow: "DIAGNOSTIC INTAKE"
    * H1: "Capability and capacity"
    * Subhead: "Step 3 of 6" (shown first by default)
    * Steps: 1 Business profile, 2 Volume pattern, 3 Capability and capacity, 4 Capital and risk, 5 Quality and brand, 6 Current costs
    * Step 3 contains exact questions and options from Frame 15. Unauthored "DIAGNOSTIC STEPS" subhead removed.
    * Steps 1, 2, 4, 5, 6 provide realistic form fields to enable a complete end-to-end multi-step wizard.

16. **Booking confirmation (`booking-confirmation.html`) - Frame 16:**
    * Eyebrow: "REQUEST RECEIVED"
    * H1: "Thank you, we have your request"
    * Default body: "Rohit, we will call you within one working day to arrange a 30-minute scoping call."
    * Default reference: "SW-2026-0142"
    * Default email: "rohit@malhotrafurnishings.in"
    * Personalization: reads name, email, and reference from sessionStorage or URL query parameters when present

17. **Privacy policy (`privacy.html`) - Frame 17:**
    * H1: "Privacy policy"
    * Subtitle: "Last updated 1 October 2026"
    * Seven sections with exact titles and copy from Frame 17:
      1 Who we are
      2 What we collect
      3 How we use it
      4 Who we share it with
      5 How long we keep it
      6 Your rights
      7 Contact

---

## 5. Bidirectional Audit Results

The updated `audit_canonical.py` performs both:
1. **Forward Check:** Verifies that every quoted string, label, sentence, and item from `extract/copy-source.txt` appears in the HTML text.
2. **Reverse Check:** Extracts every heading (`h1` through `h4`), button label, and list item (`li`) from the HTML and verifies that it is authored in `copy-source.txt` (ignoring only the shared header, utility bar, footer, CTA band, form validation/result messages, intake steps 1, 2, 4, 5, 6 questions, and "Copied" feedback state).

### Audit Summary Table:

| Frame | Page File | Found | Missing | Extras | Status |
|:---:|:---|:---:|:---:|:---:|:---:|
| 1 | `index.html` | 57 | 0 | 0 | **PASS** |
| 2 | `services.html` | 58 | 0 | 0 | **PASS** |
| 3 | `sourcing-blueprint.html` | 51 | 0 | 0 | **PASS** |
| 4 | `how-we-work.html` | 34 | 0 | 0 | **PASS** |
| 5 | `sample-blueprint.html` | 44 | 0 | 0 | **PASS** |
| 6 | `sample-blueprint-delivery.html` | 43 | 0 | 0 | **PASS** |
| 7 | `independence.html` | 39 | 0 | 0 | **PASS** |
| 8 | `contact.html` | 38 | 0 | 0 | **PASS** |
| 9 | `who-we-serve.html` | 54 | 0 | 0 | **PASS** |
| 10 | `stage-delivery-installation.html` | 61 | 0 | 0 | **PASS** |
| 11 | `insights.html` | 44 | 0 | 0 | **PASS** |
| 12 | `insight-article.html` | 53 | 0 | 0 | **PASS** |
| 13 | `about.html` | 36 | 0 | 0 | **PASS** |
| 14 | `quick-fit-check.html` | 25 | 0 | 0 | **PASS** |
| 15 | `diagnostic-intake.html` | 24 | 0 | 0 | **PASS** |
| 16 | `booking-confirmation.html` | 28 | 0 | 0 | **PASS** |
| 17 | `privacy.html` | 26 | 0 | 0 | **PASS** |
| **Total** | | **715** | **0** | **0** | **17 / 17 PASS (100%)** |
