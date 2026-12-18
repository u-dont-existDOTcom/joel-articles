"""Expected texts of Astra's G3 Pangram checks: each history's text, whitespace collapsed, by block and by section."""
import hashlib, json, re
from pathlib import Path
HERE = Path(__file__).resolve().parent
g1 = (HERE.parent / 'astra' / 'Hearthwork-G3.md').read_text(encoding='utf-8')
rev = (HERE.parent / 'astra' / 'Hearthwork-G3-Review.md').read_text(encoding='utf-8')
blocks = {}
for chunk in re.split(r'\n(?=<!-- G\d{3} -->)', g1):
    m = re.match(r'<!-- (G\d{3}) -->\n(.*)', chunk.strip(), re.S)
    if m:
        blocks[m.group(1)] = m.group(2).strip()
def plain(t):
    t = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', t)
    t = re.sub(r'\*\*|__', '', t)
    t = re.sub(r'(?<![\w*])\*(?!\s)([^*]+?)\*(?![\w*])', r'\1', t)
    t = re.sub(r'(?m)^\s*(?:[-*•]|\d+\.)\s+', '', t)
    t = re.sub(r'(?m)^>\s?', '', t)
    t = re.sub(r'<br\s*/?>', ' ', t)
    return t
def norm(t):
    return re.sub(r'\s+', ' ', t).strip()
def h(t):
    return hashlib.sha256(norm(t).encode()).hexdigest()
final = rev.split('### Final individual links')[1].split('### Earlier checks')[0]
ind = re.findall(r'^\| (G\d{3}) \| [^|]* \| \[Human High\]\(https://www\.pangram\.com/history/([0-9a-f-]{36})\) \|', final, re.M)
sec = re.findall(r'^\| (S\d{2}) \| ([G0-9, ]+) \| \[Human High\]\(https://www\.pangram\.com/history/([0-9a-f-]{36})\) \|', rev, re.M)
items = []
for gid, u in ind:
    items.append({'key': gid, 'uuid': u, 'sha': h(plain(blocks[gid])), 'words': len(norm(plain(blocks[gid])).split())})
for sid, ids, u in sec:
    ids = [x.strip() for x in ids.split(',')]
    t = ' '.join(plain(blocks[i]) for i in ids)
    items.append({'key': sid, 'uuid': u, 'sha': h(t), 'ids': ids, 'words': len(norm(t).split())})
(HERE / 'EXPECT-G3.json').write_text(json.dumps(items, indent=1) + '\n', encoding='utf-8')
print(len(blocks), 'blocks;', len(ind), 'individual;', len(sec), 'sections')
