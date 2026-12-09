"""Write one batch of section checks for round x1209g: DIR/TEXTS.json, DIR/PREDICTIONS.json, DIR/texts/KEY.txt and
DIR/ITEMS.js ([[key, text, sha256]] for window.__run), each prediction written into the lane's ledger first.

  python3 x1209g/batch_x1209g.py DIR SPEC.json
SPEC.json: {key: {"text", "lineage", "name", "chance", "why", "diagnosis", "decides"}}"""
import hashlib
import json
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
H = HERE.parents[1]
ROOT = H.parents[2]
LEDGER = H / 'pangram-ledger.jsonl'
DETECTOR = "Pangram 4.1 (web app, his account, in the desktop app's browser pane)"
D = pathlib.Path(sys.argv[1]).resolve()
spec = json.loads(pathlib.Path(sys.argv[2]).read_text(encoding='utf-8'))
(D / 'texts').mkdir(parents=True, exist_ok=True)
texts, rows, items = {}, [], []
done = {(r.get('key'), r.get('sha256')) for r in map(json.loads, LEDGER.read_text(encoding='utf-8').splitlines())
        if r.get('batch') == D.name and r.get('type', 'prediction') != 'result'}
for key, p in spec.items():
    t = p['text']
    sha = hashlib.sha256(t.encode('utf-8')).hexdigest()
    call = 'Human' if p['chance'] >= 0.5 else 'AI'
    f = D / 'texts' / (key + '.txt')
    f.write_text(t, encoding='utf-8')
    texts[key] = t
    rows.append({'key': key, 'name': p['name'], 'lineage': p['lineage'], 'scope': p.get('scope', 'section'), 'words': len(t.split()),
                 'call': call, 'chance': p['chance'], 'why': p['why'], 'sha256': sha})
    items.append([key, t, sha])
    if (key, sha) in done:
        continue
    subprocess.run([sys.executable, str(ROOT / 'tools' / 'humanization' / 'pangram_ledger.py'), 'predict', str(LEDGER),
                    '--lineage', p['lineage'], '--scope', p.get('scope', 'section'), '--text', str(f), '--call', call,
                    '--chance', str(p['chance']), '--key', key, '--batch', D.name, '--detector', DETECTOR,
                    '--tells', p['why'], '--diagnosis', p['diagnosis'], '--decides', p['decides']]
                   + sum(([('--' + o), str(p[o])] for o in ('trail', 'first-fix', 'his', 'after-fix', 'humanized') if p.get(o)), []),
                   check=True)
(D / 'TEXTS.json').write_text(json.dumps(texts, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
(D / 'PREDICTIONS.json').write_text(json.dumps(rows, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
(D / 'ITEMS.js').write_text(json.dumps(items, ensure_ascii=False), encoding='utf-8')
print('\n'.join('%s %d words %s' % (r['key'], r['words'], r['sha256'][:8]) for r in rows))
