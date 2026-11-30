import os

forbidden = ['Aditi Rao', 'Capability, Cost, Control', '3 assumptions', '>30% growth']
root_dir = r"d:\DPM"

found_any = False
for dirpath, dirnames, filenames in os.walk(root_dir):
    if any(x in dirpath for x in ['node_modules', '.git', '__pycache__']):
        continue
    for fname in filenames:
        if fname.endswith(('.html', '.js', '.css', '.md', '.py', '.txt', '.json')):
            fpath = os.path.join(dirpath, fname)
            # Skip this script and search_forbidden.py
            if fname in ['search_forbidden.py']:
                continue
            try:
                with open(fpath, 'r', encoding='utf-8', errors='ignore') as f:
                    content = f.read()
                    for term in forbidden:
                        if term.lower() in content.lower():
                            print(f'Found "{term}" in {fpath}')
                            found_any = True
            except Exception as e:
                pass

if not found_any:
    print("Zero forbidden terms found across all files!")
