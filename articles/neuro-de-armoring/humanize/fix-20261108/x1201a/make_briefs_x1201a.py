"""The fresh readers' briefs for section B's six paragraphs (texts_x1201a.NEW), one brief per kind for all six, each
paragraph's sentences numbered P27-S1 and so on, with the paragraphs already in at Human High shown as context
(not to be read): the needed read, the read against his fixes, the fit read, from the briefs in tools/humanization.

  python3 articles/neuro-de-armoring/humanize/fix-20261108/x1201a/make_briefs_x1201a.py
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[4]
sys.path.insert(0, str(ROOT / 'tools' / 'humanization'))
sys.path.insert(0, str(HERE))
import sense_receipt as S  # noqa: E402
import texts_x1201a as T  # noqa: E402

TOOLS = ROOT / 'tools' / 'humanization'
HEADING = 'Part 1: THE SCIENCE, B. The "Overheating" CPU: Glutamate Excitotoxicity'
ORDER = ['p27', 'p28', 'p29', 'p30', 'p31', 'p32', 'p33', 'p34', 'p35']
MINE = ['p27', 'p30', 'p31', 'p32', 'p34', 'p35']
FOR = ('the reader learns what goes wrong with glutamate under stress and what each of the protocol\'s glutamate tools '
       '(NAC, zinc and magnesium, L-serine, agmatine, and D-serine for therapy sessions) does about it, so they know why '
       'each is in the protocol and when to use it')
WHAT = ('a self-help protocol for adults with trauma (PTSD, anxiety, numbness, fog) that uses supplements, a keto diet and '
        'iboga or mushroom microdoses; this is its science part, which says why each tool is in the protocol')
MOMENT = ('you are an adult with trauma who gets anxiety, rage and racing thoughts, reading the science part to understand '
          'why the protocol has you take NAC, magnesium, zinc and L-serine daily, agmatine as an option and D-serine for '
          'planned therapy sessions; you have just read that above a "red line" heart rate the reasoning brain goes offline')


def body(name):
    return (TOOLS / name).read_text(encoding='utf-8').split('\n---\n', 1)[1].lstrip('\n')


def text_block():
    out = []
    for k in ORDER:
        if k in MINE:
            out.append('[%s, TO READ]' % k.upper())
            out += ['%s-S%d: %s' % (k.upper(), n, s) for n, s in enumerate(S.sentences(T.plain(T.NEW[k])), 1)]
        else:
            out.append('[%s, context only, already done: don\'t read it]' % k.upper())
            out.append(T.plain(T.OLD[k]))
        out.append('')
    return '\n'.join(out).rstrip()


def main():
    lines = text_block()
    note = ('\n\n(This brief covers six paragraphs at once. Answer for each paragraph marked TO READ, under its label, in '
            'the shape asked; skip the context paragraphs. Answer briefly.)\n')
    briefs = {
        'needed': body('needed_read_brief.md')
        .replace('[one line: what the reader is about to do with this paragraph]', FOR)
        .replace('[the heading]', HEADING)
        .replace('[the paragraph, one sentence a line, numbered S1, S2, ...]', lines) + note,
        'his-fixes': body('his_fixes_brief.md')
        .replace('[one line: what the reader is about to do with it]', FOR)
        .replace('[the text, one sentence a line, numbered S1, S2, ...]', lines) + note,
        'fit': body('fit_read_brief.md')
        .replace('[one line: what kind of text this is, for whom, about what]', WHAT)
        .replace('[one line: who you are as its reader, and what you are doing or deciding as you read this part]', MOMENT)
        .replace('[the text, one line or sentence a line, numbered S1, S2, ...]', lines) + note,
    }
    for kind, b in briefs.items():
        for gap in ('[one line: what the reader is about to do', '[the heading]', '[the paragraph, one sentence',
                    '[the text, one', '[one line: what kind of text', '[one line: who you are'):
            assert gap not in b, (kind, gap)
        out = HERE / 'v1' / kind
        out.mkdir(parents=True, exist_ok=True)
        (out / 'BRIEF.txt').write_text(b, encoding='utf-8')
        print(kind, len(b))


if __name__ == '__main__':
    main()
