import os
import re
from bs4 import BeautifulSoup

PROTOTYPE_DIR = r"d:\DPM\sourcewright-prototype"

for fname in sorted(os.listdir(PROTOTYPE_DIR)):
    if not fname.endswith('.html'):
        continue
    fpath = os.path.join(PROTOTYPE_DIR, fname)
    with open(fpath, 'r', encoding='utf-8') as f:
        html = f.read()
    soup = BeautifulSoup(html, 'html.parser')
    
    # Check 1: ol > li with leading number
    for ol in soup.find_all('ol'):
        for li in ol.find_all('li', recursive=False):
            txt = li.get_text(" ", strip=True)
            if re.match(r'^\d+[\.\s]', txt):
                print(f"[{fname}] <ol><li> has leading number: '{txt[:50]}'")

    # Check 2: adjacent numbers or parent-child numbers
    for tag in soup.find_all(True):
        # check if tag has a child badge/numeral followed by text with same numeral
        children = [c for c in tag.children if c.name or (isinstance(c, str) and c.strip())]
        if len(children) >= 2:
            first = children[0]
            second = children[1]
            first_txt = first.get_text(strip=True) if hasattr(first, 'get_text') else str(first).strip()
            second_txt = second.get_text(strip=True) if hasattr(second, 'get_text') else str(second).strip()
            if re.match(r'^\d+$', first_txt) and re.match(r'^\d+[\.\s]', second_txt):
                if second_txt.startswith(first_txt):
                    print(f"[{fname}] Duplicate adjacent numeral: '{first_txt}' followed by '{second_txt[:50]}'")

    # Check 3: regex in raw html for duplicate numbers like "1 1 " or similar
    dups = re.findall(r'(?:<[^>]+>\s*)*(\b[0-9]{1,2}\b)(?:\s*<[^>]+>\s*)+(\b\1\b[^\d])', html)
    for d in dups:
        # filter out false positives
        pass
