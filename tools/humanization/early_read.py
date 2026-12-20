"""Record the final reader check required by R-payoff-first.

Run 'early_read.py init TEXT' to see the sentences and get a pending form.
Read the passage without the writer's commentary. At the opening and where
interest might lapse, ask what a reader would want to know. In the existing
connection note, identify what gives the reader that reason in time to care
about the next fact. A reader may understand a link without wanting the fact.
Keep any repair as small as the missing connection allows.
Read in sequence, including at paragraph breaks. For each sentence quote the
cue at which its relevance is apparent, then name the specific relation to
the preceding text or the reader's purpose. Consider only what is known by
that point. If it comes too late, repair the text and review the new version.
Describe the effect of cuts or moves on the links that remain, or the join
checked when no cuts were necessary. Mark the finished read PASS, then run
'early_read.py check TEXT FORM'. Meaning and timing are reader judgments.
Code verifies coverage and evidence, never a position or transition word.
For a step whose purpose may be unclear, enter its cue in the pending form.
Run 'early_read.py show TEXT FORM --through N' to read only through that
cue in sentence N. Before reading on, name in the connection note the fact
or question already visible that explains why this particular step helps.
The notes and ending stay hidden. Showing a cue never completes the review.
"""
import argparse
import json
import pathlib
import re

from sense_receipt import sentences, sha256

SCHEMA = 'early-read-v1'


def template(text):
    return {'schema': SCHEMA, 'sha256': sha256(text), 'status': 'PENDING',
            'links': [['', ''] for _ in sentences(text)], 'cuts': ''}


def specific(value):
    return (isinstance(value, str) and bool(re.search(r'\w', value))
            and value.strip().casefold() not in {'ok', 'yes', 'none', 'pass', 'clear', 'done',
                                                  'fail', 'pending', 'n/a', 'todo', 'checked'})


def _version_errors(text, form):
    if not isinstance(form, dict) or form.get('schema') != SCHEMA:
        return ['R-payoff-first: supply a final check made with early_read.py']
    if form.get('sha256') != sha256(text):
        return ['R-payoff-first: wording or order changed since the read. Check the new joins again.']
    return []


def _is_pair(pair):
    return isinstance(pair, list) and len(pair) == 2 and all(isinstance(v, str) for v in pair)


def _has_cue(sentence, cue):
    return cue in sentence and bool(re.search(r'\w', cue))


def problems(text, form):
    errors = _version_errors(text, form)
    if errors:
        return errors
    if form.get('status') != 'PASS':
        errors.append('final reading unresolved')
    if not specific(form.get('cuts')):
        errors.append('say which connection survived or was restored after proofreading')
    rows = form.get('links')
    parts = sentences(text)
    if not parts or not isinstance(rows, list) or len(rows) != len(parts):
        errors.append('give one [cue, connection] for each of the %d sentences in order' % len(parts))
    else:
        seen = {}
        for n, (s, pair) in enumerate(zip(parts, rows), 1):
            if not _is_pair(pair):
                errors.append('sentence %d needs [cue, connection]' % n)
                continue
            cue, note = (x.strip() for x in pair)
            if not _has_cue(s, cue):
                errors.append('sentence %d needs its own exact cue' % n)
            key = ' '.join(note.casefold().split())
            if not specific(note) or note == cue or (key in seen and seen[key] != s):
                errors.append('sentence %d needs its own specific connection' % n)
            seen[key] = s
    return ['R-payoff-first: ' + e for e in errors]


def through(text, form, n):
    """Show a pending or completed cue without disclosing the notes or the rest of the page."""
    errors = _version_errors(text, form)
    if errors:
        raise ValueError(errors[0])
    if form.get('status') not in ('PENDING', 'PASS'):
        raise ValueError('show needs a pending or completed review')
    parts = sentences(text)
    if type(n) is not int or not 1 <= n <= len(parts):
        raise ValueError('sentence number out of range')
    rows = form.get('links')
    if not isinstance(rows, list) or len(rows) != len(parts) or not _is_pair(rows[n - 1]):
        raise ValueError('sentence %d needs a [cue, connection] row' % n)
    cue = rows[n - 1][0].strip()
    target = parts[n - 1]
    if not _has_cue(target, cue):
        raise ValueError('sentence %d needs its own exact cue' % n)
    start = 0
    for s in parts[:n - 1]:
        start = text.index(s, start) + len(s)
    # Search only the requested sentence, even when a later one repeats the cue.
    return text[:text.index(target, start) + target.index(cue) + len(cue)]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode', choices=('init', 'check', 'show'))
    parser.add_argument('text', type=pathlib.Path)
    parser.add_argument('form', nargs='?', type=pathlib.Path)
    parser.add_argument('--through', type=int, metavar='N')
    args = parser.parse_args()
    try:
        text = args.text.read_text(encoding='utf-8').rstrip('\n')
        if args.mode == 'init':
            form = template(text)
            form['sentences_for_reference'] = sentences(text)
            print(json.dumps(form, ensure_ascii=False, indent=2))
            return 0
        if not args.form:
            parser.error('check and show need FORM')
        form = json.loads(args.form.read_text(encoding='utf-8'))
        if args.mode == 'show':
            if args.through is None:
                parser.error('show needs --through N')
            print(through(text, form, args.through))
            return 0
        errors = problems(text, form)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    if errors:
        print('\n'.join(errors))
        return 2
    print('Verified final review for %d sentences' % len(sentences(text)))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
