"""pangram_links_real.py: a Pangram link in a record must be one a check returned (bad trips, 2026-12-02, turn 94)."""
import json, pathlib, subprocess, sys, tempfile, unittest

TOOL = pathlib.Path(__file__).resolve().parents[1] / 'tools' / 'humanization' / 'pangram_links_real.py'
REAL = '15ea3524-efb6-4931-b03a-5a47b6873032'
FAKE = '15ea3524-3032-4b0d-9b3f-9f4ad26b4bd2'   # right first 8 characters, invented rest


class LinksReal(unittest.TestCase):
    def run_tool(self, page):
        with tempfile.TemporaryDirectory() as d:
            d = pathlib.Path(d)
            (d / 'humanize').mkdir()
            ledger = d / 'humanize' / 'pangram-ledger.jsonl'
            ledger.write_text(json.dumps({'type': 'result', 'link': 'https://www.pangram.com/history/' + REAL}) + '\n')
            (d / 'PAGE.md').write_text(page)
            r = subprocess.run([sys.executable, str(TOOL), '--ledger', str(ledger), str(d / 'PAGE.md')],
                               capture_output=True, text=True)
            return r.returncode, r.stdout

    def test_real_link_passes(self):
        code, out = self.run_tool('in ([Human High 63](https://www.pangram.com/history/%s))' % REAL)
        self.assertEqual(code, 0, out)

    def test_invented_completion_is_caught_and_the_real_one_named(self):
        code, out = self.run_tool('in ([Human High 63](https://www.pangram.com/history/%s))' % FAKE)
        self.assertEqual(code, 1)
        self.assertIn(FAKE, out)
        self.assertIn(REAL, out)


if __name__ == '__main__':
    unittest.main()
