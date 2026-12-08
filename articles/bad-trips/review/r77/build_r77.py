"""Round 77 of the bad trips guide (turn 122, 2026-12-08, his "continue until you need me"): the whole guide as it stands
after five tested changes of my own wording, with two cards: his line on saving local numbers, which the next section says
again (a repeat card), and "Who to Contact", where my part reads AI in the web app in four forms (a teaching card).

Two checks run on the cards before the page is built (lessons bad-trips-2026-12-08a and e; his words of 2026-12-08 01:00: "you said u
did see some tells and you didn't bother with them tho?"):
  1. A teaching card names the checks of its tries (try_keys). A tell their forecasts named that is still in the text the
     card shows must have been tried: a check among those tries, made after the tell was first named, whose text no
     longer has the phrase. Naming it on the card is not enough.
  2. Every paragraph of mine a card proposes is run through tells_lint.py, a teaching card's try included (try_text).
     Each kind of flag is fixed, or the card's lint_ok says, kind by kind, why it stands (his own wording, a caution's
     items, a check of the version without it).

  python3 articles/bad-trips/review/r77/build_r77.py     (from the repo root)
"""
import hashlib, json, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parents[3]
ART = HERE.parents[1]
sys.path.insert(0, str(REPO / 'tools' / 'humanization'))
import suggestion_review as SR  # noqa: E402

ROUND = int(re.search(r'r(\d+)$', HERE.name).group(1))
MD_PATH = HERE / 'PAGE-R77.md'
MD = MD_PATH.read_text(encoding='utf-8')
BL = SR.blocks(MD)
MAP = json.loads((HERE / 'PAGE-R77-map.json').read_text(encoding='utf-8'))['map']


def P(bid, k=None):
    """The page index of B id BID's page block. A list B id has one page block per item, so for one of those, name the
    item (k) or use PALL. Round 23's card on Minimum Viable Integration spanned only its first item because this took the
    first by default (Joel, 2026-11-07 22:38 UTC: "i don't understand how you work, you want me to correct only that one
    line? ... why?")."""
    if k is None:
        if len(MAP[bid]) > 1:
            raise SystemExit('%s is a list of %d page blocks: name the item, P(%r, k), or take them all, PALL(%r)'
                             % (bid, len(MAP[bid]), bid, bid))
        k = 0
    return MAP[bid][k]


def PALL(bid):
    """Every page block of B id BID, in order (each item of a list)."""
    return list(MAP[bid])


def T(i):
    return BL[i]['text']


def whole(i):
    return {'block': i, 'start': 0, 'end': len(T(i))}


def span_of(i, quote):
    t = T(i)
    k = t.find(quote)
    if k < 0:
        raise SystemExit('quote not in block %d: %r\n  block: %r' % (i, quote, t[:300]))
    return {'block': i, 'start': k, 'end': k + len(quote)}


def cut_block(i):
    return {'block': i, 'before': T(i), 'after': ''}


def cut_words(i, quote):
    """Block i with QUOTE taken out, spacing tidied (a whole sentence, so no capital needs fixing)."""
    t = T(i)
    assert t.count(quote) == 1, (i, quote)
    after = t.replace(quote, '')
    after = re.sub(r'  +', ' ', after).strip()
    after = re.sub(r'\s+([.,;:])', r'\1', after)
    return {'block': i, 'before': t, 'after': after}


def replace_words(i, old, new):
    t = T(i)
    assert t.count(old) == 1, (i, old)
    return {'block': i, 'before': t, 'after': t.replace(old, new)}


