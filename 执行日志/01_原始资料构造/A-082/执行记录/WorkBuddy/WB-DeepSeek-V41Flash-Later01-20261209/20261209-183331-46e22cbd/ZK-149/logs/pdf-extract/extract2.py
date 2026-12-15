import re, zlib

P = r"D:/project/benchmark测试/执行/WorkBuddy/WB-DeepSeek-V41Flash-Later01-20261209/20261209-183331-46e22cbd/ZK-149/input/materials/QZKHW-GL-502 不合格品处置管理办法 A.3 2025.07.29.pdf"
data = open(P,'rb').read()
objs = {}
for m in re.finditer(rb'(?<![0-9])(\d+)\s+(\d+)\s+obj\b', data):
    e = data.find(b'endobj', m.end()); objs[int(m.group(1))] = data[m.end(): e if e>0 else len(data)]

def stream(b):
    i=b.find(b'stream')
    if i<0: return None
    s=i+6
    if b[s:s+2]==b'\r\n': s+=2
    elif b[s:s+1] in (b'\n',b'\r'): s+=1
    j=b.rfind(b'endstream'); return b[s:j] if j>0 else b[s:]
def dec(b):
    st=stream(b)
    if st is None: return None
    try: return zlib.decompress(st)
    except Exception: return st

def parse_cmap(txt):
    cm={}
    for m in re.finditer(rb'beginbfchar(.*?)endbfchar', txt, re.S):
        for a,bb in re.findall(rb'<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>', m.group(1)):
            try: cm[int(a,16)] = bytes.fromhex(bb.decode()).decode('utf-16-be','ignore')
            except Exception: pass
    for m in re.finditer(rb'beginbfrange(.*?)endbfrange', txt, re.S):
        for a,bb,c in re.findall(rb'<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>', m.group(1)):
            lo,hi,base=int(a,16),int(bb,16),int(c,16)
            for k in range(lo,min(hi,lo+65535)+1): cm[k]=chr(base+(k-lo))
    return cm

font_cmap={}
for n,b in objs.items():
    if re.search(rb'/Type\s*/Font', b):
        m=re.search(rb'/ToUnicode\s+(\d+)\s+0\s+R', b)
        if m:
            s=dec(objs.get(int(m.group(1)),b''))
            if s: font_cmap[n]=parse_cmap(s)

pages=[]
for n,b in objs.items():
    h=b[:b.find(b'stream')] if b'stream' in b else b
    if re.search(rb'/Type\s*/Page[^s]', h): pages.append((n,h))
pages.sort()

def fonts_of(h):
    out={}
    m=re.search(rb'/Font\s*<<(.*?)>>', h, re.S)
    if m:
        for name,on in re.findall(rb'/([A-Za-z0-9#+._-]+)\s+(\d+)\s+0\s+R', m.group(1)): out[name.decode()]=int(on)
    return out

def content_of(h):
    m=re.search(rb'/Contents\s+(\d+)\s+0\s+R', h)
    if m: return dec(objs.get(int(m.group(1)),b''))
    return None

TOK=re.compile(rb'/([A-Za-z0-9#+._-]+)\s+[\d.]+\s+Tf|<([0-9A-Fa-f\s]+)>\s*(?:Tj|TJ)|\[((?:[^\[\]]|\[[^\]]*\])*)\]\s*TJ|\((?:[^()\\]|\\.)*\)\s*(?:Tj|TJ)', re.S)

def dec_hex(hx, cm, two=True):
    hx=re.sub(rb'\s+',b'',hx)
    if len(hx)%2: hx=hx+b'0'
    raw=bytes.fromhex(hx.decode())
    out=[]
    if two:
        for i in range(0,len(raw)-1,2): out.append(cm.get(raw[i]*256+raw[i+1],''))
    else:
        for c in raw: out.append(cm.get(c,''))
    return ''.join(out)

def run(content, fonts):
    if not content: return ''
    out=[]; cur=None; two=True
    for m in TOK.finditer(content):
        g=m.group(0)
        if m.group(1):
            cur=fonts.get(m.group(1).decode())
            cm=font_cmap.get(cur,{})
            two = (max(cm)>255) if cm else True
        elif m.group(2) is not None:
            cm=font_cmap.get(cur,{})
            out.append(dec_hex(m.group(2), cm, two))
        elif m.group(3) is not None:
            cm=font_cmap.get(cur,{})
            for sm in re.finditer(rb'<([0-9A-Fa-f\s]+)>|\((?:[^()\\]|\\.)*\)', m.group(3), re.S):
                if sm.group(1) is not None: out.append(dec_hex(sm.group(1), cm, two))
                else:
                    inner=sm.group(0)[1:-1]
                    out.append(''.join(cm.get(c,'') for c in inner) if not two else '')
            out.append('')
        else:
            # literal string
            sm=re.match(rb'\((.*)\)', g, re.S)
            if sm:
                cm=font_cmap.get(cur,{})
                inner=sm.group(1)
                out.append(''.join(cm.get(c,'') for c in inner) if not two else '')
        if g.endswith(b'TJ') or b' TD' in content[max(0,m.end()-1):m.end()+1]:
            pass
    return ''.join(out)

allpages=[]
for i,(n,h) in enumerate(pages,1):
    f=fonts_of(h); c=content_of(h); t=run(c,f)
    allpages.append((i,t))
    print(f'page {i} fonts={list(f)} chars={len(t)}')

with open(r'C:/Users/Admin/AppData/Local/Temp/pdf149/text.txt','w',encoding='utf-8') as fh:
    for i,t in allpages: fh.write(f'\n===== PAGE {i} =====\n{t}\n')
print('OK')
