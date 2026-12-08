"""Lesson bad-trips-2026-12-08i: a card that edits the paragraphs on both sides of one it leaves alone shows that one in
the Revise box too, in its place. Round 71's card NORASH held only the edited paragraphs, so Joel's version of the
section had no place for his own list of don'ts."""
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools' / 'humanization'))
import suggestion_review as R  # noqa: E402

BL = [{'kind': 'p', 'level': 0, 'marker': '', 'text': 'The urgency paragraph.'},
      {'kind': 'p', 'level': 0, 'marker': '', 'text': 'The lock line.'},
      {'kind': 'p', 'level': 0, 'marker': '', 'text': 'His own list of things not to do yet, which no edit touches.'},
      {'kind': 'embed', 'level': 0, 'marker': '', 'text': ''},
      {'kind': 'p', 'level': 0, 'marker': '', 'text': 'The write-it-down line.'},
      {'kind': 'p', 'level': 0, 'marker': '', 'text': 'A paragraph that repeats the first one.'},
      {'kind': 'li', 'level': 0, 'marker': '•', 'text': 'an item after the stretch'}]


def card(*edits):
    return {'id': 'X', 'type': 'repeat', 'advice': 'approve', 'edits': [{'block': i, 'before': BL[i]['text'], 'after': a} for i, a in edits]}


class BetweenEdits(unittest.TestCase):
    def test_the_paragraph_between_two_edits_is_in_the_box(self):
        s = card((0, 'The urgency, once.'), (1, 'The lock, with a verb.'), (4, 'Write it down.'), (5, ''))
        self.assertEqual(R.between_edits(s, BL), {2})
        self.assertEqual(R.proposed_text(s, BL),
                         'The urgency, once.\n\nThe lock, with a verb.\n\nHis own list of things not to do yet, which no edit '
                         'touches.\n\nWrite it down.\n\n(cut: A paragraph that repeats the first one.)')
        self.assertEqual(R.before_text(s, BL), '\n\n'.join(BL[i]['text'] for i in (0, 1, 2, 4, 5)))

    def test_edits_side_by_side_are_as_before(self):
        s = card((0, 'The urgency, once.'), (1, ''))
        self.assertEqual(R.between_edits(s, BL), set())
        self.assertEqual(R.proposed_text(s, BL), 'The urgency, once.\n\n(cut: The lock line.)')
        self.assertEqual(R.before_text(s, BL), 'The urgency paragraph.\n\nThe lock line.')

    def test_one_edit_has_nothing_between(self):
        self.assertEqual(R.between_edits(card((2, 'x')), BL), set())


if __name__ == '__main__':
    unittest.main()
