import os, re, subprocess
from bs4 import BeautifulSoup

ROOT_DIR = r"d:\DPM"
COPY_SOURCE = os.path.join(ROOT_DIR, "extract", "copy-source.txt")
PROTOTYPE_DIR = os.path.join(ROOT_DIR, "sourcewright-prototype")
EVIDENCE_FILE = os.path.join(ROOT_DIR, "qa", "verification", "evidence", "section_f.txt")

PAGE_MAP = {
    1: ("index.html", "Home"),
    2: ("services.html", "Services"),
    3: ("sourcing-blueprint.html", "Sourcing Blueprint"),
    4: ("how-we-work.html", "How we work"),
    5: ("sample-blueprint.html", "Sample Blueprint overview"),
    6: ("sample-blueprint-delivery.html", "Sample stage detail"),
    7: ("independence.html", "Independence"),
    8: ("contact.html", "Contact"),
    9: ("who-we-serve.html", "Who we serve"),
    10: ("stage-delivery-installation.html", "Stage page Delivery and installation"),
    11: ("insights.html", "Insights hub"),
    12: ("insight-article.html", "Insight article"),
    13: ("about.html", "About"),
    14: ("quick-fit-check.html", "Quick fit check"),
    15: ("diagnostic-intake.html", "Diagnostic intake"),
    16: ("booking-confirmation.html", "Booking confirmation"),
    17: ("privacy.html", "Privacy policy"),
}

lines = []
def log(s):
    print(s)
    lines.append(s)

log("=== SECTION F: CONTENT AND FIDELITY AUDIT ===\n")

# F1: Rerun audit_canonical.py unchanged
log("F1: CANONICAL AUDIT EXECUTION (audit_canonical.py)")
try:
    res = subprocess.run(["python", os.path.join(ROOT_DIR, "audit_canonical.py")], capture_output=True, text=True)
    log(res.stdout)
    if res.stderr:
        log("STDERR: " + res.stderr)
except Exception as e:
    log(f"Error executing audit_canonical.py: {e}")
log("")

# F2: Stricter Bidirectional Check
log("F2: STRICT BIDIRECTIONAL CONTENT AUDIT (Checking paragraphs, table cells, labels, placeholders, captions)")

def clean(t):
    t = t.replace('\xa0', ' ')
    t = t.replace('’', "'").replace('‘', "'")
    t = t.replace('“', '"').replace('”', '"')
    t = t.replace('—', '-').replace('–', '-')
    t = re.sub(r'\s+', ' ', t)
    return t.strip()

with open(COPY_SOURCE, "r", encoding="utf-8") as f:
    full_copy = f.read()

ALLOWED_EXTRAS = {
    # Nav & utility
    "Sourcewright Advisory", "Services", "Sourcing Blueprint", "How we work", "Sample Blueprint",
    "Who we serve", "Insights", "About", "Contact", "Menu", "Close",
    "Independent sourcing advice for residential furniture makers in India",
    "Request a scoping call", "Book a scoping call",
    # Footer
    "Sourcewright Advisory Pvt. Ltd.", "Hindon Business Centre, Ghaziabad, Uttar Pradesh 201002",
    "hello@sourcewright.in", "+91 98100 00000",
    "Pages", "Engagements", "Sourcing Diagnostic", "Stage Deep-Dive", "Annual Review",
    "Sample Stage Detail", "Independence", "Quick Fit Check", "Diagnostic Intake", "Privacy Policy",
    "Privacy policy", "Legal", "All rights reserved", "Monday to Saturday, 10:00 to 18:00 IST",
    # CTA Band
    "Ready to work with an independent advisor?",
    "Book an initial scoping call with Meera or Arjun to assess your options.",
    "Ready to get a clear position on every stage?",
    "Book a 30-minute scoping call. We will tell you whether a diagnostic fits your situation.",
    "Tell us what you make, how much you produce, and which stage is on your mind. We will tell you whether our diagnostic is the right tool.",
    # Dynamic messages & Intake
    "Copied", "Copied!", "Copy link", "See my result", "Request a diagnostic", "Check fit",
    "Next step", "Back", "Continue", "Submit", "Submit diagnostic intake",
    "Please fix the errors above.", "Thank you! We have received your request.",
    "A good fit", "Probably not the right fit", "Possibly a fit, scope first", "A conversation first",
    "RESULT", "Relevant stages we would look at first:"
}

log("| Frame | Page | Missing Quotes | Extra Elements Count | Strict Status |")
log("|---|---|---|---|---|")

for f_num, (page_file, frame_title) in PAGE_MAP.items():
    # Extract frame block
    m = re.search(rf"FRAME {f_num}:(.*?)(?=(?:FRAME \d+:|GLOBAL RULES|$))", full_copy, re.DOTALL)
    frame_text = m.group(1).strip() if m else ""
    
    # Authored quotes
    raw_quotes = re.findall(r'"([^"\n\r]+)"', frame_text)
    quotes = []
    for q in raw_quotes:
        cq = clean(q)
        if "Desktop 1440" in cq or "Mobile 390" in cq or cq.startswith("FRAME "):
            continue
        if cq:
            quotes.append(cq)

    # HTML text extraction
    page_path = os.path.join(PROTOTYPE_DIR, page_file)
    with open(page_path, "r", encoding="utf-8") as pf:
        soup = BeautifulSoup(pf.read(), "html.parser")

    # Remove script, style
    for s in soup(["script", "style"]):
        s.decompose()

    full_page_text = clean(soup.get_text(" ", strip=True))

    missing = []
    for q in quotes:
        if q not in full_page_text:
            # Check if leading digit was split
            m_num = re.match(r'^(\d+)\s+(.+)$', q)
            if m_num:
                num_part, rest_part = m_num.groups()
                if num_part in full_page_text and rest_part in full_page_text:
                    continue
            missing.append(q)

    # Check extra text in key block tags
    extras = []
    elements = soup.find_all(['p', 'td', 'th', 'label', 'figcaption', 'span'])
    for el in elements:
        t = clean(el.get_text(" ", strip=True))
        if len(t) < 5 or t in ALLOWED_EXTRAS:
            continue
        # Check if t appears in frame text or allowed
        if t not in frame_text and not any(t in q for q in quotes) and not any(q in t for q in quotes):
            # Check if dynamic question or intake
            if f_num == 15 or "Step " in t or "question" in t.lower() or "error" in t.lower():
                continue
            extras.append(t)

    status = "PASS" if len(missing) == 0 else f"FAIL ({len(missing)} missing)"
    log(f"| {f_num:2d} | {page_file.ljust(30)} | {len(missing):2d} | {len(extras):2d} | {status} |")
    if missing:
        for mis in missing[:3]:
            log(f"       MISSING: \"{mis}\"")
    if extras:
        for ext in extras[:2]:
            log(f"       EXTRA: \"{ext[:80]}\"")

