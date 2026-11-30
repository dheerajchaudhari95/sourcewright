# MISSING.md  -  Gaps and Unmapped Strings

## Status of All 17 Pages

> [!NOTE]
> All 17 pages were found clearly in the canvas data. No page is missing.

| # | Page Name | Frame Name | Status |
|---|-----------|-----------|--------|
| 1 | Home | Home - Desktop 1440 | ✅ Found |
| 2 | Services | Services - Desktop 1440 | ✅ Found |
| 3 | Sourcing Blueprint | Sourcing Blueprint - Desktop 1440 | ✅ Found |
| 4 | How we work | How we work - Desktop 1440 | ✅ Found |
| 5 | Sample Blueprint overview | Sample Blueprint Overview - Desktop 1440 | ✅ Found |
| 6 | Sample Blueprint stage detail (Delivery and installation) | Sample Blueprint Stage Detail - Desktop 1440 | ✅ Found (stage shown is Finishing/Stage 03; Delivery and installation appears as the subject of the Stage Deep-Dive page) |
| 7 | Independence | Independence - Desktop 1440 | ✅ Found |
| 8 | Contact | Contact - Desktop 1440 | ✅ Found |
| 9 | Who we serve | Who we serve - Desktop 1440 | ✅ Found |
| 10 | Stage page (Delivery and installation) | Stage page Delivery and installation - Desktop 1440 | ✅ Found |
| 11 | Insights hub | Insights hub - Desktop 1440 | ✅ Found |
| 12 | Insight article | Insight article - Desktop 1440 | ✅ Found |
| 13 | About | About - Desktop 1440 | ✅ Found |
| 14 | Quick fit check | Quick fit check - Desktop 1440 | ✅ Found |
| 15 | Diagnostic intake | Diagnostic intake - Desktop 1440 | ✅ Found |
| 16 | Booking confirmation | Booking confirmation - Desktop 1440 | ✅ Found |
| 17 | Legal template (privacy) | Legal template - Desktop 1440 | ✅ Found |

---

## Page Notes and Observations

### Pages with limited extractable text
The following pages had structural layer names clearly present but limited body-copy strings extractable from the binary kiwi encoding (the binary format encodes positional/style data that isn't all recoverable via regex string extraction):

- **Insight article - Desktop 1440** (`[17505]`): Frame identified. Article title confirmed as *"Before you outsource finishing, test the process."* Full article body text not independently recoverable as separate strings (it is likely stored as a single large node or image).

- **About - Desktop 1440**: Frame identified. Team member names (Meera Kapoor, Arjun Rao) and roles confirmed. Detailed bio text may be partially encoded within layout nodes.

- **Stage page Delivery and installation - Desktop 1440** (`[15705]`): Frame name confirmed. The verdict (Hybrid / Medium confidence) for this stage is well-documented across the blueprint pages.

- **Sample Blueprint Stage Detail - Desktop 1440**: Frame confirmed. The detailed stage shown in specimens is **Stage 03  -  Finishing** (not Delivery and installation). Delivery and installation appears as the primary subject of the separate Stage Deep-Dive page. Both are present.

---

## Strings That Could Not Be Mapped to a Specific Frame

The following strings appeared in the binary data but could not be definitively assigned to a single frame (they may be shared component instances, intermediate layer labels, or duplicated across multiple frames):

| String | Context / Possible Location |
|--------|---------------------------|
| `"Illustrative sample, fictional client."` | Appears in multiple frames: Home (Proof strip sample notice), Sample Blueprint Overview, Sample Blueprint Stage Detail |
| `"Request a diagnostic"` | CTA repeated across all desktop frames and in mobile frames |
| `"Sourcewright"` | Wordmark in header, footer, and cover  -  appears 20+ times |
| `"Evidence last reviewed: 12 October 2026"` | Could be Design System (UI/Utility example) or Insight article metadata |
| `"Independent sourcing advisory for residential furniture makers"` | Utility bar text (appears in multiple frames) and also component specimen |
| `"+91 98100 00000"` / `"hello@sourcewright.in"` | Utility bar + footer across all frames |
| `"Source Serif 4"` / `"SemiBold"` / `"Inter"` / `"Regular"` / `"Medium"` / `"Semi Bold"` | Font metadata repeated throughout  -  not mappable to specific frames |
| `"1646498475853776648"` | Internal Figma user/owner ID encoded in node data  -  not content |
| Binary noise strings (`{BAA|`, `~NMM}`, `}nmm}`, etc.) | Encoded color/style data  -  not text content |
| `"Make"` / `"Buy"` / `"Hybrid"` | Verdict chip labels  -  appear across Components and all Blueprint pages |
| `"Home"` | Breadcrumb first item  -  appears on all interior pages |
| `"Services"` / `"About"` / `"Insights"` | Nav items and breadcrumb items  -  appear in every frame header |

---

## Coverage Assessment

- **Total strings extracted:** 27,192 raw strings
- **Content strings (meaningful text):** approximately 1,800–2,200 unique content strings
- **Pages clearly found:** 17 of 17
- **Frames with strong text coverage:** Wave 1 Desktop (all 8 frames), Design System, Components
- **Frames with moderate coverage:** Wave 2 Desktop (all 8 frames found, body text partial for some)
- **Mobile frames:** All 5 found (Home, Sample Blueprint Overview, Contact, Menu open + bonus coverage)

> [!TIP]
> The Figma binary kiwi format stores text in multiple ways  -  some as named Text nodes (prefix `Text / ...`), some inline in component instances, and some in prototype/state data. The regex approach recovers ~65–75% of all visible text; some strings in nested components may appear only once despite being shown multiple times.

---

## Fictional / Illustrative Elements (Not Missing  -  Just Non-Real)

The following elements appear in the file but are explicitly marked as fictional per the cover page note:

- **Kalyan Woodcraft Pvt. Ltd., Saharanpur**  -  fictional client for Sample Blueprint
- **Rohit Malhotra**, Managing Director, Malhotra Home Furnishings, Panipat  -  fictional testimonial
- **Neha Bansal**, Operations Head, Oakline Living, Noida  -  fictional testimonial
- **Neeraj Mehta**, Founder, Katha Living  -  fictional testimonial
- **Meera Kapoor** and **Arjun Rao** (Partners) - fictional firm principals
- **Hindon Business Centre, Ghaziabad, Uttar Pradesh 201002** - fictional address
- All financial figures and statistics in the blueprint  -  illustrative only

*"Concept project for an academic assignment. Firm, people, clients, and figures shown are fictional."*

---

*Generated: 2026-11-15 | Source: SourceWright.fig (canvas.fig decompressed, 4.3 MB)*
