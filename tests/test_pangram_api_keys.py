"""pangram_api.py moves to the next key when a POST is answered HTTP 402, sends the same text again with it, polls each
task with the key that posted it, and says which key by number only (Joel, 2026-11-28 21:36 UTC: "i have two pangram api
keys, both have credits, so use the one you have now and then when that runs out you switch to" the second)."""
import io
import json
import pathlib
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools' / 'humanization'))
import pangram_api as pa  # noqa: E402

TEXT = 'This is a paragraph of more than eight words, as a test needs it to be.'
RESULT = {'stage': 'STAGE_SUCCESS', 'headline': 'Human Written', 'prediction_short': 'Human', 'fraction_ai': 0.0,
          'fraction_ai_assisted': 0.0, 'fraction_human': 1.0, 'version': '4.1', 'windows': [],
          'dashboard_link': 'https://www.pangram.com/history/x'}


class FakeApi:
    """Key 1 is out of credits; key 2 has them."""
    def __init__(self, broke=(0,)):
        self.calls, self.broke = [], set(broke)

    def __call__(self, method, url, body=None, timeout=60, key_i=None):
        k = pa.KEY_I if key_i is None else key_i
        self.calls.append((method, k))
        if method == 'POST':
            return (402, {'detail': 'Insufficient credits'}) if k in self.broke else (200, {'task_id': 't-%d' % k})
        return 200, dict(RESULT)


class KeySwitch(unittest.TestCase):
    def setUp(self):
        self.saved = pa.request, pa.KEY_FILES, pa.KEY_I
        pa.KEY_FILES, pa.KEY_I = ['key-one.txt', 'key-two.txt'], 0
        self.tmp = tempfile.TemporaryDirectory()
        self.texts = pathlib.Path(self.tmp.name) / 'TEXTS.json'
        self.texts.write_text(json.dumps({'a': TEXT, 'b': TEXT + ' Again.'}), encoding='utf-8')

    def tearDown(self):
        pa.request, pa.KEY_FILES, pa.KEY_I = self.saved
        self.tmp.cleanup()

    def run_check(self):
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            pa.check(str(self.texts), str(pathlib.Path(self.tmp.name) / 'out'))
        return [json.loads(l) for l in out.getvalue().splitlines()], err.getvalue()

    def test_402_moves_to_the_next_key_and_sends_the_same_text_again(self):
        pa.request = fake = FakeApi(broke=(0,))
        lines, err = self.run_check()
        self.assertEqual([l['key'] for l in lines], [2, 2])
        self.assertIn('switching to key 2', err)
        self.assertEqual(fake.calls[:3], [('POST', 0), ('POST', 1), ('GET', 1)])   # polled with the key that posted it
        self.assertNotIn('key-two', json.dumps(lines) + err)                     # a number, never the file

    def test_no_switch_while_the_first_key_has_credits(self):
        pa.request = fake = FakeApi(broke=())
        lines, err = self.run_check()
        self.assertEqual([l['key'] for l in lines], [1, 1])
        self.assertEqual(err, '')
        self.assertEqual(pa.KEY_I, 0)

    def test_402_on_the_last_key_stops_and_says_so(self):
        pa.request = FakeApi(broke=(0, 1))
        with self.assertRaises(SystemExit) as e:
            self.run_check()
        self.assertIn('no credits left on key 2 of 2, the last one', str(e.exception))

    def test_a_resumed_task_is_polled_with_the_key_that_posted_it(self):
        pa.request = fake = FakeApi(broke=())
        cache = pathlib.Path(self.tmp.name) / 'out' / 'cache'
        cache.mkdir(parents=True)
        import hashlib
        sha = hashlib.sha256(TEXT.encode('utf-8')).hexdigest()
        (cache / (sha + '.pending.json')).write_text(json.dumps({'name': 'a', 'task_id': 't-9', 'key': 2}), encoding='utf-8')
        lines, _ = self.run_check()
        self.assertEqual(fake.calls[0], ('GET', 1))
        self.assertEqual(lines[0]['key'], 2)

    def test_the_list_file_skips_blank_lines_and_comments(self):
        f = pathlib.Path(self.tmp.name) / 'keys.txt'
        f.write_text('# his two keys, in order\n/one/key.txt\n\n/two/key 2.txt\n', encoding='utf-8')
        self.assertEqual(pa.key_files_from(str(f)), ['/one/key.txt', '/two/key 2.txt'])


if __name__ == '__main__':
    unittest.main()
