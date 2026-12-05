import os
import re
import sys
import urllib.request
from bs4 import BeautifulSoup

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SERVER_DIR = os.path.join(ROOT_DIR, "server")
COPY_SOURCE = os.path.join(ROOT_DIR, "content", "copy-source.txt")

PAGE_MAP = {
    1: ("/", "Home"),
    2: ("/services/", "Services"),
    3: ("/sourcing-blueprint/", "Sourcing Blueprint"),
    4: ("/how-we-work/", "How we work"),
    5: ("/sample-blueprint/", "Sample Blueprint overview"),
    6: ("/sample-blueprint/document/", "Sample Blueprint document"),
    7: ("/independence/", "Independence"),
    8: ("/contact/", "Contact"),
    9: ("/who-we-serve/", "Who we serve"),
    10: ("/stages/delivery-and-installation/", "Stage page Delivery and installation"),
    11: ("/insights/", "Insights hub"),
    12: ("/insights/the-60-km-question/", "Insight article"),
    13: ("/about/", "About"),
    14: ("/quick-fit-check/", "Quick fit check"),
    15: ("/diagnostic-intake/", "Diagnostic intake"),
    16: ("/booking-confirmation/", "Booking confirmation"),
    17: ("/privacy/", "Privacy policy"),
}

IGNORE_PROMPT_STRINGS = {
    "Home - Desktop 1440", "Services - Desktop 1440", "Sourcing Blueprint - Desktop 1440",
    "How we work - Desktop 1440", "Sample Blueprint Overview - Desktop 1440",
    "Sample Blueprint Stage Detail - Desktop 1440", "Independence - Desktop 1440",
    "Contact - Desktop 1440", "Who we serve - Desktop 1440",
    "Stage page Delivery and installation - Desktop 1440", "Insights hub - Desktop 1440",
    "Insight article - Desktop 1440", "About - Desktop 1440", "Quick fit check - Desktop 1440",
    "Diagnostic intake - Desktop 1440", "Booking confirmation - Desktop 1440",
    "Legal template - Desktop 1440",
    "Home \u2014 Desktop 1440", "Services \u2014 Desktop 1440", "Sourcing Blueprint \u2014 Desktop 1440",
    "How we work \u2014 Desktop 1440", "Sample Blueprint Overview \u2014 Desktop 1440",
    "Sample Blueprint Stage Detail \u2014 Desktop 1440", "Independence \u2014 Desktop 1440",
    "Contact \u2014 Desktop 1440", "Who we serve \u2014 Desktop 1440",
    "Stage page Delivery and installation \u2014 Desktop 1440", "Insights hub \u2014 Desktop 1440",
    "Insight article \u2014 Desktop 1440", "About \u2014 Desktop 1440", "Quick fit check \u2014 Desktop 1440",
    "Diagnostic intake \u2014 Desktop 1440", "Booking confirmation \u2014 Desktop 1440",
    "Legal template \u2014 Desktop 1440",
    "1 Foundations", "2 Components", "3 Components", "4 Wave 1 Desktop", "5 Wave 2 Desktop", "6 Wave 3 Desktop and Mobile",
    "most-common", "Step 3 active"
}

# Permitted shared elements and dynamic UI states to ignore in reverse check
SHARED_IGNORE = {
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
    # Interactive / dynamic validation and result messages
    "Copied", "Copied!", "Copy link", "See my result", "Request a diagnostic", "Check fit",
    "Next step", "Back", "Continue", "Submit", "Submit diagnostic intake",
    "Please fix the errors above.", "Thank you! We have received your request.",
    "A good fit", "Probably not the right fit", "Possibly a fit, scope first", "A conversation first",
    "RESULT", "Relevant stages we would look at first:"
}


def clean_text(text):
    text = text.replace('\xa0', ' ')
    text = text.replace('\u2019', "'").replace('\u2018', "'")
    text = text.replace('\u201c', '"').replace('\u201d', '"')
    text = text.replace('\u2014', '-').replace('\u2013', '-')
    text = re.sub(r'\s+', ' ', text)
    return text.strip()


def get_frame_text(frame_num, raw_text):
    pattern = rf"FRAME {frame_num}:(.*?)(?=(?:FRAME \d+:|GLOBAL RULES|$))"
    match = re.search(pattern, raw_text, re.DOTALL)
    if not match:
        return ""
    return match.group(1).strip()


def extract_canonical_items(frame_text):
    raw_quotes = re.findall(r'"([^"\n\r]+)"', frame_text)
    items = []
    for q in raw_quotes:
        cleaned = clean_text(q)
        if "Desktop 1440" in cleaned or "Mobile 390" in cleaned:
            continue
        if cleaned and cleaned not in IGNORE_PROMPT_STRINGS:
            if not any(cleaned.startswith(p) for p in ["FRAME ", "Desktop ", "Mobile "]):
                items.append(cleaned)
    return items


