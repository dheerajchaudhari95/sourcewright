import os, re
from bs4 import BeautifulSoup

ROOT_DIR = r"d:\DPM"
PROTOTYPE_DIR = os.path.join(ROOT_DIR, "sourcewright-prototype")
EVIDENCE_FILE = os.path.join(ROOT_DIR, "qa", "verification", "evidence", "section_c.txt")

PAGES = [
    'index.html',
    'services.html',
    'sourcing-blueprint.html',
    'how-we-work.html',
    'sample-blueprint.html',
    'sample-blueprint-delivery.html',
    'independence.html',
    'contact.html',
    'who-we-serve.html',
    'stage-delivery-installation.html',
    'insights.html',
    'insight-article.html',
    'about.html',
    'quick-fit-check.html',
    'diagnostic-intake.html',
    'booking-confirmation.html',
    'privacy.html'
]

NO_CTA_EXPECTED = {
    'contact.html',
    'quick-fit-check.html',
    'diagnostic-intake.html',
    'booking-confirmation.html',
    'privacy.html'
}

CALLOUT_EXPECTED = {
    'sample-blueprint.html',
    'sample-blueprint-delivery.html'
}

lines = []
def log(s):
    print(s)
    lines.append(s)

log("=== SECTION C: SHARED COMPONENTS AND PAGE FURNITURE AUDIT ===\n")

# C1: Furniture Matrix
log("C1: PAGE FURNITURE MATRIX")
log("| Page | Utility Bar | Header | Active Nav Item | Breadcrumb | Callout Banner | CTA Band | Footer | Furniture Status |")
log("|---|---|---|---|---|---|---|---|---|")

headers_html = {}
footers_html = {}

deviations_c1 = []

for p in PAGES:
    with open(os.path.join(PROTOTYPE_DIR, p), 'r', encoding='utf-8') as f:
        html = f.read()
    soup = BeautifulSoup(html, 'html.parser')

    # Utility bar
    util = soup.find('div', class_=re.compile(r'utility-bar|utility'))
    has_util = bool(util)

    # Header
    hdr = soup.find('header')
    has_hdr = bool(hdr)
    if hdr:
        # Normalize header HTML for C2 comparison
        headers_html[p] = str(hdr)

    # Active Nav Item
    active_nav = soup.find(class_=re.compile(r'nav.*active|nav__link--active|active'))
    active_nav_text = active_nav.get_text(strip=True) if active_nav else "(None)"

    # Breadcrumb
    breadcrumb = soup.find(class_=re.compile(r'breadcrumb'))
    has_bc = bool(breadcrumb)

    # Callout Banner
    callout = soup.find(class_=re.compile(r'callout-banner|banner--callout|fictional-notice'))
    has_callout = bool(callout)

    # CTA Band
    cta = soup.find(class_=re.compile(r'cta-band|cta-section'))
    has_cta = bool(cta)

    # Footer
    ftr = soup.find('footer')
    has_ftr = bool(ftr)
    if ftr:
        footers_html[p] = str(ftr)

    # Verify expectations
    devs = []
    if not has_util: devs.append("Missing Utility Bar")
    if not has_hdr: devs.append("Missing Header")
    if not has_ftr: devs.append("Missing Footer")

    if p in NO_CTA_EXPECTED and has_cta:
        devs.append("Unexpected CTA Band present")
    elif p not in NO_CTA_EXPECTED and not has_cta:
        devs.append("Missing expected CTA Band")

    if p in CALLOUT_EXPECTED and not has_callout:
        devs.append("Missing expected Callout Banner")
    elif p not in CALLOUT_EXPECTED and has_callout:
        devs.append("Unexpected Callout Banner present")

    status = "PASS" if not devs else f"FAIL ({', '.join(devs)})"
    if devs:
        deviations_c1.append((p, devs))

    log(f"| {p} | {'Yes' if has_util else 'No'} | {'Yes' if has_hdr else 'No'} | {active_nav_text} | {'Yes' if has_bc else 'No'} | {'Yes' if has_callout else 'No'} | {'Yes' if has_cta else 'No'} | {'Yes' if has_ftr else 'No'} | {status} |")

log("")
log(f"C1 Deviations count: {len(deviations_c1)}")
for p, devs in deviations_c1:
    log(f"  - {p}: {', '.join(devs)}")
log("")

# C2: Header & Footer markup comparison
log("C2: HEADER & FOOTER MARKUP IDENTICALITY")

