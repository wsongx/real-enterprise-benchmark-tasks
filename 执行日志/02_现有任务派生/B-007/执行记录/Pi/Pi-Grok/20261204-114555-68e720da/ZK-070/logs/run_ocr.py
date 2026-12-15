from paddleocr import PaddleOCR
import os

base = r"D:\project\benchmark测试\执行\Pi\Pi-Grok\20261204-114555-68e720da\ZK-070\logs"
ocr = PaddleOCR(lang='ch')
files = ['reject-contract.jpg','pause-page.jpg','countersign-contract.jpg','production-notice.jpg','ref-withdraw-ui.jpg']
out_path = os.path.join(base, 'ocr-results.txt')
with open(out_path, 'w', encoding='utf-8') as out:
    for f in files:
        path = os.path.join(base, f)
        out.write(f"===== {f} =====\n")
        try:
            result = ocr.ocr(path)
        except Exception as e:
            # newer API
            try:
                result = ocr.predict(path)
                out.write(str(result)[:5000] + "\n\n")
                continue
            except Exception as e2:
                out.write(f"ERROR: {e} | {e2}\n\n")
                continue
        if not result:
            out.write("(empty)\n\n")
            continue
        # handle different result shapes
        lines = result[0] if isinstance(result, list) else result
        if hasattr(lines, 'get'):
            out.write(str(lines)[:5000] + "\n\n")
            continue
        if not lines:
            out.write("(no text)\n\n")
            continue
        for line in lines:
            try:
                txt = line[1][0]
                conf = line[1][1]
                out.write(f"{txt}\t({conf:.2f})\n")
            except Exception:
                out.write(str(line) + "\n")
        out.write("\n")
print("wrote", out_path)