def build_fetcher(base_url=None):
    if base_url:
        base = base_url.rstrip("/")

        def fetch_http(route):
            with urllib.request.urlopen(f"{base}{route}", timeout=10) as resp:
                return resp.read().decode("utf-8")

        return fetch_http

    if SERVER_DIR not in sys.path:
        sys.path.insert(0, SERVER_DIR)
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings.dev")
    import django
    django.setup()
    from django.test import Client

    client = Client()

    def fetch_django(route):
        resp = client.get(route)
        if resp.status_code != 200:
            raise RuntimeError(f"GET {route} returned HTTP {resp.status_code}")
        return resp.content.decode("utf-8")

    return fetch_django


def run_audit(base_url=None):
    with open(COPY_SOURCE, "r", encoding="utf-8") as f:
        full_copy = f.read()

    fetch_page = build_fetcher(base_url)
    total_pages = len(PAGE_MAP)
    passed_pages = 0

    print("=" * 80)
    print("SOURCEWRIGHT ADVISORY - BIDIRECTIONAL CANONICAL AUDIT")
    print("Authority: content/copy-source.txt")
    print("Criteria: Zero Missing Items AND Zero Extra Items (h1-h4, button, li)")
    print("=" * 80)

    for frame_num in range(1, 18):
        route, page_title = PAGE_MAP[frame_num]
        frame_raw = get_frame_text(frame_num, full_copy)
        frame_text = clean_text(frame_raw)
        items = extract_canonical_items(frame_raw)

        html_content = fetch_page(route)
        soup = BeautifulSoup(html_content, "html.parser")

        for s in soup(["script", "style"]):
            s.extract()

        attr_texts = []
        for tag in soup.find_all(True):
            for attr in ['placeholder', 'alt', 'value', 'aria-label']:
                if tag.has_attr(attr) and tag[attr]:
                    attr_texts.append(str(tag[attr]))

        raw_page_text = soup.get_text(" ", strip=True) + " " + " ".join(attr_texts)
        norm_page_text = clean_text(raw_page_text)

        found = []
        missing = []

        for item in items:
            if item in norm_page_text or item.lower() in norm_page_text.lower():
                found.append(item)
            else:
                num_match = re.match(r'^(\d+)\s+(.+)$', item)
                matched = False
                if num_match:
                    num, rest = num_match.groups()
                    if num in norm_page_text and (rest.lower() in norm_page_text.lower() or re.sub(r'[^\w\s]', '', rest).lower() in re.sub(r'[^\w\s]', '', norm_page_text).lower()):
                        found.append(item)
                        matched = True
                if not matched:
                    item_simple = re.sub(r'\s+', ' ', re.sub(r'[^\w\s]', '', item).lower()).strip()
                    page_simple = re.sub(r'\s+', ' ', re.sub(r'[^\w\s]', '', norm_page_text).lower()).strip()
                    if item_simple in page_simple:
                        found.append(item)
                    else:
                        missing.append(item)

        rev_soup = BeautifulSoup(html_content, "html.parser")
        for s in rev_soup(["script", "style"]):
            s.extract()
        for m in rev_soup.find_all(id=re.compile(r'(utility-bar|header|footer)-mount')):
            m.decompose()
        for cta in rev_soup.find_all(class_=re.compile(r'cta-band')):
            cta.decompose()
        for bar in rev_soup.find_all(class_=re.compile(r'mobile-sticky-bar')):
            bar.decompose()

        rev_elements = rev_soup.find_all(['h1', 'h2', 'h3', 'h4', 'button', 'li'])
        extras = []

        for el in rev_elements:
            if frame_num == 15:
                if el.find_parent(id=re.compile(r'pane-[12456]')):
                    continue
                if el.find_parent(class_='step-progress'):
                    continue

            txt = clean_text(el.get_text(" ", strip=True))
            if not txt:
                continue
            if txt in SHARED_IGNORE:
                continue

            txt_lower = txt.lower()
            frame_lower = frame_text.lower()
            if txt_lower not in frame_lower:
                txt_simple = re.sub(r'\s+', ' ', re.sub(r'[^\w\s]', '', txt).lower()).strip()
                frame_simple = re.sub(r'\s+', ' ', re.sub(r'[^\w\s]', '', frame_text).lower()).strip()
                if txt_simple not in frame_simple:
                    extras.append(f"<{el.name}> {txt}")

        status = "PASS" if (len(missing) == 0 and len(extras) == 0) else "FAIL"
        if status == "PASS":
            passed_pages += 1

        print(f"[{status}] Frame {frame_num:2d} | {route:34} | Found: {len(found):2d} | Missing: {len(missing):2d} | Extras: {len(extras):2d}")
        if missing:
            for m in missing:
                print(f"       MISSING: {m}")
        if extras:
            for ex in extras:
                print(f"       EXTRA:   {ex}")

    print("=" * 80)
    print(f"BIDIRECTIONAL AUDIT SUMMARY: {passed_pages}/{total_pages} pages passed.")
    print("=" * 80)
    return passed_pages == total_pages


if __name__ == "__main__":
    arg_url = os.environ.get("AUDIT_BASE_URL")
    if len(sys.argv) > 2 and sys.argv[1] == "--base-url":
        arg_url = sys.argv[2]
    success = run_audit(arg_url)
    sys.exit(0 if success else 1)