TYPES = {
    'plain': {'label': 'Said plainly', 'about': 'AI lines said plainly, each with its reason, the way he fixes his own windows'},
    'structure': {'label': 'Structure', 'about': 'how the quick version and the long version split the guide, and where '
                  'a part goes'},
    'repeat': {'label': 'Said twice', 'about': 'a point the guide already makes elsewhere: one copy goes, the other stays'},
    'safety': {'label': 'Safety in one place', 'about': 'a caution or call-for-help line said in several places, or one '
               'that changes nothing a reader does'},
    'question': {'label': 'Your call', 'about': 'something only you can decide or know'},
    'sense': {'label': 'Says what it means', 'about': 'a term explained where it is first used, or a word that says '
              'what to do'},
    'belief': {'label': 'Your belief back', 'about': 'a sentence of your post that said why, cut in an earlier '
                'round, put back where it bears on what the reader does'},
    'method': {'label': 'Your method where it is used', 'about': 'a line the guide already has, put where the reader uses '
               'it in trouble (your METHOD-WHERE answer, round 28)'},
    'notes': {'label': 'Your notes, placed', 'about': 'what you sent in a comment, put where it belongs in the guide, '
              'as you sent it'},
    'typo': {'label': 'Typo', 'about': 'a word in your own paragraph spelled differently from how you spell it '
             'elsewhere, with the fix in place'},
    'boilerplate': {'label': 'Boilerplate', 'about': 'standard advice a model added that carries none of your method '
                    'and no safety point a reader needs, shown as the section would read without it (your round-32 '
                    'note)'},
    'quiz': {'label': 'Quiz', 'about': 'my reading of my own sentences, written before any Pangram check, for you '
             'to score (your suggestion of 2026-11-21)'},
    'addressee': {'label': 'Who is "you"?', 'about': 'a line that turns from the one tripping to the one helping, or back, '
                  'inside a section that speaks to the other (your note of 2026-12-07)'},
    'answer': {'label': 'Your answer, written in', 'about': 'what you told me in chat, fitted into the paragraph it belongs '
               'to and already in the guide: say if anything is off'},
    'teach': {'label': 'Teach me', 'about': 'a paragraph that reads AI in every wording I tried, whose shape many stuck paragraphs '
              'share: how you would say it teaches me how to say them (you asked for these on 2026-11-07)'},
}

CARDS = []


def card(**kw):
    CARDS.append(kw)


BLOB = 'https://github.com/u-dont-existDOTcom/joel-articles/blob/main/'
exec((HERE / 'cards_r77.py').read_text(encoding='utf-8'))


# Lessons bad-trips-2026-12-08a and e. Round 69's card said "I can't find any more AI tells here" about a try whose own
# forecasts named seven phrases of it as tells. Round 70's card named two tells "I still see" and had tried a fix for only
# one of them, and its try held a list of three and a paired negative that tells_lint.py flags. Joel, 2026-12-08 01:00:
# "so you didn't see the tells? overcompletion, list of 3... you said u did see some tells and you didn't bother with them
# tho?" So before the page is built: (1) a named tell still in a teaching card's text needs a tried fix; (2) my new
# paragraphs on any card are linted, and each kind of flag is fixed or answered in lint_ok.
import subprocess, tempfile, os  # noqa: E402
import named_tells as NT  # noqa: E402
_LEDGER = ART / 'humanize' / 'pangram-ledger.jsonl'


def _forecasts(keys):
    out = []
    for line in _LEDGER.read_text(encoding='utf-8').splitlines():
        if line.strip():
            r = json.loads(line)
            if r.get('type') == 'prediction' and r.get('key') in keys:
                out.append(r)
    return sorted(out, key=lambda r: r.get('at', ''))


def _lint(text):
    """{code: [sentence, ...]} from tells_lint.py for TEXT."""
    with tempfile.NamedTemporaryFile('w', suffix='.md', delete=False, encoding='utf-8') as f:
        f.write(text + '\n')
    r = subprocess.run([sys.executable, str(REPO / 'tools' / 'humanization' / 'tells_lint.py'), f.name],
                       capture_output=True, text=True)
    os.unlink(f.name)
    out, code = {}, None
    for ln in (r.stdout + r.stderr).splitlines():
        m = re.match(r'^-- (\S+)', ln)
        if m:
            code = m.group(1)
            out.setdefault(code, [])
        elif ln.startswith('   * ') and code and ln[5:].strip():
            out[code].append(ln[5:].strip())
    return {k: v for k, v in out.items() if v}


