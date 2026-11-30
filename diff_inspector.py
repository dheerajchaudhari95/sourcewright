import os
import re
from bs4 import BeautifulSoup

EXTRACT_DIR = r"d:\DPM\extract"
PROTOTYPE_DIR = r"d:\DPM\sourcewright-prototype"

PAGE_MAP = {
    1: ("index.html", "Home - Desktop 1440"),
    2: ("services.html", "Services - Desktop 1440"),
    3: ("sourcing-blueprint.html", "Sourcing Blueprint - Desktop 1440"),
    4: ("how-we-work.html", "How we work - Desktop 1440"),
    5: ("sample-blueprint.html", "Sample Blueprint Overview - Desktop 1440"),
    6: ("sample-blueprint-delivery.html", "Sample Blueprint Stage Detail - Desktop 1440"),
    7: ("independence.html", "Independence - Desktop 1440"),
    8: ("contact.html", "Contact - Desktop 1440"),
    9: ("who-we-serve.html", "Who we serve - Desktop 1440"),
    10: ("stage-delivery-installation.html", "Stage page Delivery and installation - Desktop 1440"),
    11: ("insights.html", "Insights hub - Desktop 1440"),
    12: ("insight-article.html", "Insight article - Desktop 1440"),
    13: ("about.html", "About - Desktop 1440"),
    14: ("quick-fit-check.html", "Quick fit check - Desktop 1440"),
    15: ("diagnostic-intake.html", "Diagnostic intake - Desktop 1440"),
    16: ("booking-confirmation.html", "Booking confirmation - Desktop 1440"),
    17: ("privacy.html", "Legal template - Desktop 1440"),
}

def extract_copy_items(frame_text):
    """Extract quoted strings, section labels, and key copy items from frame text."""
    # Find all double-quoted strings
    quoted = re.findall(r'"([^"\n]+)"', frame_text)
    # Also find H1, H2, Sub, Body statements if not entirely quoted
    return quoted

def compare_page(frame_num):
    html_file, frame_name = PAGE_MAP[frame_num]
    frame_path = os.path.join(EXTRACT_DIR, f"frame_{frame_num}.txt")
    html_path = os.path.join(PROTOTYPE_DIR, html_file)

    with open(frame_path, "r", encoding="utf-8") as f:
        frame_text = f.read()

    with open(html_path, "r", encoding="utf-8") as f:
        html_content = f.read()

    soup = BeautifulSoup(html_content, "html.parser")
    # remove scripts and styles
    for s in soup(["script", "style"]):
        s.extract()
    page_text = soup.get_text(" ", strip=True)

    items = extract_copy_items(frame_text)
    
    missing = []
    found = []
    for item in items:
        # Ignore layout/design directives in quotes like "MOST COMMON", "4 Wave 1 Desktop", etc if they are instructions
        if item in ["4 Wave 1 Desktop", "5 Wave 2 Desktop", "3 Components", "most-common"]:
            continue
        # Clean item
        clean_item = item.strip()
        if not clean_item:
            continue
            
        # check if item exists in html
        if clean_item in page_text or clean_item in html_content:
            found.append(clean_item)
        else:
            missing.append(clean_item)
            
    return {
        "html_file": html_file,
        "frame_name": frame_name,
        "total_items": len(items),
        "found": found,
        "missing": missing,
        "frame_text": frame_text
    }

if __name__ == "__main__":
    for i in range(1, 18):
        res = compare_page(i)
        print(f"Frame {i:2d} ({res['html_file']:30}): {len(res['found'])} found, {len(res['missing'])} missing")
