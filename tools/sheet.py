"""Contact sheet of build/preview PNGs: python3 tools/sheet.py OUT [first] [last] [cols]"""
import sys, glob, re
from PIL import Image
out = sys.argv[1]
first = int(sys.argv[2]) if len(sys.argv) > 2 else 1
last = int(sys.argv[3]) if len(sys.argv) > 3 else 999
cols = int(sys.argv[4]) if len(sys.argv) > 4 else 2
fs = sorted(glob.glob('/home/user/Levisjeans/build/preview/s-*.png'), key=lambda f: int(re.findall(r'(\d+)\.png', f)[0]))
fs = [f for f in fs if first <= int(re.findall(r'(\d+)\.png', f)[0]) <= last]
ims = [Image.open(f) for f in fs]
w, h = ims[0].size
rows = (len(ims) + cols - 1) // cols
sheet = Image.new('RGB', (w * cols + 8 * (cols - 1), h * rows + 8 * (rows - 1)), (255, 255, 255))
for i, im in enumerate(ims):
    sheet.paste(im, ((i % cols) * (w + 8), (i // cols) * (h + 8)))
sheet.save(out)
print(len(ims))