for _c in CARDS:
    _mine = [e['after'] for e in _c.get('edits', []) if e.get('after')] + [i['text'] for i in _c.get('inserts', [])] \
        + [r['text'] for r in _c.get('reads', []) if r.get('mine', True) and not r.get('kind', 'p').startswith('h')]
    # A teaching card shows its try in prose, where no edit carries it: it gives the try's own text as try_text, and that
    # is linted like any other paragraph of mine (round 70's try sat in "tested" and was never linted).
    _try = _c.pop('try_text', None)
    if _c.get('type') == 'teach' and not (_try or '').strip():
        raise SystemExit('%s: a teaching card gives the text of the try it shows as try_text, so it can be linted '
                         '(lesson bad-trips-2026-12-08e)' % _c['id'])
    if _try:
        _mine.append(_try)
    _ok = _c.pop('lint_ok', {})
    if _mine and not re.match(r'^\s*his own\b', _c.get('whose') or '', re.I):
        _flags = _lint('\n\n'.join(_mine))
        _open = {k: v for k, v in _flags.items() if len((_ok.get(k) or '').strip()) < 20}
        if _open:
            raise SystemExit('%s: tells_lint.py flags the text this card proposes, and the card answers none of these: %s. '
                             'Fix each, or give lint_ok={code: why it stands} (lesson bad-trips-2026-12-08e; Joel: "you said u '
                             'did see some tells and you didn\'t bother with them tho?")'
                             % (_c['id'], '; '.join('%s (%s)' % (k, v[0][:70]) for k, v in sorted(_open.items()))))
    if _c.get('type') != 'teach':
        _c.pop('try_keys', None)
        continue
    _keys = _c.pop('try_keys', None)
    if not _keys:
        raise SystemExit('%s: a teaching card names the checks of its tries (try_keys=[...]), so the tells their forecasts '
                         'named can be compared with the text it shows (lesson bad-trips-2026-12-08a)' % _c['id'])
    _shown = '\n'.join([T(sp['block']) for sp in _c.get('spans', [])] + [e['after'] for e in _c.get('edits', [])]
                       + [_c.get('tested') or ''])
    _fc = _forecasts(_keys)
    # The fix counts from the first time the tell was named: a try made after that whose text is without it. A forecast
    # that names the tell again after the fix was tried and did nothing (round 77: his list of three, reworded in hx2
    # and hx5, named again in hq2) does not ask for the same fix a second time.
    _bad, _first = [], {}
    for _k, _f in enumerate(_fc):
        for _tell, _ph in NT.left(_f.get('tells') or [], _shown):
            _first.setdefault(_ph, (_k, _tell))
    for _ph, (_k, _tell) in _first.items():
        if not any(not NT.left([_tell], _g.get('text') or '') for _g in _fc[_k + 1:]):
            _bad.append(_ph)
    if _bad:
        raise SystemExit('%s: the forecasts of its tries named these as AI tells, they are still in the text the card shows, '
                         'and no try made after they were first named is without them: %s. Try the fix before asking him (R-stuck-paragraph; lessons '
                         'bad-trips-2026-12-08a and e)' % (_c['id'], '; '.join('"%s"' % x for x in _bad)))


def marked(j, spans):
    t = T(j)
    for sp in sorted((x for x in spans if x['block'] == j), key=lambda x: -x['start']):
        t = t[:sp['start']] + '**' + t[sp['start']:sp['end']] + '**' + t[sp['end']:]
    return t


