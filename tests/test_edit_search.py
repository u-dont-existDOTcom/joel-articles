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

    def test_sense_before_pangram(self):
        d = tempfile.mkdtemp()
        json.dump({'N1': 'It is not safe. It was bad.'}, open(os.path.join(d, 'paras.json'), 'w'))
        edit_search.cmd_brief(os.path.join(d, 'paras.json'), d)
        json.dump({'N1': [{'old': 'It is not', 'new': "It isn't"}, {'old': 'It', 'new': 'This'},
                          {'old': 'was bad', 'new': 'went badly'}]}, open(os.path.join(d, 'edits.json'), 'w'))
        with self.assertRaises(SystemExit):
            edit_search.cmd_build(d)  # no reader's verdicts yet: nothing goes to Pangram
        edit_search.cmd_sense(d)
        self.assertEqual([c['id'] for c in json.load(open(os.path.join(d, 'CANDIDATES.json')))], ['N1-C1', 'N1-C3'])
        json.dump({'N1-C1': {'verdict': 'keep'}, 'N1-C3': {'verdict': 'reject'}}, open(os.path.join(d, 'SENSE.json'), 'w'))
        edit_search.cmd_build(d)
        self.assertEqual(sorted(json.load(open(os.path.join(d, 'TEXTS.json')))), ['N1-C1', 'N1-S0'])

if __name__ == '__main__':
    unittest.main()
