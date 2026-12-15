from __future__ import annotations

import sys
from pathlib import Path

from PIL import Image


source = Path(sys.argv[1])
target = Path(sys.argv[2])
left, top, right, bottom = map(int, sys.argv[3:7])
with Image.open(source) as image:
    target.parent.mkdir(parents=True, exist_ok=True)
    image.crop((left, top, right, bottom)).save(target)
    print(f"{image.width}x{image.height} -> {target}")
