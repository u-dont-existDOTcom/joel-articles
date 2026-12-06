"""Regression cases (tools/humanization/regression_cases.json): Joel, 2026-12-06 22:58 UTC, after fixing the potassium
paragraph himself: "make this a strong regression case because i keep fixing this kind of thing over and over"."""
import pathlib
import re
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools' / 'humanization'))
import regression_cases as R  # noqa: E402

UUID = re.compile(r'https://www\.pangram\.com/history/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$')


class Cases(unittest.TestCase):
    def setUp(self):
        self.cases = R.load()['cases']

    def test_each_case_is_whole(self):
        self.assertTrue(self.cases)
        for c in self.cases:
            for k in ('id', 'kind', 'his_words', 'before', 'before_check', 'after', 'after_check', 'minimal_pairs',
                      'findings', 'replays', 'status', 'closes_when'):
                self.assertIn(k, c, (c.get('id'), k))
            self.assertNotEqual(c['before'], c['after'])
            for k in ('before_check', 'after_check'):
                self.assertRegex(c[k], UUID)
            for p in c['minimal_pairs'] + c['replays']:
                self.assertRegex(p['check'], UUID)
            self.assertTrue((ROOT / c['his_words_file']).exists())

    def test_status_follows_the_replays(self):
        for c in self.cases:
            st, passed, n = R.status(c)
            self.assertEqual(c['status'], st, c['id'])

    def test_his_answer_in_a_brief_is_a_leak(self):
        c = R.case('neuro-potassium-evidence-20261206')
        self.assertTrue(R.leaks(c, 'Write it like this: as evidenced by one diet trial that showed people.'))
        self.assertEqual(R.leaks(c, c['before'] + ' ' + c['context']), [])

    def test_a_replay_says_whether_it_was_blind(self):
        c = R.case('neuro-potassium-evidence-20261206')
        for r in c['replays']:
            found = R.leaks(c, (ROOT / r['brief']).read_text(encoding='utf-8'))
            self.assertEqual(r['blind'], not found, r['key'])
            self.assertEqual(r.get('leaked', []), found, r['key'])

    def test_the_lint_tells_them_apart(self):
        c = R.case('neuro-potassium-evidence-20261206')
        self.assertGreaterEqual(R.lint_counts(c['before'], 'O84'), 3)
        self.assertEqual(R.lint_counts(c['after'], 'O84'), 0)


if __name__ == '__main__':
    unittest.main()