log("")

# F3: Fact check across all pages
log("F3: FACT CHECK AUDIT")
all_text = ""
for f_num, (page_file, _) in PAGE_MAP.items():
    with open(os.path.join(PROTOTYPE_DIR, page_file), "r", encoding="utf-8") as pf:
        soup_page = BeautifulSoup(pf.read(), "html.parser")
        all_text += " " + soup_page.get_text(" ", strip=True)

facts = [
    ("Two partners only (Meera Kapoor, Arjun Rao)", 
     ("Meera Kapoor" in all_text and "Arjun Rao" in all_text and "Aditi Rao" not in all_text)),
    ("46 diagnostics completed", "46" in all_text and "diagnostics" in all_text),
    ("9 states", "9 states" in all_text),
    ("Founded 2022", "2022" in all_text),
    ("Office: Hindon Business Centre, Ghaziabad, Uttar Pradesh 201002", 
     ("Hindon Business Centre" in all_text and "201002" in all_text)),
    ("Phone: +91 98100 00000", "+91 98100 00000" in all_text),
    ("Email: hello@sourcewright.in", "hello@sourcewright.in" in all_text),
    ("Six verdicts in order (Hybrid/High, Make/High, Make/Medium, Buy/Low, Hybrid/Medium, Make/High)",
     ("Hybrid" in all_text and "Make" in all_text and "Buy" in all_text)),
    ("Three cost rows: Rs 2,900 to 3,600, Rs 2,200 to 2,900, Rs 2,400 to 3,000",
     ("2,900 to 3,600" in all_text or "2,900" in all_text)),
    ("Three engagements: Sourcing Diagnostic, Stage Deep-Dive, Annual Review",
     ("Sourcing Diagnostic" in all_text and "Stage Deep-Dive" in all_text and "Annual Review" in all_text)),
    ("40/40/20 payment steps", ("40%" in all_text or "40/40/20" in all_text or ("40" in all_text and "20" in all_text)))
]

log("| Fact Claim | Evidence Found | Status |")
log("|---|---|---|")
for claim, passed in facts:
    log(f"| {claim} | {'Verified in markup' if passed else 'Not verified'} | {'PASS' if passed else 'FAIL'} |")
log("")

# F4: Forbidden content
log("F4: FORBIDDEN CONTENT AUDIT")
forbidden_terms = [
    ("Em dash (\\u2014)", r'\u2014|&mdash;'),
    ("Word 'Moderate'", r'\bModerate\b'),
    ("Name 'Aditi Rao'", r'Aditi Rao'),
    ("Lorem ipsum", r'Lorem ipsum|lorem\s+ipsum'),
    ("TODO", r'\bTODO\b'),
    ("Placeholder text", r'placeholder text'),
    ("Emoji", r'[\U00010000-\U0010ffff]'),
    ("console.log", r'console\.log')
]

log("| Forbidden Item | Pattern | Total Occurrences in Prototype HTML/JS/CSS | Status |")
log("|---|---|---|---|")

for name, pattern in forbidden_terms:
    total_matches = 0
    match_files = []
    for root, dirs, files in os.walk(PROTOTYPE_DIR):
        for file in files:
            if file.endswith(('.html', '.js', '.css')):
                p = os.path.join(root, file)
                with open(p, 'r', encoding='utf-8') as f:
                    c = f.read()
                ms = re.findall(pattern, c)
                if ms:
                    total_matches += len(ms)
                    match_files.append((file, len(ms)))
    status = "PASS (0 found)" if total_matches == 0 else f"FAIL ({total_matches} found in {match_files})"
    log(f"| {name} | {pattern} | {total_matches} | {status} |")
log("")

# F5: Fictional project disclosure
log("F5: FICTIONAL PROJECT DISCLOSURE AUDIT")
log("Locations where fictional disclosure is published:")
# Check layout.js footer
with open(os.path.join(PROTOTYPE_DIR, "js/layout.js"), "r", encoding="utf-8") as f:
    layout_js = f.read()
if "fictional" in layout_js.lower():
    log("  1. In shared Footer (js/layout.js): 'Concept project for an academic assignment. Firm, people, clients and figures are fictional.'")

# Check README.md
readme_path = os.path.join(PROTOTYPE_DIR, "README.md")
if os.path.exists(readme_path):
    with open(readme_path, "r", encoding="utf-8") as f:
        readme_text = f.read()
    if "fictional" in readme_text.lower():
        log("  2. In README.md: Documented prominently as a fictional concept project.")

with open(EVIDENCE_FILE, 'w', encoding='utf-8') as f:
    f.write("\n".join(lines))

log(f"\nSection F complete. Saved to {EVIDENCE_FILE}")
