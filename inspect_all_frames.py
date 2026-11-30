import os
import re

COPY_SOURCE = r"d:\DPM\extract\copy-source.txt"

with open(COPY_SOURCE, "r", encoding="utf-8") as f:
    text = f.read()

frames = re.split(r'FRAME \d+:', text)
print(f"Total frame chunks: {len(frames)-1}")

for i in range(1, 18):
    chunk = frames[i]
    # Remove GLOBAL RULES
    chunk = re.split(r'GLOBAL RULES', chunk)[0]
    print(f"\n================ FRAME {i} ================")
    # Find all quoted strings
    quotes = re.findall(r'"([^"\n\r]+)"', chunk)
    print(f"Quoted count: {len(quotes)}")
    # Find all H1, H2, H3, H4 mentions
    headers = re.findall(r'(H[1-4]|title|Eyebrow|Section [A-Z])[:\s]+"?([^"\n\r]+)"?', chunk)
    for h in headers[:5]:
        print(f"  Header/Section: {h}")