def cards_md(review):
    """The page's cards as text, for GitHub (he never gets sent to the JSON)."""
    types = review['types']
    out = ['# %s: every card' % review['title'], '',
           'The page\'s cards as text, in the order of the guide. Built %s from [the guide as it stands](%s), after every round answered so far. '
           'To answer, use the page; or write your answer under a card\'s name in a message to me.'
           % (review['built'], review['links']['guide']), '']
    out += [x for para in review.get('intro', []) for x in (para, '')]
    def placed(s):  # where the page shows the card: after card_after, else after its first span's block
        at = s.get('card_after')
        return at if at is not None else (s.get('spans') or [{'block': 0}])[0]['block']
    for s in sorted(review['suggestions'], key=lambda s: (s['type'] != 'structure', placed(s))):
        where = SR.where(BL, placed(s))
        out += ['## %s: %s (%s)' % (s['id'], s['title'], types[s['type']]['label']), '', '*%s*' % where, '']
        if s['advice'] == 'edit':
            blocks_ = sorted({sp['block'] for sp in s['spans']})
            out += ['**The paragraph%s now:**' % ('s' if len(blocks_) > 1 else ''), '']
            out += ['> %s\n' % marked(i, []) for i in blocks_] + ['']
            if s.get('reading'):
                out += ['**What Pangram read:** %s' % s['reading'], '']
            if s.get('tested'):
                out += ['**My tries, with what Pangram read:**', '', s['tested'], '']
            if s.get('sense'):
                out += ['**What a fresh reader found:** %s' % s['sense'], '']
            out += ['**Why it comes to you:** %s' % s['why'], '', '**My advice:** %s' % s['advice_note'], '']
            continue
        if s['advice'] == 'ask':
            q = re.sub(r'(?<!\n)\n(?!\n)', '  \n', s['question'])   # a line break in it stays one on GitHub
            out += ['**Question:** %s' % q, '', '**Why:** %s' % s['why'], '']
            if s.get('stays'):
                out += ['**Until you answer:** %s' % s['stays'], '']
            out += ['**My pick:** %s' % s['advice_note'], '']
            continue
        if s.get('reading'):
            out += ['**What Pangram read:** %s' % s['reading'], '']
        if s.get('tested'):
            out += ['**Pangram on the suggestion:** %s' % s['tested'], '']
        out += ['**What changes:** %s' % s['what'], '']
        for e in s.get('edits', []):
            out += ['**Now** (the words it changes in bold):', '', '> %s' % marked(e['block'], s['spans']), '']
            out += (['**How it would read:**', '', '> %s' % e['after'], ''] if e['after'] else
                    ['**How it would read:** this paragraph goes.', ''])
        for mv in s.get('moves', []):
            to = T(mv['before']).strip()
            out += [('**Moves** to the end of the section, just before its divider:' if to == '---' else
                     '**Moves** to just before "%s":' % SR.first_words(to)), '']
            out += ['> %s' % T(i) for i in mv['blocks']] + ['']
        for ins in s.get('inserts', []):
            if ins['kind'] == 'p':
                out += ['**New line**%s: %s' % (', linked to its section' if ins.get('href') else '',
                                                 '[%s](%s)' % (ins['text'], ins['href']) if ins.get('href') else ins['text']), '']
            else:
                out += ['**New heading** (%s, %s): %s' % (ins['kind'], ins.get('whose', 'the words are yours, from the heading it replaces'), ins['text']), '']
        out += ['**Why:** %s' % s['why'], '', '**What stays:** %s' % s['stays'], '',
                '**For you to weigh:** %s' % s['deciding'], '',
                '**My advice:** %s%s' % (s['advice_note'], ' (I\'d leave this one; it\'s here so you can overrule me.)'
                                         if s['advice'] == 'leave' else ''), '']
        if s.get('found_by'):
            out += ['*Found by: %s.*' % s['found_by'], '']
    return '\n'.join(out).replace('\n\n\n', '\n\n') + '\n'


def main():
    review = {
        'format': 'joel-suggestion-review-v1',
        'review_id': 'bad-trips-r77',
        'title': 'Bad Trips Guide, Round %d' % ROUND,
        'intro': INTRO,
        'git_file': 'articles/bad-trips/review/r77/REVIEW-R77.html',
        'article': {'file': 'articles/bad-trips/review/r77/PAGE-R77.md',
                    'sha256': hashlib.sha256(MD.encode('utf-8')).hexdigest()},
        'built': BUILT,
        # the whole guide, every block, as the page shows it (lesson romance-2026-11-22a)
        'whole': {'file': 'articles/bad-trips/review/r77/PAGE-R77.md',
                  'sha256': hashlib.sha256(MD.encode('utf-8')).hexdigest()},
        'links': {'guide': BLOB + 'articles/bad-trips/GUIDE-SO-FAR.md',
                  'guide_label': 'the guide as it stands',
                  'check': BLOB + 'articles/bad-trips/review/r77/REVIEW-R77.md',
                  'review': BLOB + 'articles/bad-trips/review/r77/REVIEW-R77.md'},
        'types': TYPES,
        'suggestions': CARDS,
    }
    # the doubled-percent check runs on this page too, a day before its start date (lesson bad-trips-2026-11-24t)
    probs = SR.check(review, BL) + SR.percent_problems(dict(review, built=SR.PERCENT_FROM))
    if probs:
        raise SystemExit('\n'.join(probs))
    (HERE / 'REVIEW-R77.json').write_text(json.dumps(review, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    page = SR.page(review, MD, BL)
    (HERE / 'REVIEW-R77.html').write_text(page, encoding='utf-8')
    (HERE / 'REVIEW-R77.artifact.html').write_text(SR.artifact_view(page), encoding='utf-8')
    (HERE / 'REVIEW-R77.md').write_text(cards_md(review), encoding='utf-8')
    print(len(CARDS), 'cards')


if __name__ == '__main__':
    main()
