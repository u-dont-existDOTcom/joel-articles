"""His extension's check of the x1209j temporary draft (2026-12-09 18:11 UTC), recorded against ND1209-whole#1329 with
every window: label, confidence and words as the feed's API gives them (https://web.pangram.com/api/feed/view/<uuid>,
read in the desktop app's browser pane), each window's text sliced from the text it read at its start and end index
(that text is x1209j/whole/TEXT-RENDERED.txt: the feed's text has the same SHA-256, 535c9bc0...)."""
import hashlib
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
H = HERE.parents[1]
ROOT = H.parents[2]
sys.path.insert(0, str(ROOT / 'tools' / 'humanization'))
import pangram_ledger as pl  # noqa: E402

LEDGER = H / 'pangram-ledger.jsonl'
TEXT = (HERE.parent / 'x1209j' / 'whole' / 'TEXT-RENDERED.txt').read_text(encoding='utf-8')
assert hashlib.sha256(TEXT.encode('utf-8')).hexdigest() == '535c9bc096484aebdd9b715a4d53a2420c519ac5959cb5f56d1ed879e67a21dc'
LINK = 'https://www.pangram.com/feed/e4f88e52-6b5d-4e7a-aee3-8672ba6655e7'
# label, confidence, words, start, end (all seven windows share one AI likelihood, 5.7e-24: one segment)
WINDOWS = [('Human', 'High', 1634, 0, 9876), ('Human', 'High', 1586, 9876, 19297), ('Human', 'High', 1656, 19297, 28945),
           ('Human', 'High', 1633, 28945, 38727), ('Human', 'High', 1737, 38727, 48689), ('Human', 'High', 1762, 48689, 58582),
           ('Human', 'High', 41, 58582, 58792)]

recs = pl.read(LEDGER)
p = pl.find(recs, sha=hashlib.sha256(TEXT.encode('utf-8')).hexdigest(), open_only=True)
assert p and p['id'] == 'ND1209-whole#1329', p and p['id']
rec = pl.result_rec(p, 'Human', LINK, {'headline': 'Human Written', 'ai_fraction': 0.0, 'words_read': 10500,
                                       'detector': 'pangram-4.1-substack', 'at': '2026-12-09T18:1xZ'.replace('1xZ', '10Z')})
rec['windows'] = [{'label': l, 'confidence': c, 'words': w, 'text': TEXT[s:e]} for l, c, w, s, e in WINDOWS]
rec['shading'] = ('Human Written, document confidence High; 7 windows, every one Human High, one segment (AI likelihood '
                  '5.7e-24 throughout)')
pl.append(LEDGER, rec)
print(rec['prediction'], rec['verdict'], rec.get('right'))
