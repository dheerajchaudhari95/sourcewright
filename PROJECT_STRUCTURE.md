# Sourcewright Advisory - Project Folder & File Structure

Root directory: `d:/DPM/`

## Overview

| Directory / File | Purpose |
| :--- | :--- |
| `sourcewright-prototype/` | Clickable static website prototype (HTML, CSS, self-hosted fonts, JS, and `serve.py`) |
| `extract/` | Authoritative copy source (`copy-source.txt`) and Figma design extraction artifacts |
| `qa/verification/` | Verification reports, raw evidence logs, JSON test outputs, and QA screenshots |
| `SourceWright.fig` | Original Figma design file |
| `audit_canonical.py` | Bidirectional canonical copy audit script comparing prototype HTML against `extract/copy-source.txt` |
| Root `*.js` / `*.py` scripts | Build, verification, inspection, and migration helper scripts |

---

## Directory Tree

```text
d:/DPM/
├── sourcewright-prototype/                  # Static website prototype
│   ├── css/
│   │   ├── tokens.css                       # Design tokens (colors, fonts, spacing, radii)
│   │   ├── base.css                         # Reset, typography scale, containers, focus styles
│   │   ├── components.css                   # Website components, responsive nav, preview cards
│   │   └── document.css                     # Client-facing 12-page A4 document & print/embed styles
│   ├── fonts/                               # Self-hosted WOFF2 fonts
│   │   ├── inter-400.woff2
│   │   ├── inter-500.woff2
│   │   ├── inter-600.woff2
│   │   ├── source-serif-4-600.woff2
│   │   └── source-serif-4-700.woff2
│   ├── js/
│   │   ├── layout.js                        # Shared utility bar, header, mobile drawer, footer, sticky bar
│   │   ├── main.js                          # Accordions, mobile menu, smooth scroll, preview scaling
│   │   └── pages/
│   │       ├── blueprint-document.js        # Embed mode (?embed=1, ?page=N) & toolbar jump select
│   │       ├── booking-confirmation.js      # Dynamic client reference & name personalization
│   │       ├── contact.js                   # Scoping call form validation & sessionStorage
│   │       ├── diagnostic-intake.js         # 6-step intake wizard & localStorage persistence
│   │       ├── insight-article.js           # Scroll-spy TOC & copy-link feedback
│   │       ├── insights.js                  # Category filter pills & newsletter validation
│   │       └── quick-fit-check.js           # 6-question fit calculator & stage mapping
│   ├── qa/                                  # Legacy prototype screenshot captures (desktop/mobile)
│   ├── index.html                           # Home page
│   ├── services.html                        # Services (Diagnostic, Deep-Dive, Annual Review)
│   ├── sourcing-blueprint.html              # Sourcing Blueprint overview & process
│   ├── how-we-work.html                     # Methodology & confidence levels
│   ├── sample-blueprint.html                # Sample Blueprint gateway with live scaled previews
│   ├── sample-blueprint-document.html       # 12-page A4 client-facing Sample Blueprint document
│   ├── sample-blueprint-delivery.html       # Redirect stub to sample-blueprint-document.html#page-9
│   ├── independence.html                    # Independence commitments & fee structure
│   ├── contact.html                         # Free 30-minute scoping call booking form
│   ├── who-we-serve.html                    # Target furniture maker profiles
│   ├── stage-delivery-installation.html     # Stage 5 deep-dive page
│   ├── insights.html                        # Insights hub with category filtering
│   ├── insight-article.html                 # Article: "The 60 km question: when to own your delivery crews"
│   ├── about.html                           # Firm background & partners (Meera Kapoor, Arjun Rao)
│   ├── quick-fit-check.html                 # 6-question diagnostic fit check
│   ├── diagnostic-intake.html               # Optional 6-step diagnostic intake form
│   ├── booking-confirmation.html            # Confirmation page with optional intake link
│   ├── privacy.html                         # Privacy policy
│   ├── styleguide.html                      # Design system reference board
│   ├── serve.py                             # Local dev server (port 8000) with Cache-Control: no-cache
│   ├── README.md                            # Prototype setup, directory, and cache-busting guide
│   ├── build_prototype.py
│   ├── check_prototype.py
│   ├── generate_all.py
│   ├── generate_part2.py
│   └── test_server.py
├── extract/                                 # Copy source & Figma extraction data
│   ├── copy-source.txt                      # Authoritative copy source for all pages
│   ├── all_strings.json
│   ├── canvas_raw.bin
│   ├── components.md
│   ├── COPY_DIFF.md
│   ├── decoded_nodes.json
│   ├── FINAL_REPORT.md
│   ├── frame_1.txt ... frame_17.txt
│   ├── meta.json
│   ├── missing_prelim.txt
│   ├── MISSING.md
│   ├── pages.json
│   ├── strings_8900_plus.txt
│   ├── thumbnail.png
│   ├── tokens.json
│   └── VERIFY.md
├── qa/
│   └── verification/                        # Audit reports, evidence, and test outputs
│       ├── evidence/                        # Raw CLI/browser verification logs
│       ├── screens/                         # Historical verification screenshots
│       ├── CLOSEOUT_REPORT.md
│       ├── REVISION_REPORT.md
│       ├── VERIFICATION_REPORT.md (if present)
│       ├── GAPS_FINAL_RESULTS.json
│       ├── H2_COUNTS.json
│       ├── H3_RESULTS.json
│       ├── H4_RESULTS.json
│       ├── H5_RESULTS.json
│       ├── H6_RESULTS.json
│       ├── H7_RESULTS.json
│       ├── PART_1_4_DOM_EVIDENCE.json
│       ├── PART3_FULL_RESULTS.json
│       ├── PREVIEW_CACHE_RESULTS.json
│       ├── STEP0_BASELINE.json
│       ├── STEP0_COMPARISON.json
│       ├── execute_closeout.js
│       ├── package.json
│       └── package-lock.json
├── SourceWright.fig                         # Figma source file
├── audit_canonical.py                       # Bidirectional canonical copy audit script
├── build_doc_page.js                        # Generator for sample-blueprint-document.html
├── bump_versions.js                         # Cache-busting ?v=YYYYMMDD updater for HTML includes
├── verify_all_part3.js                      # Full Part 3 verification suite
├── verify_gaps_final.js                     # Document layout, chart, text dump, overflow & axe suite
├── verify_previews_and_cache.js             # Preview iframe, bounding box, cache & axe suite
├── check_doc_geometry.js                    # 794x1123 A4 page geometry checker
├── check_layout_metrics.js                  # Footer gap & fill ratio checker
├── check_em_dash.py                         # Em dash scanner
├── check_overflow.js                        # Multi-viewport overflow checker
├── package.json                             # Root Node config
└── PROJECT_STRUCTURE.md                     # This file
```

*(Excluded from tree: `node_modules/` and `__pycache__/`.)*
