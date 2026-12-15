import sys
from PIL import Image

src, dst = sys.argv[1], sys.argv[2]
x1, y1, x2, y2 = [int(v) for v in sys.argv[3:7]]
scale = float(sys.argv[7]) if len(sys.argv) > 7 else 3.0
im = Image.open(src)
print("orig", im.size)
box = (x1, y1, x2, y2)
c = im.crop(box)
c = c.resize((int(c.width * scale), int(c.height * scale)), Image.LANCZOS)
c.save(dst)
print("saved", dst, c.size)
