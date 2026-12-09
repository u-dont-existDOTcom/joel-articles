#!/usr/bin/env python3
"""section_checks.py - which sections of the guide have been checked whole in Pangram, and how they read (promise 45;
lesson bad-trips-2026-12-08l: "When Talk Turns to Harm", four paragraphs of his own that each read High alone, reads AI
100% as a section, and no check had held it whole).

A section is a heading and every block under it up to the next heading of any level, images and embeds left out. Its
words are counted on the text as Pangram gets it (humanize/h91-20261201/run.py, plain()). A check counts for a section
when the ledger's SHA-256 of the checked text, which is of its test file's markdown, is the section's as the guide has
it now. His own checks count too: humanize/h91-20261201/HIS-CHECKS.json holds the text he checked and what Pangram read,
matched with spaces at the ends of lines ignored (his of "When Talk Turns to Harm", 2026-12-08, left two).

  python3 articles/bad-trips/tools/section_checks.py                  the table (stdout), newest check per section
  python3 articles/bad-trips/tools/section_checks.py --texts BATCH    write TEST-sec<NN>.txt for every section of 50
                                                                      words or more with no whole check, and print their keys
  python3 articles/bad-trips/tools/section_checks.py --md FILE        write the table as a page he can read
"""
import argparse, hashlib, json, pathlib, re, sys

ART = pathlib.Path(__file__).resolve().parents[1]
H91 = ART / 'humanize' / 'h91-20261201'
sys.path.insert(0, str(H91))
import run  # noqa: E402

SKIP = ('image', 'hr', 'youtube', 'embed')


def sections():
    blocks = json.loads((ART / 'GUIDE-SO-FAR-blocks.json').read_text(encoding='utf-8'))
    out, cur = [], None
    for b in blocks:
        if re.fullmatch(r'h[1-6]', b['kind']):
            cur = {'id': b['id'], 'title': b['md'].lstrip('# ').strip(), 'md': [b['md']], 'body': 0}
            out.append(cur)
        elif cur is not None and b['kind'] not in SKIP:
            cur['md'].append(b['md'])
            cur['body'] += 1
    for n, s in enumerate(out, 1):
        s['n'] = n
        s['text'] = run.plain('\n\n'.join(s['md']) + '\n')
        s['words'] = len(s['text'].split())
        # the ledger hashes the test file as written (its markdown, without the final newline), not the plain text sent
        s['sha'] = hashlib.sha256('\n\n'.join(s['md']).encode('utf-8')).hexdigest()
    return out


def results():
    """sha256 of a checked text -> its newest result row of the ledger. Each result is also keyed by the plain words of
    its forecast's text (norm_sha), so a check of a section's words counts once the guide's copy carries links or bold:
    Pangram is sent plain text either way (the Microsomal Toxin Binder, 2026-12-09: checked plain, linked in the guide)."""
    out, texts = {}, {}
    for line in (ART / 'humanize' / 'pangram-ledger.jsonl').read_text(encoding='utf-8').splitlines():
        if not line.strip():
            continue
        r = json.loads(line)
        if r.get('type') == 'prediction' and r.get('text'):
            texts[r['id']] = r['text']
        if r.get('type') == 'result' and r.get('sha256'):
            out[r['sha256']] = r
            if r.get('prediction') in texts:
                out['plain:' + norm_sha(texts[r['prediction']])] = r
    return out


def norm_sha(text):
    """SHA-256 of a text's plain words, markup and spaces at line ends taken off: how his checks are matched. He checks
    plain text from the page; the guide has links and bold (his Who to Contact, 2026-12-09)."""
    sys.path.insert(0, str(ART.parents[1] / 'articles' / 'intentional-communities' / 'candidate' / 'fix-20261014'))
    from ptext import plain
    t = plain(text).replace('**', '')
    return hashlib.sha256(' '.join(t.split()).encode('utf-8')).hexdigest()


def his_checks():
    """normalized sha256 of a text he checked -> a result row in the ledger's shape."""
    f = H91 / 'HIS-CHECKS.json'
    out = {}
    for c in (json.loads(f.read_text(encoding='utf-8'))['checks'] if f.exists() else []):
        out[norm_sha(c['text'])] = dict(c, type='result', by='Joel')
    return out


def reading(r):
    w = r.get('windows')
    if isinstance(w, str):
        try:
            w = json.loads(w.replace("'", '"'))
        except Exception:
            return r.get('headline', '')
    wins = ' '.join('%s%s %s' % ('AI ' if x.get('label', '').startswith('AI') else '', x.get('confidence', ''), x.get('words', '')) for x in (w or []))
    ai = float(r.get('likelihood') or 0)
    head = 'Human' if r.get('headline') == 'Human Written' else 'AI %d%%' % round(ai * 100)
    return head + ': ' + wins


def high(r):
    w = r.get('windows')
    if isinstance(w, str):
        try:
            w = json.loads(w.replace("'", '"'))
        except Exception:
            return False
    return r.get('headline') == 'Human Written' and all(
        (x.get('label') == 'Human' and x.get('confidence') == 'High') or int(x.get('words') or 0) <= 1 for x in (w or []))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--texts')
    ap.add_argument('--md')
    a = ap.parse_args()
    secs, res, his = sections(), results(), his_checks()
    rows, todo = [], []
    for s in secs:
        r = res.get(s['sha']) or res.get('plain:' + norm_sha('\n\n'.join(s['md']))) or his.get(norm_sha('\n\n'.join(s['md'])))
        if s['body'] == 0:
            state = 'no text of its own'
        elif s['words'] < 50:
            state = 'under 50 words: Pangram\'s page takes 50 or more'
        elif not r:
            state = 'not checked whole'
            todo.append(s)
        else:
            state = ('High' if high(r) else 'below High') + ' | ' + reading(r) + (', his check' if r.get('by') else '') + ' | ' + (r.get('link') or '')
        rows.append((s, state))
    if a.texts:
        keys = []
        for s in todo:
            k = 'sec%02d' % s['n']
            (H91 / ('TEST-%s.txt' % k)).write_text('\n\n'.join(s['md']) + '\n', encoding='utf-8')
            keys.append(k)
        print(' '.join(keys))
        return 0
    lines = ['| # | Section | Words | Whole-section check |', '| --- | --- | --- | --- |']
    for s, state in rows:
        if ' | ' in state:
            verdict, rd, link = state.split(' | ')
            state = '%s: [%s](%s)' % (verdict, rd.split(': ', 1)[0] + ', ' + rd.split(': ', 1)[1] if ': ' in rd else rd, link)
        lines.append('| %d | %s | %d | %s |' % (s['n'], s['title'].replace('|', '/'), s['words'], state))
    n_high = sum(1 for _, st in rows if st.startswith('High'))
    n_low = sum(1 for _, st in rows if st.startswith('below High'))
    head = ('%d sections; %d checked whole and High, %d checked whole and below High, %d not checked whole yet, %d too short or '
            'with no text of their own.' % (len(rows), n_high, n_low, len(todo), len(rows) - n_high - n_low - len(todo)))
    if a.md:
        pathlib.Path(a.md).write_text('# The guide\'s sections, each checked whole\n\n' + head + ' A section is a heading and everything under it up to the next heading. '
                                      'A check counts only if its text is the section as the guide has it now, so a section that changes goes back to "not checked whole".\n\n'
                                      + '\n'.join(lines) + '\n', encoding='utf-8')
    print(head)
    if not a.md:
        print('\n'.join(lines))
    return 0


if __name__ == '__main__':
    sys.exit(main())
