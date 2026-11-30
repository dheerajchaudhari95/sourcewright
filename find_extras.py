import os
import re
from bs4 import BeautifulSoup

ROOT_DIR = r"d:\DPM"
COPY_SOURCE = os.path.join(ROOT_DIR, "extract", "copy-source.txt")
PROTOTYPE_DIR = os.path.join(ROOT_DIR, "sourcewright-prototype")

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

def clean_text(text):
    text = text.replace('\xa0', ' ')
    text = text.replace('’', "'").replace('‘', "'")
    text = text.replace('“', '"').replace('”', '"')
    text = text.replace(' - ', '-').replace('–', '-')
    text = re.sub(r'\s+', ' ', text)
    return text.strip()

def get_frame_text(frame_num, raw_text):
    pattern = rf"FRAME {frame_num}:(.*?)(?=(?:FRAME \d+:|GLOBAL RULES|$))"
    match = re.search(pattern, raw_text, re.DOTALL)
    return match.group(1).strip() if match else ""

with open(COPY_SOURCE, "r", encoding="utf-8") as f:
    full_copy = f.read()

# Common texts to ignore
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
    # Interactive / dynamic messages
    "Copied", "Copied!", "Copy link", "See my result", "Request a diagnostic", "Check fit",
    "Next step", "Back", "Continue", "Submit", "Submit diagnostic intake",
    "Please fix the errors above.", "Thank you! We have received your request.",
    "A good fit", "Probably not the right fit", "Possibly a fit, scope first", "A conversation first",
    "RESULT", "Relevant stages we would look at first:"
}

for frame_num in range(1, 18):
    html_file, page_title = PAGE_MAP[frame_num]
    frame_text = clean_text(get_frame_text(frame_num, full_copy))
    
    html_path = os.path.join(PROTOTYPE_DIR, html_file)
    with open(html_path, "r", encoding="utf-8") as f:
        soup = BeautifulSoup(f.read(), "html.parser")
    
    # Ignore mount divs for header, utility, footer
    for m in soup.find_all(id=re.compile(r'(utility-bar|header|footer)-mount')):
        m.decompose()
    # Ignore CTA band
    for cta in soup.find_all(class_=re.compile(r'cta-band')):
        cta.decompose()
    # Ignore scripts/styles
    for s in soup(["script", "style"]):
        s.decompose()
        
    # Find all h1-h4, buttons, li
    elements = soup.find_all(['h1', 'h2', 'h3', 'h4', 'button', 'li'])
    
    extras = []
    for el in elements:
        # If in intake form pane 1, 2, 4, 5, 6, ignore
        if frame_num == 15:
            pane = el.find_parent(id=re.compile(r'pane-[12456]'))
            if pane:
                continue
            # Also step progress list items in intake
            if el.find_parent(class_='step-progress'):
                continue
        
        txt = clean_text(el.get_text(" ", strip=True))
        if not txt:
            continue
        if txt in SHARED_IGNORE:
            continue
            
        # Check if txt appears in frame_text
        # We can also check if any significant substring is in frame_text
        if txt.lower() not in frame_text.lower():
            # Check with relaxed punctuation
            txt_simple = re.sub(r'[^\w\s]', '', txt).lower()
            frame_simple = re.sub(r'[^\w\s]', '', frame_text).lower()
            if txt_simple not in frame_simple:
                extras.append((el.name, txt))
                
    print(f"Frame {frame_num:2d} ({html_file:30}): {len(extras)} extras found")
    for tag, t in extras[:10]:
        print(f"   [{tag}] {t}")
    if len(extras) > 10:
        print(f"   ... and {len(extras)-10} more")
