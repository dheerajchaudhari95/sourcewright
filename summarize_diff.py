import re

with open(r'd:\DPM\extract\COPY_DIFF.md', 'r', encoding='utf-8') as f:
    text = f.read()

# Extract per-page counts from COPY_DIFF.md
matches = re.findall(r'## Page (\d+): `([^`]+)`.*?- \*\*Total authored items checked\*\*: (\d+)\s+- \*\*Missing / Discrepant items count\*\*: (\d+)', text, re.DOTALL)

print("Page | File | Total Items | Missing Before")
print("-" * 55)
total_before = 0
for m in matches:
    page_num, fname, total_items, missing_count = m
    total_before += int(missing_count)
    print(f"{page_num:>4} | {fname:30} | {total_items:>11} | {missing_count:>14}")

print("-" * 55)
print(f"Total missing before: {total_before}")
