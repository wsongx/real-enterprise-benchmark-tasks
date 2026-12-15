import fitz, sys, json
src = sys.argv[1]; dst = sys.argv[2]
d = fitz.open(src)
out = []
for i, p in enumerate(d):
    out.append(f"\n\n===== PAGE {i+1}/{len(d)} =====\n" + p.get_text("text"))
open(dst, "w", encoding="utf-8").write("".join(out))
print(json.dumps({"pages": len(d), "chars": sum(len(x) for x in out)}, ensure_ascii=False))
