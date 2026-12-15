import sys
try:
    import fitz
except Exception as e:
    print("NO_FITZ", e)
    sys.exit(1)

pdf = sys.argv[1]
outdir = sys.argv[2]
page_no = int(sys.argv[3])
doc = fitz.open(pdf)
print("pages", doc.page_count)
page = doc[page_no - 1]
print("page size", page.rect)
pix = page.get_pixmap(dpi=220)
path = f"{outdir}/p{page_no}.png"
pix.save(path)
print("saved", path, pix.width, pix.height)
txt = page.get_text()
print("--- text layer len", len(txt))
print(txt[:800])
