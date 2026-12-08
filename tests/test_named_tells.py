"""named_tells.py: a tell my own forecast named is found again in the text I am about to show him (lesson
bad-trips-2026-12-08a)."""
import json
import pathlib
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools' / 'humanization'))
import named_tells as N  # noqa: E402

TRY = ("So have **one calm person be the anchor** and take the lead. Just keep in mind that one person can only handle so "
       "much. If the anchor is getting worn out, it's time to bring in [one more calm adult](#§who-to-contact).")
TELLS = ["'Just keep in mind that one person can only handle so much' (a reminder any guide has)",
         "'help me not make any big decisions until tomorrow' (the post's own request)",
         "a list of four in one sentence",
         "'So have one calm person be the anchor ... bring in one more calm adult' (instructions in a row)"]


class NamedTells(unittest.TestCase):
    def test_phrase_is_the_first_quoted_run_and_keeps_apostrophes(self):
        self.assertEqual(N.phrase("'it's time to bring in' (a stock turn)"), "it's time to bring in")
        self.assertEqual(N.phrase('"not zero and not five" (a neat pair)'), 'not zero and not five')
        self.assertIsNone(N.phrase('a list of four in one sentence'))

    def test_left_finds_what_is_still_there_through_markdown(self):
        got = [ph for _, ph in N.left(TELLS, TRY)]
        self.assertEqual(got, ['Just keep in mind that one person can only handle so much',
                               'So have one calm person be the anchor ... bring in one more calm adult'])

    def test_a_fixed_tell_is_not_listed(self):
        fixed = TRY.replace(' Just keep in mind that one person can only handle so much.', '')
        self.assertEqual([ph for _, ph in N.left(TELLS[:2], fixed)], [])

    def test_from_ledger_by_key_by_sha_and_by_shared_sentence(self):
        with tempfile.TemporaryDirectory() as d:
            p = pathlib.Path(d) / 'ledger.jsonl'
            recs = [{'type': 'prediction', 'key': 'a', 'sha256': 'abc123', 'text': TRY, 'tells': TELLS[:1]},
                    {'type': 'prediction', 'key': 'b', 'sha256': 'def456', 'text': 'Another paragraph of some other section, long enough.', 'tells': TELLS[1:2]},
                    {'type': 'result', 'prediction': 'x'}]
            p.write_text('\n'.join(json.dumps(r) for r in recs) + '\n', encoding='utf-8')
            self.assertEqual(N.from_ledger(p, keys=['b']), TELLS[1:2])
            self.assertEqual(N.from_ledger(p, shas=['abc']), TELLS[:1])
            self.assertEqual(N.from_ledger(p, text=TRY), TELLS[:1])
            t = pathlib.Path(d) / 'card.txt'
            t.write_text(TRY, encoding='utf-8')
            self.assertEqual(N.main([str(p), '--text', str(t)]), 1)
            self.assertEqual(N.main([str(p), '--text', str(t), '--key', 'b']), 0)


if __name__ == '__main__':
    unittest.main()
