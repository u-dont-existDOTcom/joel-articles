"""Compare Astra's Pangram texts (SHA-256 from each history's prompt) with its blocks, alone and in sections."""
import hashlib, json, re, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / 'work'))
from make_batch import plain, blocks

reply = (HERE / 'astra-reply-20261218-0004.md').read_text(encoding='utf-8')
new = {}
for m in re.finditer(r"```markdown\n<!-- (B\d{3}[a-z]?) -->\n(.*?)\n```", reply, re.S):
    new[m.group(1)] = m.group(2)
hist = json.loads((HERE / 'HISTORY-SHAS.json').read_text(encoding='utf-8'))
md = (HERE.parents[2] / 'HUMANIZED-SO-FAR.md').read_text(encoding='utf-8')
cur = {}
for chunk in re.split(r"\n\s*\n", md):
    m = re.match(r"<!-- (B\d{3}[a-z]?) -->\n(.*)", chunk.strip(), re.S)
    if m:
        cur[m.group(1)] = m.group(2).strip()
order = list(cur)
def para(bid):
    t = new.get(bid, cur[bid])
    t = re.sub(r"(?<=\w)'(?=\w)", "\u2019", t)
    if t.startswith('> PULLQUOTE: '):
        t = t[len('> PULLQUOTE: '):]
        t = plain(t)
        return t
    return plain(t)
def h(s):
    return hashlib.sha256(s.encode()).hexdigest()
ok = True
for bid, t in new.items():
    got = hist[bid][0]
    m = h(plain(t)) == got
    ok &= m
    print(bid, 'alone', 'match' if m else 'DIFFERENT', hist[bid][2:])
def section(a, b):
    ids = order[order.index(a):order.index(b) + 1]
    ps = []
    for i in ids:
        if cur[i].startswith('#'):
            continue
        p = para(i)
        if cur[i].startswith('> PULLQUOTE'):
            # the payload splits the pull quote into its sentences? keep as one line
            pass
        ps.append(p)
    return ids, ps
for key, (a, b) in {'S1': ('B004', 'B006'), 'S2': ('B030', 'B035'), 'S3': ('B035', 'B041'), 'S4': ('B060', 'B062'), 'S4b': ('B060', 'B064')}.items():
    ids, ps = section(a, b)
    found = None
    for sep in ['\n', '\n\n']:
        if h(sep.join(ps)) == hist[key[:2]][0]:
            found = repr(sep)
    print(key, a, b, 'match with sep ' + found if found else 'DIFFERENT', hist[key[:2]][1], [len(sep.join(ps)) for sep in ['\n', '\n\n']], hist[key[:2]][2:])
    ok &= bool(found)
print('ALL MATCH' if ok else 'SOME DIFFER')