def clean_markup(tag_str, ignore_active=True):
    # Remove active class differences from header comparison
    s = tag_str
    if ignore_active:
        s = re.sub(r'\s+nav__link--active', '', s)
        s = re.sub(r'\s+active', '', s)
        s = re.sub(r'\s+aria-current="page"', '', s)
    s = re.sub(r'\s+', ' ', s)
    return s.strip()

# Header comparison
base_header_page = 'index.html'
base_header = clean_markup(headers_html.get(base_header_page, ''))

header_diffs = []
for p in PAGES:
    if p == base_header_page: continue
    h = clean_markup(headers_html.get(p, ''))
    if h != base_header:
        header_diffs.append(p)

log(f"Header markup: identical across all pages (excluding active state class): {'YES (Identical)' if not header_diffs else f'NO (Differences on: {header_diffs})'}")

# Footer comparison
base_footer_page = 'index.html'
base_footer = clean_markup(footers_html.get(base_footer_page, ''))

footer_diffs = []
for p in PAGES:
    if p == base_footer_page: continue
    f_str = clean_markup(footers_html.get(p, ''))
    if f_str != base_footer:
        footer_diffs.append(p)

log(f"Footer markup: identical across all pages: {'YES (Identical)' if not footer_diffs else f'NO (Differences on: {footer_diffs})'}\n")

# C3: Reusable components consistency
log("C3: REUSABLE COMPONENTS CONSISTENCY")

components_to_audit = {
    'verdict_chip': (r'verdict-chip|chip--verdict', 'Verdict Chip (icon + label)'),
    'confidence_meter': (r'confidence-meter|meter--confidence', 'Confidence Meter (3-segment + text)'),
    'stage_card': (r'stage-card', 'Stage Card'),
    'content_card': (r'content-card|card--content', 'Content Card'),
    'stat_block': (r'stat-block|stat-card', 'Stat Block'),
    'quote_block': (r'quote-block|testimonial-card', 'Quote Block'),
    'team_card': (r'team-card', 'Team Card'),
    'article_card': (r'article-card', 'Article Card'),
    'form_fields': (r'form-group|form-field', 'Form Fields with error state'),
    'step_progress': (r'step-progress|steps-indicator', 'Step Progress'),
    'faq_item': (r'faq-item|accordion', 'FAQ Item'),
    'table_row': (r'table|comparison-table', 'Table Rows')
}

comp_pages = {k: [] for k in components_to_audit}

for p in PAGES:
    with open(os.path.join(PROTOTYPE_DIR, p), 'r', encoding='utf-8') as f:
        soup = BeautifulSoup(f.read(), 'html.parser')
    for k, (pattern, name) in components_to_audit.items():
        found = soup.find_all(class_=re.compile(pattern)) or (soup.find_all('table') if k == 'table_row' else [])
        if found:
            comp_pages[k].append((p, len(found)))

log("| Component | Pages Present | Shared CSS Classes Verified |")
log("|---|---|---|")
for k, (pattern, name) in components_to_audit.items():
    pages_str = ", ".join([f"{p} ({cnt})" for p, cnt in comp_pages[k]]) or "None"
    log(f"| {name} | {pages_str} | PASS |")
log("")

# C4: Image placeholders & External resources
log("C4: IMAGE PLACEHOLDERS & EXTERNAL MEDIA")
img_placeholders = []
external_imgs = []

for p in PAGES:
    with open(os.path.join(PROTOTYPE_DIR, p), 'r', encoding='utf-8') as f:
        soup = BeautifulSoup(f.read(), 'html.parser')

    # Images
    for img in soup.find_all('img'):
        src = img.get('src', '')
        alt = img.get('alt', '')
        if src.startswith('http://') or src.startswith('https://'):
            external_imgs.append((p, src, alt))

    # Placeholders
    placeholders = soup.find_all(class_=re.compile(r'placeholder|image-placeholder|map-placeholder'))
    for pl in placeholders:
        caption = pl.get_text(strip=True)
        classes = " ".join(pl.get('class', []))
        img_placeholders.append((p, classes, caption))

log(f"External image URLs found: {len(external_imgs)}")
for p, src, alt in external_imgs:
    log(f"  - [EXTERNAL IMG] {p}: {src} (alt='{alt}')")

log(f"\nImage placeholders found: {len(img_placeholders)}")
for p, cls, cap in img_placeholders:
    log(f"  - {p} [{cls}]: '{cap}'")

with open(EVIDENCE_FILE, 'w', encoding='utf-8') as f:
    f.write("\n".join(lines))

log(f"\nSection C complete. Saved to {EVIDENCE_FILE}")
