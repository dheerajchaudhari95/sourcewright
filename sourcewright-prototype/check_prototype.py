import os, glob, re

proto_dir = r"D:\DPM\sourcewright-prototype"
expected_files = [
    "index.html", "services.html", "sourcing-blueprint.html", "how-we-work.html",
    "sample-blueprint.html", "sample-blueprint-delivery.html", "independence.html",
    "contact.html", "who-we-serve.html", "stage-delivery-installation.html",
    "insights.html", "insight-article.html", "about.html", "quick-fit-check.html",
    "diagnostic-intake.html", "booking-confirmation.html", "privacy.html",
    "css/tokens.css", "css/base.css", "css/components.css",
    "js/layout.js", "js/main.js"
]

print("=== 1. Checking File Completeness ===")
missing = []
for f in expected_files:
    p = os.path.join(proto_dir, f.replace("/", os.sep))
    if not os.path.exists(p):
        missing.append(f)
        print(f"MISSING: {f}")
    else:
        print(f"OK: {f}")

print(f"\nTotal expected: {len(expected_files)}, Missing: {len(missing)}")

print("\n=== 2. Crawling Links ===")
html_files = glob.glob(os.path.join(proto_dir, "*.html"))
broken_links = []
total_links = 0

for hfile in html_files:
    fname = os.path.basename(hfile)
    with open(hfile, "r", encoding="utf-8") as f:
        content = f.read()
    
    hrefs = re.findall(r'href=[\'"]([^\'"]+)[\'"]', content)
    for href in hrefs:
        total_links += 1
        if href.startswith(("http://", "https://", "mailto:", "tel:", "#", "javascript:")):
            continue
        target = href.split("#")[0].split("?")[0]
        if not target:
            continue
        target_path = os.path.join(proto_dir, target.replace("/", os.sep))
        if not os.path.exists(target_path):
            broken_links.append((fname, href, target_path))
            print(f"BROKEN in {fname}: {href} -> {target_path}")

# Check layout.js
with open(os.path.join(proto_dir, "js", "layout.js"), "r", encoding="utf-8") as f:
    layout_content = f.read()
layout_hrefs = re.findall(r'href=[\'"]([^\'"]+)[\'"]', layout_content)
for href in layout_hrefs:
    total_links += 1
    if href.startswith(("http://", "https://", "mailto:", "tel:", "#", "javascript:")):
        continue
    target = href.split("#")[0].split("?")[0]
    if not target:
        continue
    target_path = os.path.join(proto_dir, target.replace("/", os.sep))
    if not os.path.exists(target_path):
        broken_links.append(("layout.js", href, target_path))
        print(f"BROKEN in layout.js: {href} -> {target_path}")

print(f"\nTotal checked links: {total_links}, Broken links: {len(broken_links)}")
