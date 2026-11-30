import os
from bs4 import BeautifulSoup

PROTOTYPE_DIR = r"d:\DPM\sourcewright-prototype"
pages = ['privacy.html', 'diagnostic-intake.html', 'contact.html', 'quick-fit-check.html', 'insight-article.html']

for p in pages:
    fpath = os.path.join(PROTOTYPE_DIR, p)
    with open(fpath, 'r', encoding='utf-8') as f:
        soup = BeautifulSoup(f.read(), 'html.parser')
    print(f"\n================ {p} ================")
    # Look for grid-12, grid-2, or column structures
    for sec in soup.find_all('section'):
        grids = sec.find_all(class_=lambda x: x and ('grid' in x or 'row' in x))
        for g in grids:
            print("Grid class:", g.get('class'))
            for child in g.find_all(recursive=False):
                print("  Child style:", child.get('style'), "class:", child.get('class'))
