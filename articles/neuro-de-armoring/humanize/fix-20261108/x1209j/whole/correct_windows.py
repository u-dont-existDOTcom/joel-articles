"""Give four earlier checks their windows' full text in the ledger, from Pangram's history, so the whole-article gate
(E354, gate gut-2026-11-07a) can see that they read the open windows' words Human (gate gut-2026-11-06c).

Those checks were recorded with the High windows' text left out (the readback of 2026-12-09 kept only the short ones),
so the gate couldn't see that they cleared six windows earlier checks had read AI or Low. Each window's start and end and
its label, confidence and words are as Pangram's history gives them (window_indices of /api/history/<uuid>/, read in the
desktop app's browser pane, WINDOWS-FROM-HISTORY.json); the text is the checked text itself, after its SHA-256 matches
the prediction's (the text Pangram read), with each paragraph break as one newline, sliced at those indices. A correction is a new result line for the same
prediction, with what it corrects named; nothing is edited in place.

  python3 x1209j/whole/correct_windows.py [--dry-run]
"""
import hashlib
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
H = HERE.parents[2]
ROOT = H.parents[2]
sys.path.insert(0, str(ROOT / 'tools' / 'humanization'))
import pangram_ledger as pl  # noqa: E402

LEDGER = H / 'pangram-ledger.jsonl'
HIST = json.loads((HERE / 'WINDOWS-FROM-HISTORY.json').read_text(encoding='utf-8'))


def text_for(sha):
    for f in H.rglob('TEXTS.json'):
        try:
            d = json.loads(f.read_text(encoding='utf-8'))
        except Exception:
            continue
        for t in d.values():
            if isinstance(t, str) and hashlib.sha256(t.encode('utf-8')).hexdigest() == sha:
                return t
    for f in H.rglob('*.txt'):
        b = f.read_bytes()
        if hashlib.sha256(b).hexdigest() == sha:
            return b.decode('utf-8')
    return None


def main():
    dry = '--dry-run' in sys.argv
    recs = pl.read(LEDGER)
    st = pl.state(recs)
    out = []
    for pid, h in HIST['checks'].items():
        p = st[pid]
        r = p['result']
        assert r and h['uuid'] in r['link'], (pid, 'its result is not the history entry named')
        t = text_for(p['sha256'])
        assert t is not None, (pid, 'no local text with the prediction\'s SHA-256')
        assert len(t) == h['prompt_chars'], (pid, len(t), h['prompt_chars'])
        # Pangram's window indices count a paragraph break as one newline: its window texts have "\n" where the text
        # checked has "\n\n" (checked against the window texts the history returned, start and end of each)
        one = t.replace('\n\n', '\n')
        ws = []
        for label, conf, words, start, end in h['windows']:
            ws.append({'label': label, 'confidence': conf, 'words': words, 'text': one[start:end]})
        assert [w['words'] for w in ws] == [w.get('words') for w in r.get('windows') or []], (pid, 'windows differ')
        rec = {k: v for k, v in r.items() if k != 'windows'}
        rec['at'] = r['at']
        rec['windows'] = ws
        rec['correction'] = ('replaces the result line of %s, whose High windows were recorded without their text, with '
                             'every window\'s full text (window indices from Pangram\'s history, read 2026-12-09 17:4x UTC; '
                             'x1209j/whole/correct_windows.py)' % r['at'])
        out.append(rec)
        print(pid, ', '.join('%s %s %d' % (w['label'], w['confidence'], w['words']) for w in ws))
    if not dry:
        for rec in out:
            pl.append(LEDGER, rec)


if __name__ == '__main__':
    main()
