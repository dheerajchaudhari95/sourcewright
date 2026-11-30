import os
import sys

root_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
scan_dirs = [os.path.join(root_dir, d) for d in ("web", "content", "docs", "tools", "server") if os.path.exists(os.path.join(root_dir, d))]

found_dash = False
for sdir in scan_dirs:
    for dirpath, dirnames, filenames in os.walk(sdir):
        dirnames[:] = [d for d in dirnames if d not in ("node_modules", ".git", "__pycache__")]
        for fname in filenames:
            if fname.endswith(('.html', '.js', '.css', '.md', '.txt')):
                fpath = os.path.join(dirpath, fname)
                with open(fpath, 'r', encoding='utf-8', errors='ignore') as f:
                    content = f.read()
                    if '\u2014' in content or '&mdash;' in content:
                        print(f'Found em dash in {fpath}')
                        found_dash = True

if not found_dash:
    print("Zero em dashes found!")
sys.exit(1 if found_dash else 0)
