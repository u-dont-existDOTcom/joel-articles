"""The three references to the removed outline letters, into HUMANIZED-SO-FAR.md after apply_x1208k.py: "A to E below"
-> "Part 1 below", "section E" -> 'the "Save Button" section', "section C" -> 'the "Hardened" Circuit section', links
unchanged; each paragraph Human High (checks-1208aq: 6af7b1d7, b48ca7a4, 6748fc72).

  python3 articles/neuro-de-armoring/humanize/fix-20261108/x1208k/apply_refs_x1208k.py [--write]
"""
import hashlib, json, pathlib, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent
H = HERE.parents[1]; ROOT = H.parents[2]
sys.path.insert(0, str(HERE))
import texts_x1208k as T  # noqa: E402
ARTICLE = H / 'HUMANIZED-SO-FAR.md'; GATE = H / 'COMPARE-GATE.json'


def main(write):
    text = ARTICLE.read_text(encoding='utf-8'); before = hashlib.sha256(text.encode('utf-8')).hexdigest()
    assert text == T.article_after(), 'apply_x1208k.py first'
    after_text = T.with_refs(text); after = hashlib.sha256(after_text.encode('utf-8')).hexdigest()
    tmp = pathlib.Path('/tmp/apply_refs_x1208k.md'); tmp.write_text(after_text, encoding='utf-8')
    cfg = json.loads(GATE.read_text(encoding='utf-8')); cfg['article'] = str(tmp)
    tmpc = pathlib.Path('/tmp/apply_refs_x1208k.gate.json'); tmpc.write_text(json.dumps(cfg), encoding='utf-8')
    g = subprocess.run([sys.executable, str(ROOT / 'tools/humanization/compare_read.py'), 'gate', '--config', str(tmpc)],
                       capture_output=True, text=True, cwd=str(ROOT))
    print(g.stdout.strip()[-1200:]); print(before[:8], '->', after[:8])
    if not write:
        return
    ARTICLE.write_text(after_text, encoding='utf-8')
    rec = json.loads((HERE / 'APPLIED-X1208K.json').read_text(encoding='utf-8'))
    rec['runs'].append({'references': T.REF_FIXES, 'checks': ['6af7b1d7', 'b48ca7a4', '6748fc72'],
                        'before_sha256': before, 'after_sha256': after,
                        'compare_gate': 'PASS' if 'PASS' in g.stdout else 'pending reads'})
    (HERE / 'APPLIED-X1208K.json').write_text(json.dumps(rec, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    print('written')


if __name__ == '__main__':
    main('--write' in sys.argv)
