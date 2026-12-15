import os
os.environ['FLAGS_use_mkldnn'] = '0'
os.environ['PADDLE_PDX_DISABLE_MODEL_SOURCE_CHECK'] = 'True'
from paddleocr import PaddleOCR

base = r"D:\project\benchmark测试\执行\Pi\Pi-Grok\20261204-114555-68e720da\ZK-070\logs"
ocr = PaddleOCR(lang='ch', enable_mkldnn=False)
files = ['reject-contract.jpg','pause-page.jpg','countersign-contract.jpg','production-notice.jpg','ref-withdraw-ui.jpg']
out_path = os.path.join(base, 'ocr-results.txt')
with open(out_path, 'w', encoding='utf-8') as out:
    for f in files:
        path = os.path.join(base, f)
        out.write(f"===== {f} =====\n")
        try:
            result = ocr.predict(path)
            # result is list of OCRResult-like objects
            for item in result:
                if isinstance(item, dict):
                    texts = item.get('rec_texts') or item.get('texts')
                    scores = item.get('rec_scores') or item.get('scores')
                    if texts:
                        for i, t in enumerate(texts):
                            sc = scores[i] if scores and i < len(scores) else None
                            out.write(f"{t}\t({sc})\n" if sc is not None else f"{t}\n")
                    else:
                        # fallback keys
                        out.write("KEYS:" + ",".join(item.keys()) + "\n")
                        for k,v in item.items():
                            if 'text' in k.lower() or 'rec' in k.lower():
                                out.write(f"{k}={str(v)[:2000]}\n")
                else:
                    # object with attributes
                    texts = getattr(item, 'rec_texts', None) or getattr(item, 'texts', None)
                    if texts is None and hasattr(item, 'json'):
                        out.write(str(item.json)[:3000] + "\n")
                    elif texts is not None:
                        scores = getattr(item, 'rec_scores', None)
                        for i, t in enumerate(texts):
                            sc = scores[i] if scores and i < len(scores) else None
                            out.write(f"{t}\t({sc})\n" if sc is not None else f"{t}\n")
                    else:
                        out.write(str(item)[:3000] + "\n")
        except TypeError:
            # try without enable_mkldnn kw
            raise
        except Exception as e:
            out.write(f"ERROR: {type(e).__name__}: {e}\n")
        out.write("\n")
print("wrote", out_path)