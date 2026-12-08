"""O86 (lesson bad-trips-2026-12-08h): a harm that is never OK, said with a word that limits when. Joel, on my "it's still
not OK tonight to murder or assault someone": "it sounds like you're saying it might be ok tomorrow to murder someone"."""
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


class ScopedNever(unittest.TestCase):
    def test_the_two_lines_he_named_fail(self):
        for s in ("However true a revelation felt, it's still not OK tonight to murder or assault someone, coerce them, "
                  "cross their sexual boundaries, drive recklessly, or harm yourself.",
                  "However true a revelation felt, it doesn't make it safe tonight for you to murder or assault someone, "
                  "coerce them, cross their sexual boundaries, drive recklessly, or harm yourself."):
            with self.subTest(s=s[30:70]):
                out = lint(s)
                self.assertIn('O86', out)
                self.assertIn('verdict: FAIL', out)

    def test_a_clock_on_a_harm_without_ok_is_a_flag_to_look_at(self):
        out = lint("Whatever the vision said about your brother, don't attack him until you have slept on it.")
        self.assertIn('O86', out)

    def test_his_caution_and_a_real_wait_are_left_alone(self):
        for s in ("That goes double for anything that would harm someone (including yourself), or that the other person "
                  "hasn't consented to.",
                  "So put yourself on an action lock, and don't do anything life-changing for 24–72 hours.",
                  "If the memory is of abuse, don't confront the person tonight, and write down what you remember.",
                  "If they say they are going to kill someone, call for help right away."):
            with self.subTest(s=s[:40]):
                self.assertNotIn('O86', lint(s))


if __name__ == '__main__':
    unittest.main()
