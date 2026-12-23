"""Record the final reader check required by R-payoff-first.

Run 'early_read.py init TEXT' to see the sentences and get a pending form.
Read the passage without the writer's commentary. At the opening and where
interest might lapse, ask what a reader would want to know. In the existing
connection note, identify what gives the reader that reason in time to care
about the next fact. A reader may understand a link without wanting the fact.
Keep any repair as small as the missing connection allows.
Read in sequence, including at paragraph breaks. Stop at a natural paragraph
boundary: what thought or problem has the actual paragraph given the reader,
and why were its details worth reading? Do not infer a purpose from a topic,
fluency, or an anticipated next paragraph. Record the literal payoff in the
connection note; if there is none, diagnose the gap before proceeding. A short
setup may earn its details with a specific question at its end; preserve sound
detail, rather than requiring an early question or a simplification.
For each sentence quote the
cue at which its relevance is apparent, then review the entire sentence in sentence_quotes, including every assumed referent,
not just the chosen cue. Compare any paraphrase in the note to the literal
sentence and check which words establish its referents at that point. If a
reader was consulted, record all their potentially material objections in a
separate findings JSON list before editing; preserve it across versions.
Copy that list into findings and give a resolution for each ID, with an exact
sentence and evidence from the revised text. Silence in a later review is not
a resolution. Use --findings FILE to compare against the separate record.
Then name the specific relation to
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

After a material reader-continuity miss, try a prospective read instead of
another whole-passage review. Run 'early_read.py show TEXT --before N' and
give only that prefix to a fresh reader, not the candidate or its rationale.
Record what the reader wants to know before revealing sentence N. When the
sentence introduces a means, obligation or otherwise unexpected step, ask
what purpose/question the reader has actually seen by its introduction and
what they can only infer from already knowing the explanation. Do not force a
transition if the purpose is evident. A satisfactory retrospective paraphrase
or a general "yes, it follows" is not evidence for that distinction. This is
a diagnostic trial, not a new universal gate or proof of informational
isolation: the caller must keep the unrevealed text outside the reader context.
"""
import argparse
import json
import pathlib
import re

from sense_receipt import sentences, sha256

SCHEMA = 'early-read-v2'


def template(text):
    return {'schema': SCHEMA, 'sha256': sha256(text), 'status': 'PENDING',
            'links': [['', ''] for _ in sentences(text)], 'cuts': '',
            'sentence_quotes': sentences(text), 'findings': [], 'resolutions': []}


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


def finding_problems(text, form, expected=None):
    """Keep recorded concerns and their dispositions distinct from the editor's verdict.

    A finding records the literal source prefix through the disputed sentence.
    A resolution quotes a whole current sentence and evidence visible by then.
    For a concern about a later passage, mark the source finding kind 'other'
    and cite the sentence at which the resolution becomes apparent. For a
    context concern, leaving the original disputed prefix unchanged is not
    a fix. This verifies traceability; the reader still judges whether the evidence
    actually resolves the concern.
    """
    findings, resolutions = form.get('findings'), form.get('resolutions')
    if not isinstance(findings, list) or not isinstance(resolutions, list):
        return ['supply findings and resolutions (empty only when there were none)']
    errors = []
    if expected is not None and (not isinstance(expected, list) or findings != expected):
        errors.append('reader findings changed or were omitted from the source record')
    by_id = {}
    for f in findings:
        if (not isinstance(f, dict) or not all(specific(f.get(k)) for k in
                ('id', 'prefix', 'quote', 'objection')) or
                f.get('kind', 'context') not in ('context', 'other') or
                not f['prefix'].endswith(f['quote']) or
                f['quote'] not in sentences(f['prefix']) or f['id'] in by_id):
            errors.append('invalid or duplicate source finding')
            continue
        by_id[f['id']] = f
    reviewed = set()
    parts = sentences(text)
    for r in resolutions:
        if not isinstance(r, dict) or not isinstance(r.get('id'), str) or r['id'] not in by_id or r['id'] in reviewed:
            errors.append('resolution must identify one recorded finding')
            continue
        ident = r['id']
        if (r.get('decision') not in ('fixed', 'dismissed') or
                not all(specific(r.get(k)) for k in ('sentence', 'evidence', 'reason')) or
                r['sentence'] not in parts):
            errors.append(ident + ': unresolved or missing literal resolution')
            continue
        # A repeated sentence needs a uniquely located occurrence, not a later explanation.
        if text.count(r['sentence']) != 1:
            errors.append(ident + ': identify a unique literal sentence')
            continue
        prefix = text[:text.index(r['sentence']) + len(r['sentence'])]
        if r['evidence'] not in prefix:
            errors.append(ident + ': evidence must be visible by the quoted sentence')
            continue
        f = by_id[ident]
        if r['decision'] == 'fixed' and f.get('kind', 'context') == 'context' and text.startswith(f['prefix']):
            errors.append(ident + ': the disputed wording and context are still unchanged')
            continue
        reviewed.add(ident)
    for ident in by_id.keys() - reviewed:
        errors.append(ident + ': reader objection has no accepted disposition')
    return errors


def problems(text, form, findings=None):
    errors = _version_errors(text, form)
    if errors:
        return errors
    if form.get('sentence_quotes') != sentences(text):
        errors.append('quote every literal sentence in order; no substituted paraphrase')
    errors.extend(finding_problems(text, form, findings))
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


def before(text, n):
    """Return the literal prefix before sentence N, without revealing N or later text."""
    parts = sentences(text)
    if type(n) is not int or not 1 <= n <= len(parts):
        raise ValueError('sentence number out of range')
    start = 0
    for s in parts[:n - 1]:
        start = text.index(s, start) + len(s)
    return text[:text.index(parts[n - 1], start)].rstrip()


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
    boundary = parser.add_mutually_exclusive_group()
    boundary.add_argument('--through', type=int, metavar='N')
    boundary.add_argument('--before', type=int, metavar='N',
                          help='show only the prefix before sentence N (no review form needed)')
    parser.add_argument('--findings', type=pathlib.Path, help='original reader findings JSON list, retained across drafts')
    args = parser.parse_args()
    try:
        text = args.text.read_text(encoding='utf-8').rstrip('\n')
        if args.mode == 'init':
            form = template(text)
            form['sentences_for_reference'] = sentences(text)
            if args.findings:
                form['findings'] = json.loads(args.findings.read_text(encoding='utf-8'))
            print(json.dumps(form, ensure_ascii=False, indent=2))
            return 0
        if args.mode == 'show' and args.before is not None:
            print(before(text, args.before))
            return 0
        if args.before is not None:
            parser.error('--before requires show')
        if not args.form:
            parser.error('check and show --through need FORM')
        form = json.loads(args.form.read_text(encoding='utf-8'))
        if args.mode == 'show':
            if args.through is None:
                parser.error('show needs --through N')
            print(through(text, form, args.through))
            return 0
        findings = json.loads(args.findings.read_text(encoding='utf-8')) if args.findings else None
        errors = problems(text, form, findings)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    if errors:
        print('\n'.join(errors))
        return 2
    print('Verified final review for %d sentences' % len(sentences(text)))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
