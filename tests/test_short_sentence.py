"""O87 (lesson bad-trips-2026-12-08j): a sentence of one to three words beside other sentences. Joel, 2026-12-08 13:54 UTC:
"pangram doesn't like super short sentences like 2-3 words or so. fixed:" with "Missing hurts. Sending love feels good."
made one sentence."""
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]


def lint(text):
    with tempfile.NamedTemporaryFile('w', suffix='.md', delete=False, encoding='utf-8') as f:
        f.write(text + '\n')
    r = subprocess.run([sys.executable, str(ROOT / 'tools' / 'humanization' / 'tells_lint.py'), f.name],
                       capture_output=True, text=True)
    return r.stdout + r.stderr


class ShortSentence(unittest.TestCase):
    def test_the_quote_as_it_was_is_flagged_and_his_version_is_not(self):
        self.assertIn('O87', lint('> *Missing hurts. Sending love feels good.*'))
        self.assertNotIn('O87', lint('> *Missing hurts, but sending love feels good.*'))

    def test_short_quoted_questions_in_a_row_are_flagged(self):
        out = lint('- Ask simple questions: "Would less light help?" "Music or quiet?" "Closer or farther away?" "Water?" (in small sips) "Need the bathroom?"')
        self.assertIn('O87', out)

    def test_a_line_that_is_one_short_sentence_and_ordinary_sentences_are_left_alone(self):
        for s in ('Call medics now.',
                  'The council met in the barn on the first night of the harvest. Nobody had brought the minutes from the spring.',
                  '## Ask Before You Touch'):
            with self.subTest(s=s[:30]):
                self.assertNotIn('O87', lint(s))


if __name__ == '__main__':
    unittest.main()
