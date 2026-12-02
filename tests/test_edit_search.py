import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'tools', 'humanization'))
import edit_search  # noqa: E402


class EditSearchTest(unittest.TestCase):
    def test_apply_edit_keeps_digits_and_links(self):
        t = 'Take 200 mg, as [the guide](https://x.org/a) says. It is not safe.'
        self.assertEqual(edit_search.apply_edit(t, 'It is not', "It isn't")[0], "Take 200 mg, as [the guide](https://x.org/a) says. It isn't safe.")
        self.assertEqual(edit_search.apply_edit(t, '200 mg', '100 mg')[1], 'changes a digit or a link')
        self.assertEqual(edit_search.apply_edit(t, 'the guide', 'my guide')[1], 'changes a digit or a link')
        self.assertEqual(edit_search.apply_edit(t, 'missing', 'x')[1], 'old not found exactly once')

    def test_build_passing_pick(self):
        d = tempfile.mkdtemp()
        json.dump({'N1': 'It is not safe. It was bad.'}, open(os.path.join(d, 'paras.json'), 'w'))
        edit_search.cmd_brief(os.path.join(d, 'paras.json'), d)
        json.dump({'N1': [{'old': 'It is not', 'new': "It isn't"}, {'old': 'It', 'new': 'This'}]}, open(os.path.join(d, 'edits.json'), 'w'))
        edit_search.cmd_build(d)
        texts = json.load(open(os.path.join(d, 'TEXTS.json')))
        self.assertEqual(sorted(texts), ['N1-C1', 'N1-S0'])
        log = os.path.join(d, 'CHECK.log')
        with open(log, 'w') as f:
            f.write(json.dumps({'name': 'N1-S0', 'windows': [['Human Written', 'Medium', 6]], 'dashboard_link': 'a'}) + '\n')
            f.write(json.dumps({'name': 'N1-C1', 'windows': [['Human Written', 'High', 6]], 'dashboard_link': 'b'}) + '\n')
        edit_search.cmd_passing(d, log)
        passing = json.load(open(os.path.join(d, 'PASSING.json')))
        self.assertEqual([p['id'] for p in passing], ['N1-C1'])
        self.assertFalse(passing[0]['start_reads_high_now'])


if __name__ == '__main__':
    unittest.main()
