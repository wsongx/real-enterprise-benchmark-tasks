import sys, fitz
src = sys.argv[1]
dst = sys.argv[2]
doc = fitz.open(src)
out = []
for i, page in enumerate(doc):
    out.append("=== PAGE %d ===" % (i + 1))
    out.append(page.get_text("text"))
text = "\n".join(out)
with open(dst, "w", encoding="utf-8") as f:
    f.write(text)
print("pages=%d chars=%d" % (len(doc), len(text)))
