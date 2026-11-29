#!/usr/bin/env python3
"""Cut Part 1's intro line from HUMANIZED-SO-FAR.md (rule R-cut-repeats; listed with its before and after, rule
R-cuts-shown, in APPLIED-X1129A.json and his questions page).

The line: "To see what the tools in this protocol do, let's look first at what goes wrong in the brain under trauma,
withdrawal or chronic stress, since that's what they're built to fix." It says again what the reader has just read: the
Psychology section's first paragraph ends "I've designed this protocol to go after 5 specific neuro-biological problems
(A to E below) before you go working on the psychology", with a link to Part 1, and Part 1's heading says "(Why We Do
This)". Its checks beside the Red Line's first paragraph: AI (#336, #344), High (#339), then, once that paragraph's close
changed for question 77, Human Low 107 (#359) and Medium 35 over it alone (#361). Without it, Part 1's heading is followed
by "A. The Metabolic Red Line", whose first paragraph reads one window High by itself (#354).

  python3 articles/neuro-de-armoring/humanize/fix-20261108/x1129a/apply_x1129c.py [--write]
"""
import hashlib
import json
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
H = HERE.parents[1]
ROOT = HERE.parents[4]
ARTICLE = H / 'HUMANIZED-SO-FAR.md'
KEYS = H / 'FIDELITY-KEYS.json'
REC = HERE / 'APPLIED-X1129A.json'
LINE = ("To see what the tools in this protocol do, let's look first at what goes wrong in the brain under trauma, "
        "withdrawal or chronic stress, since that's what they're built to fix.")
OLD = '### Part 1: THE SCIENCE (Why We Do This)\n\n' + LINE + '\n\n#### A. The Metabolic Red Line'
NEW = '### Part 1: THE SCIENCE (Why We Do This)\n\n#### A. The Metabolic Red Line'


def main(write):
    text = ARTICLE.read_text(encoding='utf-8')
    before = hashlib.sha256(text.encode('utf-8')).hexdigest()
    assert text.count(OLD) == 1
    text = text.replace(OLD, NEW, 1)
    after = hashlib.sha256(text.encode('utf-8')).hexdigest()
    print(before[:8], '->', after[:8])
    tmp = pathlib.Path('/tmp/apply_x1129c.md')
    tmp.write_text(text, encoding='utf-8')
    subprocess.run([sys.executable, str(ROOT / 'tools/humanization/fidelity_keys.py'), 'check', str(KEYS), str(tmp)])
    if not write:
        return
    ARTICLE.write_text(text, encoding='utf-8')
    rec = json.loads(REC.read_text(encoding='utf-8'))
    rec['runs'].append({'cut': [{'key': 'P030', 'whose': 'mine (from Gemini\'s "Before applying the tools, you must understand the '
                                 'specific "Hardware Failures" ..."), cut as a repeat', 'old': LINE, 'new': '',
                                 'why': 'the Psychology section\'s first paragraph already says the protocol goes after the 5 '
                                        'problems of Part 1 (A to E), and Part 1\'s heading says "(Why We Do This)"; checks '
                                        '#359 (Human Low 107) and #361 (Medium 35 over the line)'}],
                        'before_sha256': before, 'after_sha256': after})
    REC.write_text(json.dumps(rec, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    print('written', after[:8])


if __name__ == '__main__':
    main('--write' in sys.argv)
