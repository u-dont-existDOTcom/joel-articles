"""Map the windows of his whole-article result to the working text's blocks."""
import json, re, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / 'work'))
from make_batch import blocks, plain

text = (HERE / 'DRAFT-TEXT.txt').read_text(encoding='utf-8')
res = json.loads((HERE / 'RESULT-feed.json').read_text(encoding='utf-8'))
md = (HERE.parents[1] / 'HUMANIZED-SO-FAR.md').read_text(encoding='utf-8')
bl = blocks(md)

def norm(s):
    return re.sub(r'\s+', ' ', s).strip()

# UTF-16 offsets (Pangram indexes the JS string) to Python offsets
u16 = []
for i, ch in enumerate(text):
    u16.append(i)
    if ord(ch) > 0xFFFF:
        u16.append(i)
u16.append(len(text))

# line spans and their blocks
lines, pos = [], 0
for ln in text.split('\n'):
    lines.append((pos, pos + len(ln), ln))
    pos += len(ln) + 1
plains = [(bid, norm(body)) for bid, kind, body in bl if kind == "p"]
def block_of(ln):
    n = norm(ln)
    for bid, p in plains:
        if n and (n in p or p in n):
            return bid
    for bid, p in plains:
        if n[:60] and n[:60] in p:
            return bid
    return '?'
lineblk = [block_of(l) for _, _, l in lines]

out = []
for k, w in enumerate(res['windows']):
    label, conf, s16, e16 = w[0], w[1], w[2], w[3]
    s, e = u16[min(s16, len(u16) - 1)], u16[min(e16, len(u16) - 1)]
    ids = sorted({lineblk[i] for i, (a, b, _) in enumerate(lines) if a < e and b > s}, key=lambda x: x)
    out.append({'w': k, 'label': label, 'confidence': conf, 'blocks': ids, 'words': w[5], 'text': text[s:e].strip()})
(HERE / 'WINDOWS-MAPPED.json').write_text(json.dumps(out, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
for o in out:
    if not (o['label'] == 'Human' and o['confidence'] == 'High'):
        print(o['w'], o['label'], o['confidence'], ','.join(o['blocks']), o['words'], '|', o['text'][:90])
