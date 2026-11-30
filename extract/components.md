# Sourcewright Component Library

> [!NOTE]
> All components are static, editable specimens sourced from the Figma file `SourceWright.fig`, Components page. Colors are bound to the Color collection; typography uses shared text styles. No prototype interactions.

---

## Navigation & Utility

### Utility Bar

**Purpose:** Persistent top bar above the header communicating firm identity and direct contact.

**Visual structure:**
- Full-width bar, 36px height, `forest-700` background, white text
- Left: tagline text in `UI/Utility`
- Right: phone number and email (with phone formatted as WhatsApp link)

**Variants:** Desktop only (no mobile utility bar shown)

**Copy from examples:**
- Tagline: *"Independent sourcing advisory for residential furniture makers"*
- Phone: *"+91 98100 00000"*
- Channel: *"WhatsApp"*
- Email: *"hello@sourcewright.in"*

---

### Header Desktop

**Purpose:** Primary navigation with single CTA. Anchors every desktop page.

**Visual structure:**
- Full-width, 72px height, `canvas` background
- Left: Sourcewright wordmark (Source Serif 4 SemiBold)
- Centre: nav links  -  Services | How we work | Sample Blueprint | Insights | About
- Right: Primary CTA button  -  "Request a diagnostic"
- Active nav item: `forest-50` underline

**Variants/States:**
- Default (menu closed)
- Active state: underline on current page link

**Copy from examples:**
- Wordmark: *"Sourcewright"*
- Nav items: *"Services"*, *"How we work"*, *"Sample Blueprint"*, *"Insights"*, *"About"*
- CTA: *"Request a diagnostic"*

**Notes:** "A quiet, dependable frame. A single primary action anchors the navigation."

---

### Header Mobile (Menu open)

**Purpose:** Mobile navigation overlay with full menu and CTA.

**Visual structure:**
- Full-width overlay panel, `ink-900` background
- Top: Sourcewright wordmark (white), close icon (top right)
- Stacked nav links in white, large type
- Bottom: Primary button "Request a diagnostic"

**Variants/States:**
- Default (closed)  -  shows wordmark + hamburger icon
- Menu open  -  full overlay

**Copy from examples:**
- Wordmark: *"Sourcewright"*
- Nav items: *"Services"*, *"How we work"*, *"Sample Blueprint"*, *"Insights"*, *"About"*
- CTA: *"Request a diagnostic"*

**Notes:** "The mobile menu shows the same navigation and diagnostic action."

---

## Actions

### Button

**Purpose:** Primary interactive trigger. One primary action per screen.

**Visual structure:**
- Pill-shaped, `radius/md` (6px)
- Label: `UI/Label`  -  Inter Medium
- Arrow-right icon to the right of label
- Size M: larger padding; Size S: compact

**Variants:**
| Type | Size | State |
|------|------|-------|
| Primary | M | Default, Hover, Focus, Disabled |
| Primary | S | Default, Hover, Focus, Disabled |
| Secondary | M | Default, Hover, Focus, Disabled |
| Secondary | S | Default, Hover, Focus, Disabled |
| Text link (Ghost) | M | Default, Hover, Focus, Disabled |
| Text link (Ghost) | S | Default, Hover, Focus, Disabled |

