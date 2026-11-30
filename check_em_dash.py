import os

root_dir = r"d:\DPM\sourcewright-prototype"

found_dash = False
for dirpath, dirnames, filenames in os.walk(root_dir):
    for fname in filenames:
        if fname.endswith(('.html', '.js', '.css', '.md')):
            fpath = os.path.join(dirpath, fname)
            with open(fpath, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
                if ' - ' in content or ' - ' in content:
                    print(f'Found em dash in {fpath}')
                    found_dash = True

if not found_dash:
    print("Zero em dashes found in sourcewright-prototype!")
