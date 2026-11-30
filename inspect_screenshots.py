import os
from PIL import Image

qa_dir = r"d:\DPM\sourcewright-prototype\qa"
files = sorted([f for f in os.listdir(qa_dir) if f.endswith('.png')])

print(f"Total screenshots found: {len(files)}")
for f in files:
    img_path = os.path.join(qa_dir, f)
    with Image.open(img_path) as im:
        w, h = im.size
        print(f"{f:45} | Size: {w}x{h} px | {os.path.getsize(img_path)//1024} KB")