**States:**
- **Default:** `forest-700` fill, white label
- **Hover:** slightly lighter fill
- **Focus:** `focus` (#1F6FEB) ring outline
- **Disabled:** muted opacity, `stone-300` border

**Copy from examples:**
- *"Request a diagnostic"*
- *"Request a scoping call"*
- *"Open the sample blueprint"*
- *"Read how we decide"*
- *"Discuss a deep-dive"*
- *"Ask about annual reviews"*

---

### CTA Band

**Purpose:** Full-width conversion band prompting the primary action.

**Visual structure:**
- Full-width, `forest-700` background, white text
- Left: H2 headline + body copy
- Right: Primary button

**Variants:** Desktop / Default (single layout shown)

**Copy from examples:**
- Headline: *"Not sure what to make and what to buy?"*
- Body: *"A short diagnostic call gives you a clear starting position for every stage of your operation."*
- CTA: *"Request a diagnostic"*

---

## Footer

### Footer Desktop

**Purpose:** Site-wide footer with navigation, contact details and legal links.

**Visual structure:**
- Full-width, `ink-900` background, white text
- Row 1: Wordmark
- Row 2: Four link columns  -  Services | Resources | Company | Contact
- Divider rule
- Row 3: Copyright + legal links (Privacy, Terms)

**Columns and links:**
- **Services:** Sourcing Diagnostic, Stage Deep-Dive, Annual Review
- **Resources:** Sample Blueprint, Insights, How we work
- **Company:** About, Independence, Who we serve
- **Contact:** Sourcewright Advisory Pvt. Ltd., Hindon Business Centre, Ghaziabad, Uttar Pradesh 201002, +91 98100 00000, hello@sourcewright.in

**Legal:**
- *"2026 Sourcewright Advisory Pvt. Ltd."*
- Links: *"Privacy"*, *"Terms"*

---

### Footer Mobile

**Purpose:** Stacked mobile footer matching desktop content.

**Visual structure:**
- Same columns as desktop but stacked vertically
- Wordmark at top, columns below, legal at bottom
- Closing note below divider

**Copy from examples:**
- *"Built to support a considered conversation."*
- *"Service routes, independent guidance and contact details remain visible in both formats. White text at 70% provides a quieter secondary hierarchy on ink."*

---

## Evidence & Editorial Content

### Verdict Chip

**Purpose:** Communicates the make/buy/hybrid recommendation at a glance.

**Visual structure:**
- Small pill/chip with icon + label
- Always paired with Confidence Meter

**Variants:**

| Variant | Background | Icon | Label |
|---------|-----------|------|-------|
| Make | `forest-700` | make icon | *"Make"* |
| Buy | `slate-700` | buy icon | *"Buy"* |
| Hybrid | `teak-600` | hybrid icon | *"Hybrid"* |

**Notes:** "Verdict and confidence always shown together." Verdict chip is never shown without confidence meter.

---

### Confidence Meter

**Purpose:** Shows reliability of the verdict based on data provided.

**Visual structure:**
- Three-segment bar, left-to-right fill
- Label below: "High confidence" / "Medium confidence" / "Low confidence"
- Always paired with Verdict Chip

**Variants:**

| Variant | Segments filled | Label |
|---------|----------------|-------|
| High | 3 of 3 | *"High confidence"* |
| Medium | 2 of 3 | *"Medium confidence"* |
| Low | 1 of 3 | *"Low confidence"* |

**Copy explanations (from Sourcing Blueprint page):**
- High: *"Based on figures you supplied and checked against our benchmarks. Act with confidence."*
- Medium: *"Some figures estimated. Act, and plan to confirm key assumptions."*
- Low: *"Key data missing. Treat as a starting position and gather the data we list."*

---

### Stage Card

**Purpose:** Represents one of the six value-chain stages in the Sourcing Blueprint.

**Visual structure:**
- Card with stage number (eyebrow), stage name (H3), one-line description (Body)
- In overview pages: may include Verdict Chip + Confidence Meter
- In How we work: appears without verdict (descriptive only)

**Default copy:**
- *"Finishing"* / *"Surface preparation, coating and final cure."*

**All six stages:**
1. Component production  -  *"Cutting, turning and machining of parts."*
2. Finishing  -  *"Staining, polishing and surface quality."*
3. Assembly  -  *"Putting components into finished pieces."*
4. Warehousing  -  *"Storing parts and finished goods."*
5. Delivery and installation  -  *"Getting furniture to homes, assembled."*
6. After-sales service  -  *"Repairs, replacements and warranty."*

---

### Content Card

**Purpose:** Presents a named insight or feature with a headline and supporting body text.

**Visual structure:**
- Flat card, `canvas` or white background
- Optional icon or stage indicator at top
- H3 headline (Source Serif 4 SemiBold)
- Body copy (Inter Regular)
- Optional text link at bottom

**Default copy:**
- Headline: *"Know where control matters."*
- Body: *"Keep critical finishing standards close while testing partner capability for lower-risk stages."*

---

### Stat Block

**Purpose:** Highlights a single quantitative proof point.

**Visual structure:**
- Large number (Display scale, Source Serif 4 SemiBold)
- Short label (Body, Inter Regular)
- Optional small supporting sentence

**Default copy:**
- Number: *"6"*
- Label: *"Value-chain stages assessed"*
- Supporting: *"From material sourcing to final dispatch in a typical Sourcing Blueprint."*

**Other stat examples (from Home page):**
- *"diagnostics completed since 2022"*
- *"states where our clients operate"*
- *"commissions taken from suppliers or logistics partners"*
- *"3 weeks"* / *"average time from scoping call to blueprint"*

---

### Quote Block

**Purpose:** Presents a client testimonial with attribution.

**Visual structure:**
- Opening quotation mark (decorative, large)
- Quote text (H3 or Body L, Source Serif 4 SemiBold)
- Attribution line: Name (Inter Semi Bold) + Role/firm (Inter Regular)

**Default copy:**
- Quote: *(see examples below)*
- Name: *"Neeraj Mehta"*
- Attribution: *"Founder, Katha Living"*

**All testimonials found:**
- *Rohit Malhotra*, Managing Director, Malhotra Home Furnishings, Panipat  -  *"We were about to buy a second finishing line. The blueprint showed our real constraint was delivery. It saved us from a very expensive mistake."*
- *Neha Bansal*, Operations Head, Oakline Living, Noida  -  *"It was the first time an advisor showed me the reasoning, not just a recommendation. I could challenge every number."*

---

### Team Card

**Purpose:** Introduces a team member with name, role and short bio.

**Visual structure:**
- Photo placeholder (1:1 aspect ratio)
- Name (H3, Source Serif 4 SemiBold)
- Role (UI/Label, Inter Medium)
- Bio (Body, Inter Regular)

**Partners referenced:**
- Meera Kapoor (Founding Partner)
- Arjun Rao (Partner, Supply Chain)

---

### Article Card

**Purpose:** Promotes an Insights article with title and teaser.

**Visual structure:**
- Photo/thumbnail (16:9 or 4:3, 416px wide)
- Eyebrow category label
- Article title (H3)
- Teaser text (Body)
- Text link "Read more" or similar

**Default copy:**
- Title: *"Before you outsource finishing, test the process."*
- Teaser: *"Five questions to ask before moving a critical production stage outside the workshop."*

---

### Callout (Callout Banner)

**Purpose:** Sample/notice banner flagging illustrative or fictional content.

**Visual structure:**
- Full-width or card-width banner
- `teak-50` background, `teak-600` border or accent
- Icon/info symbol on left
- Short text on right

**Default copy:**
- *"Sample for a fictional client. Figures are illustrative."*
- *"Sample for a fictional client, Kalyan Woodcraft Pvt. Ltd. Figures are illustrative."*
- *"Illustrative sample, fictional client."*

---

## Forms & Validation

### Text Input

**Purpose:** Single-line text entry for forms (contact, intake, quick check).

**Visual structure:**
- Visible label above field
- Input field with `radius/sm` (4px) corners
- Helper text below (optional)
- Error message in `alert-600` (#A33A2A)

**States:** Default, Focus (focus ring `#1F6FEB`), Error (red border + error message)

**Example fields:**
- *"Full name"*, *"Business name"*, *"Role"*, *"Email"*, *"Phone (optional)"*
- *"Briefly describe the decision you are facing"* (textarea variant)

---

### Select / Dropdown

**Purpose:** Single-option selection from a predefined list.

**Visual structure:**
- Label above, chevron-down icon on right
- `radius/sm` border

**States:** Default, Focus, Error

---

### Radio Button

**Purpose:** Single choice from a small set of options.

**Visual structure:**
- Circular selector + label text
- Selected state: filled circle in `forest-700`

**States:** Default, Selected, Error

**Example options:**
- *"Under 10"*, *"10 to 50"*, *"50 to 200"*, *"Over 200"*
- *"Yes"*, *"No"*, *"Not sure"*
- *"Mostly in-house"*, *"Mostly outsourced"*, *"Mixed, without a clear policy"*

---

### Checkbox

**Purpose:** Boolean or multi-select agreement / confirmation.

**Visual structure:**
- Square checkbox + label text
- Checked state: `forest-700` fill + white check icon

**States:** Default, Selected, Error

**Example:**
- *"I agree to be contacted about my request and to the Privacy policy."*

---

## Structure & Media

### Step Progress

**Purpose:** Shows the user's position in a multi-step flow (e.g. Diagnostic intake).

**Visual structure:**
- Horizontal row of numbered steps
- Each step: circle with number + label below
- States: Complete (check icon, `forest-700`), Current (highlighted), Upcoming (muted)
- Connector lines between steps

**Variant shown:** Six steps / Step 3 current

**Copy from example:**
1. Business  -  *"Complete"*
2. Products  -  *"Complete"*
3. Production  -  *"Current step"*
4. Partners  -  *"Upcoming"*
5. Priorities  -  *"Upcoming"*
6. Review  -  *"Upcoming"*

---

### FAQ Item

**Purpose:** Collapsible question-and-answer accordion.

**Visual structure:**
- Question row: label (Inter Semi Bold) + plus/minus icon on right
- Answer: expands below, body text (Inter Regular)
- Divider rule between items

**States:** Collapsed (plus icon), Expanded (minus icon, answer visible)

**Copy from examples:**
- *"Do you recommend specific suppliers?"*
- *"How long does a diagnostic take?"* → *"About three weeks from the scoping call to the blueprint walkthrough, depending on how quickly we receive your data."*
- *"What do you need from us?"* → *"Basic information on your products, volumes, channels and current costs per stage..."*
- *"Do you introduce suppliers or logistics partners?"* → *"No. We help you define selection criteria, but we do not recommend named providers or take any fee from them."*
- *"Do you help implement the changes?"* → *"We provide an implementation checklist and a follow-up call. We do not manage implementation, which keeps our advice independent."*
- *"How is the fee set?"* → *"As a fixed fee agreed after the scoping call, paid in stages. There are no success fees."*
- *"Is our data confidential?"* → *"Yes. Everything you share is covered by a confidentiality agreement signed before the intake begins."*

---

### Breadcrumb

**Purpose:** Shows hierarchical location within the site.

**Visual structure:**
- Horizontal sequence: Home › Parent › Current
- Separator: chevron-right icon
- Current page: not linked, muted style

**Copy from example:**
- *"Home / Sample Blueprint / Finishing"*

---

### Table Row

**Purpose:** Presents structured comparison data in tabular format.

**Visual structure:**
- Row with cells for: stage number, stage name, verdict/recommendation
- Header row: Inter Medium
- Body rows: Inter Regular
- Alternating or highlighted row on hover

**Copy from example:**
- Stage *"03"* / *"Finishing"* / *"Pilot batch review required"*

**Comparison table (Services page):**
- Columns: Feature | Sourcing Diagnostic | Stage Deep-Dive | Annual Review
- Rows: Scoping call, Guided intake, All six stage verdicts, Single-stage deep model, Revisit triggers, Walkthrough session, Follow-up call

---

## Icons

**Icon set (all named icons in the component library):**

| Name | Usage |
|------|-------|
| `menu` | Mobile hamburger menu |
| `arrow-right` | Button/link directional cue |
| `chevron-down` | Dropdown, FAQ collapse |
| `chevron-right` | Breadcrumb separator, list item |
| `check` | Checklist items, commitments, completed steps |
| `plus` | FAQ collapsed state |
| `minus` | FAQ expanded state |
| `close` | Dismiss / close modal |
| `mail` | Email contact |
| `phone` | Phone contact |
| `make` | Make verdict chip |
| `buy` | Buy verdict chip |
| `hybrid` | Hybrid verdict chip |
| `info` | Callout / informational |

> [!NOTE]
> "Static variants only. No prototype interactions. Colors are bound to the Color collection; typography uses shared text styles."

---

## Image Placeholders

**Aspect ratios and sizes documented:**
- 16:9 / 416px wide  -  Photo: workshop floor
- 4:3 / 416px wide  -  Photo: workshop floor
- 1:1 / 416px wide  -  Photo: workshop floor

---

*Sourcewright / Website foundation / 2026*
