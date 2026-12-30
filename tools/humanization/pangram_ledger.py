#!/usr/bin/env python3
"""pangram_ledger.py - one prediction ledger, budget counter and scorecard for every humanization lane (2026-10-20).

Joel, 2026-10-20 17:38 UTC: "can you make the scorecard and improvement work merged so that every humanization lane works on
that also, giving me its own scorecard (or brainstorm how to make this make more sense, i'm thinking individual article work
scorecards which should also feed into universal scorecard and optimization work?)". Until now the community lane kept
predictions in batch tables read by its own scorecard (which the hypnosis lane joined), and the Inner Child lane in one long
table; nothing counted tries. docs/PANGRAM-PRODUCTION-BUDGET-20261020.md asks every lane for an immutable prediction before
each call (scope, Human or AI, the tells behind it, the try number), the result after, every miss recorded with its cause,
a scorecard with rolling accuracy beside the always-AI and always-Human baselines and the boundary mix, and a tries count of
at most ten per paragraph lineage (more only on a trail, --trail: rules audit 2026-11-28, cards C05 and C07), two per
section and two per whole article. This tool does those things for any lane.

Each lane keeps one append-only file, `pangram-ledger.jsonl` in its folder (tools/humanization/pangram_lanes.json says where),
with one JSON object per line:
  {"type": "prediction", "id": ..., "lineage": "HG18-P3", "scope": "paragraph", "sha256": ..., "words": ..., "call": "Human",
   "chance": 0.8, "tells": [...], "human_tells": [...], "diagnosis": ..., "decides": ..., "try": 2, "detector": ...}
  {"type": "result", "prediction": ID, "verdict": "Human" | "AI" | "Mixed", "link": ..., "right": true, ...}
  {"type": "explain", "prediction": ID, "cause": ..., "note": ...}       (why a miss happened)
  {"type": "void", "prediction": ID, "reason": ...}                      (shown never to have been submitted)
Nothing is edited in place; a correction is a new line.

  python3 tools/humanization/pangram_ledger.py predict LEDGER --lineage L --scope paragraph --text FILE --call Human \\
      --chance 0.8 --tells "..." --human-tells "..." [--diagnosis "..."] [--decides "..."] [--key K] [--batch 467g]
  python3 tools/humanization/pangram_ledger.py result LEDGER --sha SHA --verdict Human --link URL [--ai-fraction F] [--shading S]
  python3 tools/humanization/pangram_ledger.py results LEDGER RESULTS.json      (a reader's {key: {headline, link, ...}})
  python3 tools/humanization/pangram_ledger.py explain LEDGER --sha SHA --cause CAUSE --note "..."
  python3 tools/humanization/pangram_ledger.py void LEDGER --sha SHA --reason "..."
  python3 tools/humanization/pangram_ledger.py status LEDGER [--lineage L]
  python3 tools/humanization/pangram_ledger.py check LEDGER ITEMS.json           (each text of a batch has its open prediction)
  python3 tools/humanization/pangram_ledger.py build [--lanes tools/humanization/pangram_lanes.json] [--universal OUT.md]

`predict` refuses (exit 2, with the rule) when: the call has no evidence (no tells and no human tells); the lineage has used
its tries (ten for a paragraph, pair, heading or sentence, whatever its scores, past which a try goes on only with --trail
saying why more checks help; two for a section, stretch or whole article); a submission of the
lineage has no result yet (recover it from Pangram's History, or `void` it if it was never sent); an earlier try of the
lineage failed and no diagnosis is given; the last two results of the lineage were misses and neither is explained (stop and
ask Joel on the marking page, with the paragraph in the whole article: "I can't find any more AI tells here; these are the
ones I fixed: ... can you help show me the tells I'm missing?", naming no human tells of your own (lesson
neuro-2026-12-07b); a human tell given as evidence quotes a phrase and says what a model would write in its place
(lesson neuro-2026-11-27g, tools/humanization/human_tells.md); or the
same text (same SHA-256) was already submitted in the lineage (read the cached result instead). A forecast is never a
reason to skip a check a rule requires, and the counter is the floor of the budget rule, not all of it: the rule's diagnosis
and stop conditions still need a person's judgment.

For new or edited model writing, predict needs --text and --early-read FILE (R-payoff-first).
The final reading is mandatory even when the broader --receipt is omitted.
Since the rules audit of 2026-11-28 `predict` prints a note, not a refusal, for a text of mine without its making-sense
receipt or with one whose check finds problems (card C02), a retry that changes more than 40% of the words of the try before
it or more than 20% of the lineage's best try with a Human window (card C01), and a text that reworks sentences which read
below High (card C14); a third try after two AI reads needs no tell panel (card C20). --receipt, --big-change, --first-fix
and --panel are optional and recorded when given. Notes go to stdout before the prediction's line, which stays the last.

`build` writes, for each lane, `SCORECARD.md` beside its ledger, with --universal one page over every lane, and with --rows
one JSON row per scored call for a dashboard page. Each lane's older records (Pangram 4.0, before the ledger) are read through its "legacy" sources and shown apart
from the ledger's rows, never pooled with them.
"""
import argparse, datetime, hashlib, json, pathlib, re, sys

REPO = pathlib.Path(__file__).resolve().parents[2]
LANES = REPO / 'tools' / 'humanization' / 'pangram_lanes.json'
CAPS = {'sentence': 10, 'heading': 10, 'paragraph': 10, 'pair': 10, 'section': 2, 'stretch': 2, 'article': 2}
# Rules audit 2026-11-28, cards C05 and C07 (approved, merged): "Up to ten tries per paragraph (his number), each past the
# first with a named reason and in the same direction; a worse reading alone doesn't stop it, a try with no reason does."
# His note on C05: "don't even try if you have no idea what you're doing, but if you're hot on the trail and just need more
# budget then the budget should be flexible ... you can also use more pangram calls if that would help you learn". So a
# paragraph-sized lineage has ten tries whatever right_track says (it stopped at six when its latest check read worse:
# lesson bad-trips-2026-11-20g, his "if your'e on the right track you should keep going"), and past ten a try goes on
# with --trail saying, in TRAIL_MIN characters or more, why more checks help.
TRAIL_SCOPES = ('sentence', 'heading', 'paragraph', 'pair')
TRAIL_MIN = 20


def cap_for(scope, detector=None):
    """The tries a lineage may use: CAPS, except a whole article or a stretch of one checked through a temporary Substack
    post, which has no cap (Joel, 2026-10-21 17:56 UTC, question 7 of the hypnosis questions page, "b": "Let Substack
    checks go past two, each with its prediction written first and run only when its result decides something"; those
    checks cost no credits). None means no cap; such a prediction must say what its result decides."""
    if scope in ('article', 'stretch') and 'substack' in (detector or '').lower():
        return None
    return CAPS.get(scope, 0)


def cap_text(scope, detector=None):
    c = cap_for(scope, detector)
    return 'unlimited (Substack)' if c is None else str(c)
CALLS = ('Human', 'AI')


def now():
    return datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')


def sha256(text):
    return hashlib.sha256(text.encode('utf-8')).hexdigest()


def read(ledger):
    p = pathlib.Path(ledger)
    if not p.exists():
        return []
    out = []
    for n, line in enumerate(p.read_text(encoding='utf-8').splitlines(), start=1):
        if line.strip():
            try:
                out.append(json.loads(line))
            except json.JSONDecodeError as e:
                raise SystemExit('%s line %d is not JSON: %s' % (ledger, n, e))
    return out


def append(ledger, rec):
    p = pathlib.Path(ledger)
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open('a', encoding='utf-8') as f:
        f.write(json.dumps(rec, ensure_ascii=False, sort_keys=True) + '\n')


def state(recs):
    """Each prediction with what later lines say about it: its result, explanation, voiding."""
    preds = {}
    for r in recs:
        if r.get('type') == 'prediction':
            preds[r['id']] = dict(r, result=None, explain=None, void=None)
    for r in recs:
        t, pid = r.get('type'), r.get('prediction')
        if t in ('result', 'explain', 'void') and pid in preds:
            preds[pid][t] = r
    return preds


def lineage_view(preds, lineage):
    """The lineage's predictions in order, without the voided ones."""
    return [p for p in preds.values() if p.get('lineage') == lineage and not p['void']]


def is_miss(p):
    return bool(p['result']) and p['result'].get('right') is False


def _norm(s):
    s = (s or '').translate(str.maketrans({'‘': "'", '’': "'", '“': '"', '”': '"', ' ': ' '}))
    return ' '.join(s.split())


def open_windows(recs, text, min_words=5):
    """E354 (Joel, 2026-11-04 14:41 UTC: "no the whole article doesn't decide, we need to first fix any windows we can see
    before we check the article"): the windows the latest check of each lineage showed reading AI, or Human at Low
    confidence, whose words are still in TEXT. Windows shorter than MIN_WORDS ("Dr.", "For H.") match anywhere, so they
    are left to their longer neighbours. Returns (lineage, label, confidence, window text) for each.

    Gate gut-2026-11-07a (Joel, 2026-11-06 23:59 UTC: "make sure you're fixing any paras or sections that test ai before
    you ask for whole articel checks"): a window a paragraph, section or stretch check read is cleared only by a later
    check of that kind; a whole-article check that reads the same words Human doesn't fix the smaller check that read
    them AI."""
    body, out = _norm(text), []
    done = [p for p in state(recs).values() if p['result'] and not p['void']]
    # in the order the checks were predicted (a correction line, appended later, belongs to its own prediction's place)
    order = {r.get('id'): n for n, r in enumerate(recs) if r.get('type') == 'prediction'}
    done.sort(key=lambda p: order.get(p.get('id'), 0))
    last = {}
    for p in done:
        last[p['lineage']] = p

    def bad(w):
        return str(w.get('label') or '').startswith('AI') or str(w.get('confidence') or '') == 'Low'

    def cleared(words, after, source):
        # a later check that read these words inside windows that are all Human at Medium or High; a smaller check's
        # window is cleared only by a later smaller check, never by a whole-article one (gate gut-2026-11-07a)
        for p in done[after:]:
            if source.get('scope') != 'article' and p.get('scope') == 'article':
                continue
            ws = [w for w in p['result'].get('windows') or [] if isinstance(w, dict) and w.get('text')]
            full, spans = '', []
            for w in ws:
                t = _norm(w['text'])
                start = len(full) + (1 if full else 0)
                full = (full + ' ' + t) if full else t
                spans.append((start, len(full), w))
            i = full.find(words)
            if i >= 0 and not any(bad(w) for s, e, w in spans if s < i + len(words) and e > i):
                return True
        return False

    for lineage, p in last.items():
        at = done.index(p) + 1
        for w in p['result'].get('windows') or []:
            if not isinstance(w, dict) or not w.get('text') or not bad(w):
                continue
            words = _norm(w['text'])
            if len(words.split()) >= min_words and words in body and not cleared(words, at, p):
                out.append((lineage, str(w.get('label') or ''), str(w.get('confidence') or ''), words))
    return out


def textless_after(recs, lineages):
    """Gate gut-2026-11-06c: the checks done after the latest check of any of LINEAGES whose results keep a window
    without its text (results recorded before every window's text was kept). One of them may have read an open window's
    words Human at Medium or High; with its windows' text added from Pangram's history as a correction line, E354 sees
    it."""
    done = [p for p in state(recs).values() if p['result'] and not p['void']]
    order = {r.get('id'): n for n, r in enumerate(recs) if r.get('type') == 'prediction'}
    done.sort(key=lambda p: order.get(p.get('id'), 0))
    last = {}
    for n, p in enumerate(done):
        if p['lineage'] in set(lineages):
            last[p['lineage']] = n
    if not last:
        return []
    first = min(last.values())
    return [p['id'] for p in done[first + 1:]
            if any(not (isinstance(w, dict) and w.get('text')) for w in (p['result'].get('windows') or []))]


def refusals(recs, rec, text=None, notes=None):
    """Why the budget rule (docs/PANGRAM-PRODUCTION-BUDGET-20261020.md) forbids this submission; empty means it may go.
    TEXT is the submission's text, when predict has it. NOTES, a list, takes what is said as a note, not a refusal."""
    notes = [] if notes is None else notes
    out = []
    # E354: an article check comes after every window the smaller checks showed is fixed, or named with why it stays
    if rec.get('scope') == 'article' and text is not None:
        # gate gut-2026-11-07a: an AI window a smaller check showed has to be fixed, and read Human in a later smaller
        # check, before the article goes to Pangram; --windows-ok can say why a Low window stays, never an AI one
        ai = [w for w in open_windows(recs, text) if w[1].startswith('AI')]
        if ai:
            out.append('%d window(s) a paragraph, section or stretch check read AI are still in this article: fix each one '
                       'until a check of its paragraph or section reads it Human, then check the article (gate '
                       'gut-2026-11-07a; Joel, 2026-11-06 23:59 UTC: "make sure you\'re fixing any paras or sections that '
                       'test ai before you ask for whole articel checks"); --windows-ok doesn\'t cover an AI window:\n    '
                       % len(ai) + '\n    '.join('%s: %s %s: "%s"' % (l, lab, c, t[:90] + ('...' if len(t) > 90 else ''))
                                                for l, lab, c, t in ai))
    if rec.get('scope') == 'article' and text is not None and not (rec.get('windows_ok') or '').strip():
        seen = open_windows(recs, text)
        if seen:
            out.append('%d window(s) an earlier check showed reading AI or Low are still in this article; fix them first, '
                       'or give --windows-ok saying for each why it stays (E354; Joel, 2026-11-04 14:41 UTC: "we need to first '
                       'fix any windows we can see before we check the article"):\n    ' % len(seen)
                       + '\n    '.join('%s: %s %s: "%s"' % (l, lab, c, t[:90] + ('...' if len(t) > 90 else ''))
                                       for l, lab, c, t in seen))
            later = textless_after(recs, {l for l, lab, c, t in seen})
            if later:
                out.append('before rewriting any of them, look for a later check of the same words (gate '
                           'gut-2026-11-06c): %d later check(s) keep windows without their text (%s%s); one that read '
                           'the words Human at Medium or High clears them once its windows\' text, from Pangram\'s '
                           'history, is added as a correction line'
                           % (len(later), ', '.join(later[:8]), ', ...' if len(later) > 8 else ''))
    if rec['call'] not in CALLS:
        out.append('the call must be Human or AI, not %r' % rec['call'])
    if rec.get('chance') is not None and not 0 <= rec['chance'] <= 1:
        out.append('the chance must be between 0 and 1')
    elif rec.get('chance') is not None and ((rec['call'] == 'AI' and rec['chance'] > 0.5)
                                            or (rec['call'] == 'Human' and rec['chance'] < 0.5)):
        # 2026-10-22 (Inner Child lane, turn 94): 30 of that lane's AI calls had recorded the confidence in the call (AI at
        # 0.9) where the ledger means the chance of a 100% Human result (0.1), which inverted its Brier score and calibration.
        out.append('the chance is of a 100% Human result, not the confidence in the call: a Human call needs at least 0.5 '
                   'and an AI call at most 0.5 (got ' + str(rec['chance']) + ' for a ' + rec['call'] + ' call)')
    if not rec.get('tells') and not rec.get('human_tells'):
        out.append('no evidence: name the AI tells in the actual words, and any human tells (something a model tends not to '
                   'write, found in his own writing, with what a model would write instead: tools/humanization/'
                   'human_tells.md; words a model wrote are never one, lesson neuro-2026-11-26a)')
    # lesson neuro-2026-11-27g: a human tell is something a model tends not to write, not any phrase of his; one that
    # names a phrase says what a model would write in its place (Joel, 2026-11-27 19:16 UTC: "\"it's the same kind of
    # thing\" isn't a human tell, ai can write that also ... post-ashwa is a human tell bc ai doesn't tend to reduce the
    # full name"). A long quote that only shows which paragraph of his is in the text names no phrase and passes.
    for h in rec.get('human_tells') or []:
        named = [a or b for a, b in re.findall(r'"([^"]{2,}?)"|\u201c([^\u201d]{2,}?)\u201d', h) if len((a or b).split()) <= 10]
        if named and not re.search(r'\ba model\b|\bmodels\b', h, re.I):
            out.append('human tell %r names a phrase without what a model would write in its place: a human tell is '
                       'something a model tends not to write, not any phrase of his; add "(a model writes ...)" or drop the '
                       'phrase (tools/humanization/human_tells.md; lesson neuro-2026-11-27g)' % h[:90])
    scope = rec['scope']
    # E218, E325 (Joel, 2026-11-02 20:38 UTC: "that should be done the free way to not waste my pangram credits"): a half,
    # a whole article or anything over 1,200 words is checked free in a temporary Substack draft, never through the API
    if 'api' in (rec.get('detector') or '').lower() and (scope in ('article', 'stretch') and (rec.get('words') or 0) > 1200
                                                       or (rec.get('words') or 0) > 1200) and not (rec.get('paid_ok') or '').strip():
        out.append('%d words through the API: a half, a whole article or anything over 1,200 words goes through a temporary '
                   'Substack draft and its secret preview link, free (E218, E325); --paid-ok only with his words' % (rec.get('words') or 0))
    # Joel, 2026-11-03 22:02 UTC: "we don't do whole article checks with pangram GUI ... i have a free route for those. you
    # can do a section check in the GUI tho, like 5-6 paragraphs or so". The contents lane checked the whole Nirvana post in
    # the web app six times on 2026-11-23 (about 930 of his credits) because only the API was refused here (toc-2026-11-23d).
    det = (rec.get('detector') or '').lower()
    if ('web app' in det or 'pangram.com' in det or re.search(r'\bgui\b', det)) and 'substack' not in det \
            and (scope == 'article' or (rec.get('words') or 0) > 1200) and not (rec.get('paid_ok') or '').strip():
        out.append('%s of %d words in the web app: a whole article, or anything over 1,200 words, is checked free on Substack '
                   '(the live post itself when it is the text, or a temporary draft and its secret preview link, which he '
                   'runs his extension on), never in the web app; a section of 5 or 6 paragraphs can go there '
                   '(toc-2026-11-23d; --paid-ok only with his words)' % ('a whole article' if scope == 'article' else 'a '
                                                                          + scope, rec.get('words') or 0))
    if scope not in CAPS:
        out.append('scope must be one of %s' % ', '.join(sorted(CAPS)))
        return out
    line = lineage_view(state(recs), rec['lineage'])
    if any(p['sha256'] == rec['sha256'] for p in line):
        out.append('this exact text (same SHA-256) was already submitted in lineage %s: read its result from the ledger or '
                   "Pangram's History instead of paying again" % rec['lineage'])
    out += blocks(recs, rec['lineage'], scope, rec.get('detector'), after_fix=rec.get('after_fix'), trail=rec.get('trail'))
    if cap_for(scope, rec.get('detector')) is None and not (rec.get('decides') or '').strip():
        out.append('a Substack check past the usual two tries must say what its result decides (--decides; Joel, '
                   '2026-10-21, question 7 b: "run only when its result decides something")')
    done = [p for p in line if p['result']]
    if done and done[-1]['result'].get('verdict') != 'Human' and not (rec.get('diagnosis') or '').strip():
        out.append('the last try of lineage %s read %s: give the specific diagnosis this try tests (what changed, why it should '
                   'help, what counts as better)' % (rec['lineage'], done[-1]['result'].get('verdict')))
    # Joel, 2026-11-04 10:01 UTC: "just work on one paragraph at a time so you can see whether your strat is working. i mean
    # you could go for a whole section if you feel confident, but then you'd still need to narrow it down to para level if it
    # doesn't work". The neuro de-armoring lane's round 2 tried its stretches a second time instead (E343).
    if scope in ('section', 'stretch') and done and done[-1]['result'].get('verdict') != 'Human' \
            and not (rec.get('narrowed') or '').strip() and not (rec.get('after_fix') or '').strip():
        out.append('the last try of %s %s read %s: narrow it to its paragraphs before trying it again, each paragraph checked '
                   'by itself (Joel, 2026-11-04: "you\'d still need to narrow it down to para level if it doesn\'t work"); '
                   'then give --narrowed with the paragraph lineages checked since' % (scope, rec['lineage'],
                                                                                    done[-1]['result'].get('verdict')))
    # Rules audit 2026-11-28, card C20 (approved): the refusal of a third try after two AI reads without --panel (E346)
    # goes; it counted reads. His words on the card (E361): "I do what i know works, and if it doesn't fix it, I just try
    # to find the next obvious thing that shoudl work". --panel is optional now and recorded when given.
    panel = (rec.get('panel') or '').strip()
    if panel and not (pathlib.Path(panel).is_file() or (REPO / panel).is_file()):
        notes.append('--panel %s: no such file (the PANEL.md that tell_panel.py summarize writes); recorded as given'
                     % panel)
    return out


def blocks(recs, lineage, scope, detector=None, after_fix=None, trail=None):
    """What stops any further submission in the lineage, whatever the text: the cap, a submission with no result, two
    unexplained misses in a row. DETECTOR is the new prediction's (a Substack check of an article has no cap).

    AFTER_FIX (what the fix changed) lets a section past its two tries take one more check of the whole section after a
    fix: Joel's answer to question 28 of the hypnosis guide, 2026-11-02 19:11 UTC, "28a" ("Yes, my default: one more check
    of the whole section after each fix, each with my prediction written first"). The new text is the fix in place, so it
    can't be a try already made (the SHA-256 check), and every other block still applies.

    TRAIL (rules audit 2026-11-28, cards C05 and C07) lets a sentence, heading, paragraph or pair lineage past its ten
    tries take one more: why more checks help, the trail it is on or the minimal pair it is learning from, in TRAIL_MIN
    characters or more. Its scores no longer decide the cap, and every other block still applies."""
    out = []
    line = lineage_view(state(recs), lineage)
    pending = [p for p in line if not p['result']]
    if pending:
        out.append('try %d of lineage %s (%s) has no result: recover it from the History, or void it if it was never sent'
                   % (pending[0]['try'], lineage, pending[0].get('key') or pending[0]['sha256'][:12]))
    cap = cap_for(scope, detector if detector is not None else (line[-1].get('detector') if line else None))
    trail = (trail or '').strip()
    # Cards C05 and C07 (approved): past ten, "if you're hot on the trail and just need more budget then the budget should
    # be flexible"; with no trail, "don't even try if you have no idea what you're doing" (his note on C05)
    on_trail = scope in TRAIL_SCOPES and len(trail) >= TRAIL_MIN
    if cap is not None and len(line) >= cap and not (scope == 'section' and (after_fix or '').strip()) and not on_trail:
        if scope in TRAIL_SCOPES:
            out.append('lineage %s has used its %d tries for a %s: a further try goes on with --trail "why more checks help: '
                       'the trail you\'re on, or the minimal pair you\'re learning from" (at least %d characters%s); with '
                       'no trail, don\'t test blind: stop, and ask Joel only for a decision that is his (rules audit '
                       '2026-11-28, cards C05 and C07; his note: "don\'t even try if you have no idea what you\'re doing, '
                       'but if you\'re hot on the trail and just need more budget then the budget should be flexible")'
                       % (lineage, cap, scope, TRAIL_MIN, '; the one given has %d' % len(trail) if trail else ''))
        else:
            out.append('lineage %s has used its %d tries for a %s: stop and ask Joel only for a decision that is his (a new '
                       'owner decision is needed); a fix that is yours, or that the article\'s own goals already call for '
                       '(a repeat cut, gate E378), goes on: for a section with a fix in it, give --after-fix (his answer '
                       '28a), or narrow it to its paragraphs (E343)%s'
                       % (lineage, cap, scope, '; --trail goes past the cap of a sentence, heading, paragraph or pair '
                                               'lineage only' if trail else ''))
    done = [p for p in line if p['result']]
    if len(done) >= 2 and all(is_miss(p) and not p['explain'] for p in done[-2:]):
        out.append('the last two predictions of lineage %s missed and neither is explained: stop and ask Joel on the marking page, in '
                   'the whole article ("I can\'t find any more AI tells here; these are the ones I fixed: ... can you help show me '
                   'the tells I\'m missing?"), naming no human tells of your own (lesson neuro-2026-12-07b)' % lineage)
    return out


def find(recs, sha=None, key=None, pid=None, open_only=False):
    preds = [p for p in state(recs).values() if not p['void']]
    if pid:
        preds = [p for p in preds if p['id'] == pid]
    if sha:
        preds = [p for p in preds if p['sha256'] == sha]
    if key:
        preds = [p for p in preds if p.get('key') == key]
    if open_only:
        preds = [p for p in preds if not p['result']]
    return preds[-1] if preds else None


def verdict_of(headline, windows=None, fraction_ai=None):
    """Human only for a 100% Human result, AI when every window is AI, Mixed otherwise.

    Pangram's headline is not enough: Nibbāna's second recheck (2026-10-23) said "Human Written" at 0.27% AI, with two AI
    windows on one paragraph (Joel: "nibbana recheck still has one tiny ai segment"). So an AI window, or an AI fraction
    that is not zero at four decimals, makes it Mixed whatever the headline says. The four decimals keep a one-window
    Human result through the API (fraction_ai about 1e-20, recorded as 0.0000) Human."""
    h = (headline or '').lower()
    # a window is "Label, Confidence" text or a {'label': ...} record (export_results.py and pangram_api.py results).
    # For a record, str(w) began "{'label': ..." and never matched, so the windows were ignored: a one-window
    # AI-Assisted result (fraction_ai 5e-12, the rest "assisted") was recorded as Human (gut r03, 2026-11-04)
    labels = [(w.get('label') if isinstance(w, dict) else str(w).split(',')[0]).strip().lower() for w in (windows or [])]
    if labels:
        ai = sum(l.startswith('ai') or l in ('a',) for l in labels)
        if ai == len(labels):
            return 'AI'
        if ai:
            return 'Mixed'
    if fraction_ai is not None:
        if fraction_ai >= 0.999:
            return 'AI'
        return 'Mixed' if round(fraction_ai, 4) > 0 else 'Human'
    if labels or h.startswith('human'):
        return 'Human'
    return 'AI' if h.startswith('ai') else 'Mixed'


def result_rec(p, verdict, link, extra):
    right = (p['call'] == 'Human') == (verdict == 'Human')
    rec = {'type': 'result', 'prediction': p['id'], 'at': extra.pop('at', None) or now(), 'sha256': p['sha256'],
           'verdict': verdict, 'link': link, 'right': right}
    rec.update({k: v for k, v in extra.items() if v is not None})
    return rec


# ---------- legacy records (before the ledger) ----------

def legacy_rows(src, lane):
    """Older records in a lane's own format, as rows: call, passed, right, chance, kind, batch, key."""
    path = REPO / src['path']
    if not path.exists():
        return []
    if src['kind'] == 'rows':
        data = json.loads(path.read_text(encoding='utf-8'))
        data = data['rows'] if isinstance(data, dict) and 'rows' in data else data
        out = []
        for r in data:
            if src.get('lane') and r.get('lane') != src['lane']:
                continue
            ch = r.get('chance')
            out.append(scored({'lane': lane, 'era': src.get('era', 'Pangram 4.0 (before the ledger)'), 'batch': r.get('batch'),
                               'key': r.get('text'), 'kind': r.get('kind') or 'unrecorded', 'call': r.get('mine'),
                               'chance': float(ch) if ch not in (None, '') else None, 'passed': bool(int(r.get('passed', 0)))},
                              bool(int(r.get('right', 0)))))
        return out
    if src['kind'] == 'table':  # | date | text | prediction | result | hit |
        out = []
        for line in path.read_text(encoding='utf-8').splitlines():
            if not line.startswith('| ') or line.startswith('| date') or re.match(r'^\|\s*-', line):
                continue
            cells = [c.strip() for c in line.strip().strip('|').split('|')]
            if len(cells) < 5:
                continue
            date, text, pred, res, hit = cells[0], cells[1], cells[2], cells[3], cells[4]
            if not re.match(r'(hit|miss)', hit, re.I) or re.match(r'not (checked|scanned)', res, re.I):
                continue
            low = pred.lower()
            call = ('Mixed' if re.search(r'\bai window|\bmixed|\bmostly human', low) else
                    'Human' if low.startswith('human') else 'AI' if low.startswith('ai') else 'Mixed')
            passed = bool(re.match(r'(100% human|human written|human\b)', res, re.I)) and '% ai' not in res.lower()[:12]
            kind = 'section' if re.search(r'\bsection\b|\bh1\b|\bh2\b', text, re.I) else ('paragraph' if re.search(
                r'\balone\b|\bparagraph\b|\bP\d', text) else 'unrecorded')
            out.append(scored({'lane': lane, 'era': src.get('era', 'Pangram 4.0 (before the ledger)'), 'batch': date,
                               'key': text[:80], 'kind': kind, 'call': call, 'chance': None, 'passed': passed},
                              hit.lower().startswith('hit')))
        return out
    raise SystemExit('unknown legacy kind %r' % src['kind'])


def scored(row, marked):
    """One rule for every lane: right when I said Human and the text read 100% Human, or said AI (a "Mixed" or "Human with
    an AI window" call counts as not 100% Human) and it didn't. A lane that marked a call differently keeps its mark in
    'marked' (the Inner Child table counted a Mostly Human result as a hit for a Human call; Joel's rule is that Mostly
    Human isn't a pass)."""
    row['right'] = (row['call'] == 'Human') == row['passed']
    if marked != row['right']:
        row['marked'] = marked
    return row


def ledger_rows(recs, lane):
    out = []
    for p in state(recs).values():
        if p['void'] or not p['result']:
            continue
        r = p['result']
        out.append({'lane': lane, 'era': r.get('detector') or p.get('detector') or 'unrecorded', 'batch': p.get('batch'),
                    'key': p.get('key') or p['sha256'][:12], 'kind': p['scope'], 'call': p['call'], 'chance': p.get('chance'),
                    'passed': r['verdict'] == 'Human', 'right': bool(r['right']), 'link': r.get('link'),
                    'lineage': p['lineage'], 'try': p.get('try'), 'cause': (p['explain'] or {}).get('cause'),
                    'explained': bool(p['explain']), 'words': p.get('words')})
    return out


# ---------- the numbers ----------

def stats(rows):
    n = len(rows)
    if not n:
        return {'n': 0}
    right = sum(r['right'] for r in rows)
    passed = sum(r['passed'] for r in rows)
    out = {'n': n, 'right': right, 'acc': right / n, 'pass_rate': passed / n, 'always_human': passed / n,
           'always_ai': (n - passed) / n, 'said_human': sum(r['call'] == 'Human' for r in rows) / n}
    ch = [r for r in rows if r.get('chance') is not None]
    if ch:
        base = sum(r['passed'] for r in ch) / len(ch)
        out['brier'] = sum((r['chance'] - r['passed']) ** 2 for r in ch) / len(ch)
        out['brier_base'] = sum((base - r['passed']) ** 2 for r in ch) / len(ch)
        out['n_chance'] = len(ch)
    return out


def pct(x):
    return '%.0f%%' % (100 * x)


def stat_cells(s):
    if not s.get('n'):
        return ['0', '-', '-', '-', '-', '-']
    brier = ('%.3f (base %.3f, %d)' % (s['brier'], s['brier_base'], s['n_chance'])) if 'brier' in s else '-'
    return [str(s['n']), '%d (%s)' % (s['right'], pct(s['acc'])), pct(s['always_ai']), pct(s['always_human']),
            pct(s['said_human']), brier]


HEAD = 'calls | right | always AI would be | always Human would be | I said Human | Brier (base-rate Brier, calls with a chance) |'


def table(title_col, groups):
    lines = ['| %s %s' % (title_col, HEAD), '|---' * 7 + '|']
    for name, rows in groups:
        lines.append('| %s | %s |' % (name, ' | '.join(stat_cells(stats(rows)))))
    return lines


def calibration(rows):
    ch = [r for r in rows if r.get('chance') is not None]
    if not ch:
        return []
    lines = ['| my chance of a 100% Human result | calls | mean chance | read Human |', '|---|---|---|---|']
    for lo in (0.0, 0.2, 0.4, 0.6, 0.8):
        b = [r for r in ch if lo <= r['chance'] < lo + 0.2 or (lo == 0.8 and r['chance'] == 1.0)]
        if b:
            lines.append('| %.1f to %.1f | %d | %.2f | %s |' % (lo, lo + 0.2, len(b), sum(r['chance'] for r in b) / len(b),
                                                              pct(sum(r['passed'] for r in b) / len(b))))
    return lines


def lane_page(lane, cfg, legacy, rows, recs):
    eras = []
    for r in legacy + rows:
        if r['era'] not in eras:
            eras.append(r['era'])
    out = ['# Pangram prediction scorecard: %s' % lane, '',
           'Built by `tools/humanization/pangram_ledger.py build` from `%s` (the ledger, one line per prediction, result and '
           'explanation) and the lane\'s records from before the ledger. A call is right when I said Human and Pangram read the '
           'text 100%% Human, or I said AI and it didn\'t. Detector versions are never pooled: Pangram 4.0 and 4.1 read the same '
           'text differently. "Always AI" and "always Human" are what saying the same thing every time would have scored.' % cfg['ledger'], '']
    out += ['## By detector version', ''] + table('version |', [(e, [r for r in legacy + rows if r['era'] == e]) for e in eras]) + ['']
    remarked = [r for r in legacy if 'marked' in r]
    if remarked:
        out += ['%d of the older calls are scored here differently from the lane\'s own marks (%d marked right there, %d '
                'marked wrong): this page uses one rule for every lane, where only a 100%% Human result is a pass and a "Mixed" or '
                '"Human with an AI window" call counts as not Human.' % (len(remarked), sum(r['marked'] for r in remarked),
                                                                       sum(not r['marked'] for r in remarked)), '']
    for e in eras:
        er = [r for r in legacy + rows if r['era'] == e]
        out += ['## %s' % e, '']
        recent = [('the latest 50', er[-50:]), ('the latest 100', er[-100:]), ('all', er)]
        out += table('window |', recent) + ['']
        kinds = []
        for r in er:
            if r['kind'] not in kinds:
                kinds.append(r['kind'])
        out += ['The boundary mix (what was checked; accuracy differs a lot between a paragraph and a section):', '']
        out += table('scope or kind |', [(k, [r for r in er if r['kind'] == k]) for k in kinds]) + ['']
        cal = calibration(er)
        if cal:
            out += ['Calibration:', ''] + cal + ['']
    if rows:
        misses = [r for r in rows if not r['right']]
        causes = {}
        for r in misses:
            causes.setdefault(r['cause'] or 'not explained yet', []).append(r)
        out += ['## Misses since the ledger (%d)' % len(misses), '']
        if causes:
            out += ['| cause | misses |', '|---|---|'] + ['| %s | %d |' % (c, len(v)) for c, v in
                                                      sorted(causes.items(), key=lambda x: -len(x[1]))] + ['']
            out += ['The latest:', '', '| check | lineage, try | said | read | cause |', '|---|---|---|---|---|']
            for r in misses[-15:]:
                out.append('| %s | %s, %s | %s | %s | %s |' % (('[%s](%s)' % (r['key'], r['link'])) if r.get('link') else r['key'],
                                                               r['lineage'], r['try'], r['call'],
                                                               'Human' if r['passed'] else 'AI or mixed',
                                                               r['cause'] or '**not explained yet**'))
            out.append('')
        st = state(recs)
        open_lines = {}
        for p in st.values():
            if not p['void']:
                open_lines.setdefault(p['lineage'], []).append(p)
        live = [(l, ps) for l, ps in open_lines.items() if not (ps[-1]['result'] and ps[-1]['result'].get('verdict') == 'Human')]
        if live:
            out += ['## Lineages still open (tries used of the cap)', '', '| lineage | scope | tries | last read |', '|---|---|---|---|']
            for l, ps in live:
                last = ps[-1]['result']
                out.append('| %s | %s | %d of %s | %s |' % (l, ps[-1]['scope'], len(ps), cap_text(ps[-1]['scope'], ps[-1].get('detector')),
                                                         last.get('verdict') if last else 'pending'))
            out.append('')
    else:
        out += ['## Since the ledger', '', 'No checks recorded in the ledger yet.', '']
    return '\n'.join(out) + '\n'


def universal_page(per_lane):
    out = ['# Pangram prediction scorecard: every lane', '',
           'Built by `tools/humanization/pangram_ledger.py build --universal` from each lane\'s ledger and older records '
           '(`tools/humanization/pangram_lanes.json` lists the lanes; each lane\'s own page has the detail). Rows are pooled only '
           'within one detector version, and the boundary mix is shown beside every pooled number, as the budget rule asks '
           '(`docs/PANGRAM-PRODUCTION-BUDGET-20261020.md`).', '']
    eras = []
    for lane, rows in per_lane:
        for r in rows:
            if r['era'] not in eras:
                eras.append(r['era'])
    for e in eras:
        out += ['## %s' % e, '']
        groups = [(lane, [r for r in rows if r['era'] == e]) for lane, rows in per_lane]
        groups = [g for g in groups if g[1]]
        out += table('lane |', groups + [('**all lanes**', [r for _, rs in groups for r in rs])]) + ['']
        out += ['The latest 100 calls of each lane:', '']
        out += table('lane |', [(lane, rs[-100:]) for lane, rs in groups]) + ['']
        kinds = {}
        for _, rs in groups:
            for r in rs:
                kinds.setdefault(r['kind'], []).append(r)
        out += ['The boundary mix over all lanes:', ''] + table('scope or kind |', sorted(kinds.items(), key=lambda x: -len(x[1]))) + ['']
    causes = {}
    for lane, rows in per_lane:
        for r in rows:
            if 'explained' in r and not r['right']:
                causes.setdefault(r['cause'] or 'not explained yet', []).append((lane, r))
    out += ['## What the misses say (since the ledger)', '']
    if causes:
        out += ['| cause | misses | lanes |', '|---|---|---|']
        for c, v in sorted(causes.items(), key=lambda x: -len(x[1])):
            out.append('| %s | %d | %s |' % (c, len(v), ', '.join(sorted({l for l, _ in v}))))
        out += ['', 'A cause that repeats becomes a check that runs before Pangram (a linter rule, a gate step or a predictor '
                'feature); a miss nobody can explain goes to Joel with the passage.', '']
    else:
        out += ['No misses recorded in a ledger yet.', '']
    return '\n'.join(out) + '\n'


# ---------- commands ----------

def changed_share(old, new):
    """The share of NEW's words that are new or changed against OLD, with sentences matched wherever they sit, so a moved
    sentence costs nothing and a sentence with one word changed costs one word (gate E361)."""
    import difflib
    sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
    import sense_receipt
    olds = [s.split() for s in sense_receipt.sentences(old)]
    total = changed = 0
    for s in sense_receipt.sentences(new):
        w = s.split()
        total += len(w)
        best = None
        for o in olds:
            sm = difflib.SequenceMatcher(a=o, b=w, autojunk=False)
            if best is None or sm.ratio() > best.ratio():
                best = sm
        if best is None or best.ratio() < 0.5:
            changed += len(w)
            continue
        changed += sum(j2 - j1 for tag, i1, i2, j1, j2 in best.get_opcodes() if tag in ('replace', 'insert'))
    return changed / total if total else 0.0


BIG_CHANGE = 0.4   # a retry that changes more of the try before it gets a note (card C01; it was refused, gate E361)
NEAR_MISS = 0.2    # a try that changes more of the lineage's best near miss gets a note (card C01; it was refused)


def below_high_words(windows):
    """The words of WINDOWS in a window that isn't Human at High confidence."""
    return sum((w.get('words') or 0) for w in windows if isinstance(w, dict)
               and not (str(w.get('label', '')).startswith('Human') and w.get('confidence') == 'High'))


def shown_likelihood(lk):
    """A result's AI likelihood as the web app shows it, in whole percent (None counts as 100%). Lesson
    bad-trips-2026-11-27i: the API (pangram_api.py) gives a Human text's likelihood unrounded, 1e-29 or 2e-31, so the
    tie that best_near_miss breaks on the words below High never happened, and on turn 73 a try with a Medium window
    (Beach Morning Glory's amounts, 2.6e-31, ddea8d92) ranked above the same paragraph's try that read High in every
    window (7e-29, 6bc70ed9), which is the turn-50 slip again through another door."""
    return 1.0 if lk is None else round(float(lk), 2)


def best_near_miss(line):
    """Lesson bad-trips-2026-11-19b: the try of the lineage that read best (lowest AI likelihood) among those with a Human
    window, or None. Joel's round-41 versions started from my first tries, each with a Human window (79% and 87% AI), and
    changed a word or two a reader could take two ways, checking after each; my later tries rewrote those near misses and
    read 100% AI. Between tries of the same likelihood, the one with fewer words in windows below Human High is the better:
    Pangram's likelihood for a Human text rounds to 0, so a later try that read Human High in every window tied an earlier
    one with a Medium window, and the near-miss rule measured a new try from the older, worse text (turn 50, 2026-11-20:
    niacin's side effects, b07 Human High after a07's Medium window). Since the rules audit of 2026-11-28 (card C01) it
    names the try sense_gate's note says to start from; nothing is refused for how far a try moves from it."""
    best = None
    for p in line:
        r = p.get('result') or {}
        ws = r.get('windows') or []
        if not p.get('text') or not any(isinstance(w, dict) and str(w.get('label', '')).startswith('Human') for w in ws):
            continue
        rank = (shown_likelihood(r.get('likelihood')), below_high_words(ws))
        if best is None or rank < best[1]:
            best = (p, rank)
    return best[0] if best else None


def right_track(line):
    """Lesson bad-trips-2026-11-20g: whether the lineage's latest checked try is its best so far (the lowest AI likelihood,
    then the fewest words below Human High, as best_near_miss ranks them) and has a Human window. It no longer decides the
    cap (rules audit 2026-11-28, cards C05 and C07: "a worse reading alone doesn't stop it"; his words, 2026-11-21:
    "pangram can be fickle so when you're not fully fixed yet you might go back and forth on pangram results"): a
    paragraph-sized lineage has ten tries whatever this says, and more on a trail (blocks). Kept as information."""
    done = [p for p in line if p.get('result')]
    if not done:
        return False
    def rank(p):
        r = p.get('result') or {}
        return (shown_likelihood(r.get('likelihood')), below_high_words(r.get('windows') or []))
    last = done[-1]
    ws = (last.get('result') or {}).get('windows') or []
    if not any(isinstance(w, dict) and str(w.get('label', '')).startswith('Human') for w in ws):
        return False
    return all(rank(last) <= rank(p) for p in done[:-1])


def sense_gate(a, text, sha, line, notes=None):
    """A text of mine before it goes to Pangram (gates E365, enforcing E362, and E361, as the rules audit of 2026-11-28
    left them): returns the refusals and adds the notes to NOTES, a list, when it is given. The making-sense read comes
    before every try; its receipt (--receipt, sense_receipt.py) is optional, and what a given receipt's check finds is a
    note (card C02). A retry that changes more than 40% of the words of the try before it, or more than 20% of the words of
    the lineage's best try with a Human window, gets a note (card C01). Refused still: a try that adds a word the linter
    flags as overused by AI (O12). Joel's own text (--his) and a text checked as it stands (--unchanged) get none of
    these."""
    if a.his or a.unchanged:
        return []
    notes = [] if notes is None else notes
    why = []
    sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
    import sense_receipt
    # Rules audit 2026-11-28, card C02 (approved; his note: "something like this already exists maybe merge"): the
    # making-sense read stays before every Pangram try, and no text is refused for lacking its receipt or for what the
    # receipt's check finds
    if not a.receipt:
        notes.append('the making-sense read comes before every try: read this text in its section, sentence by sentence, '
                     'for why the reader is reading it and how it follows from the one before, and fix what doesn\'t make '
                     'sense first; --receipt (tools/humanization/sense_receipt.py) can record that read, optional now '
                     '(gate E365; card C02)')
    else:
        try:
            receipt = json.loads(pathlib.Path(a.receipt).read_text(encoding='utf-8'))
        except (OSError, ValueError) as e:
            receipt = None
            notes.append('--receipt %s can\'t be read (%s); recorded as given (card C02)' % (a.receipt, e))
        if receipt is not None and text is None:
            # a check by --sha takes its text from the receipt, when the receipt is for that text
            if receipt.get('text_sha256') == sha:
                text = receipt.get('text', '')
            else:
                notes.append('making-sense receipt: the receipt is for another text (gate E365)')
        if receipt is not None and text is not None:
            notes.extend('making-sense receipt: ' + x for x in sense_receipt.check(text.rstrip('\n'), receipt))
    # Rules audit 2026-11-28, card C01 (approved): "you do whatever you need to do get it to read well" (2026-11-04). The
    # refusal of a retry that changes more than 40% of the try before it without --big-change (gate E361) is a note now.
    prev = next((r for r in reversed(line) if r.get('text')), None)
    if prev and text is not None and not a.big_change:
        share = changed_share(prev['text'], text)
        if share > BIG_CHANGE:
            notes.append('this try changes %d%% of the words of the try before it in the lineage (%s): good when fixing '
                         'what is unclear takes that; if not, fix the next part that doesn\'t make sense and keep what '
                         'helped (gate E361; Joel, 2026-11-05, on the movement paragraph he fixed with two words and a '
                         'move: "the problem was simply that you had the ideas out of their natural order"); --big-change '
                         'can say why, optional now (card C01)' % (round(share * 100), prev.get('id', '?')))
    # Card C01, his note: "usually it makes sense to focus on the most AI sentences first ... if i'm sure it wa sgood, i
    # keep going on that same strategy and try to find other things that are tripping pangram up before i re-assess if i
    # should change strat". The refusal of a try that changes more than 20% of the words of the lineage's best try with a
    # Human window (lesson bad-trips-2026-11-19b) goes; a note says where the next try starts.
    near = best_near_miss(line)
    if near and text is not None:
        share = changed_share(near['text'], text)
        if share > NEAR_MISS:
            notes.append('the best try of this lineage, %s, read with a Human window: start from it and fix what is unclear '
                         'in it, however many words that takes, the most AI sentences first (fixing one can make another '
                         'read better); while you\'re sure a fix was good for the reader, keep going that way and look for '
                         'what else trips Pangram before changing strategy. This try changes %d%% of its words (card C01; '
                         'lesson bad-trips-2026-11-19b)' % (near.get('id', '?'), round(share * 100)))
    # Lesson bad-trips-2026-11-20e: my try of his samsara paragraph added "the cycle of ordinary existence", a word the
    # linter flags (O12: overused by AI); he took it out and the paragraph read Human High ("removed the ai tell word
    # "ordinary" (it's on your linter right?)"). Rules audit 2026-11-28, card C11 (approved) and rule R-overused-words:
    # an overused word is read, not banned ("honestly is also ok sometimes just it's overused"); a word list only finds
    # candidates for a reader (R-rules-fit-capability). So a try that adds one gets a note, not a refusal.
    first = next((r for r in line if r.get('text')), None)
    if first and text is not None:
        added = sorted(set(w.lower() for w in O12.findall(text)) - set(w.lower() for w in O12.findall(first['text'])))
        if added:
            notes.append('this try adds %s, which AI overuses (O12; lesson bad-trips-2026-11-20e): unless it is the word '
                         'meant ("quietly" only for how something sounds), say the plain thing it stands for, or keep the '
                         'lineage\'s own word (rule R-overused-words)' % ', '.join('"%s"' % w for w in added))
    # Lesson hearthwork-2026-12-12b (way 72): Joel, 2026-12-12 20:04 UTC, after taking "hold psychological life" out of
    # card T5: "AI is always talking about holding, loading, bearing, weight, which words have weight, which things are
    # heavy, etc etc. A lot of mechanical metaphors." Whether a use is a metaphor is meaning, so the words are candidates
    # for my read (R-rules-fit-capability), noted on every try of mine that has them.
    if text is not None:
        found = sorted(set(m.lower() for m in MECH.findall(text)))
        if found:
            notes.append('this try has %s: if it is a mechanical metaphor (holding, carrying, bearing, loading, weight, '
                         'heaviness standing for meaning, importance or containing), say what is meant instead (way 72; '
                         'Joel, 2026-12-12: "AI is always talking about holding, loading, bearing, weight ... A lot of '
                         'mechanical metaphors")' % ', '.join('"%s"' % w for w in found))
    # Way 76 (lesson hearthwork-2026-12-14a): Joel, 2026-12-14 17:41 UTC, cutting "That explanation fails twice" that ten
    # tries of mine kept: "cut the foreshadowing and overcompletion redundancy ... you don't have a rule about redundancy or
    # what? i know you do". A line that announces what is coming is noted on every try of mine that has one.
    if text is not None:
        fore = sorted(set(m.group(0).lower() for m in FORESHADOW.finditer(text)))
        if fore:
            notes.append('this try announces what is coming (%s): cut it first, and change a later paragraph that leans on '
                         'it rather than keep it (way 76; Joel, 2026-12-14: "cut the foreshadowing and overcompletion '
                         'redundancy")' % ', '.join('"%s"' % w for w in fore))
    # GPT 6.3 Astra, asked in Joel's ChatGPT chat on 2026-12-15 how its first try passed a paragraph ten tries of mine had
    # left at Human Medium: "For repeated Medium results, compare your attempts and identify what you've never changed.
    # Your ten versions varied the wording considerably while preserving essentially the same narrative entrance." So once a
    # lineage has four checked tries, a try that keeps what every one of them kept (the same first words, the same runs of
    # five words) is noted with what never changed (lesson hearthwork-2026-12-15d).
    if text is not None and notes is not None:
        kept = never_changed([p.get('text') for p in (line or []) if p.get('result') and p.get('text')] + [text])
        if kept:
            notes.append('every checked try of this lineage, and this one, keeps %s: when tries keep landing short of High, '
                         'change what has never changed, often the way in (lesson hearthwork-2026-12-15d; GPT 6.3 Astra, '
                         '2026-12-15: "compare your attempts and identify what you\'ve never changed")' % kept)
    # Way 61 (his_fixes_brief.md; Joel, 2026-12-08: "pangram doesn't like super short sentences like 2-3 words or so") said
    # to mark them; nothing ran it, and the Hearthwork lane's tries went on using them ("Slow everything down.", "It's
    # simple.") until his card answer of 2026-12-12 17:29 UTC: "already told you not to use 3 word sentences". So a try of
    # mine with one is refused; --short-ok says why one stays (lesson hearthwork-2026-12-12a).
    if text is not None and not (getattr(a, 'short_ok', None) or '').strip():
        short = short_sentences(text)
        if short:
            why.append('a sentence of one to three words beside other sentences, or a colon before three words or fewer: %s. '
                       'Join each to the sentence beside it (way 61; Joel, 2026-12-12 17:29 UTC: "already told you not to use '
                       '3 word sentences"); --short-ok says why one stays' % '; '.join('"%s"' % x for x in short))
    # Joel, 2026-12-15 15:48 UTC, after fixing card T13 "on 1st try, just needed some disambiguation" where ten tries of
    # mine had changed wording around Pangram's AI windows: "the way a human does it, we give the task to the writer, then
    # we look at it, then we fix the problems we find. sounds obvious. are you doing that?" R-start-from-near-miss said to
    # fix everything a reader could take two ways, checked by judgment alone. So a try after a checked try of its lineage
    # says first what a reader of that try finds (what it could take two ways, what is vague, repeated or unconnected)
    # and how this try fixes each, or why none is left (lesson hearthwork-2026-12-15b).
    if text is not None and any(p.get('result') for p in (line or [])) and now()[:10] >= READER_FROM:
        reader = (getattr(a, 'reader', None) or '').strip()
        if len(reader) < READER_MIN:
            why.append('this try follows a checked try of its lineage: read that try as a reader first and say with '
                       '--reader (at least %d characters) what it could take two ways, what is vague, repeated or '
                       'unconnected, and how this try fixes each, or why nothing is left (R-start-from-near-miss; Joel, '
                       '2026-12-15: "we give the task to the writer, then we look at it, then we fix the problems we '
                       'find")' % READER_MIN)
    return why


READER_FROM, READER_MIN = '2026-12-15', 40


def never_changed(texts, n=5, min_tries=5):
    """What every text kept, once there are MIN_TRIES of them (four checked tries and the new one): the same first words
    (the longest shared opening of at least three words) and up to three runs of N words found in all. '' when nothing."""
    texts = [t for t in texts if t]
    if len(texts) < min_tries:
        return ''
    toks = [re.findall(r"[\w’']+", _norm(t).lower()) for t in texts]
    out, k = [], 0
    while all(len(x) > k for x in toks) and len(set(x[k] for x in toks)) == 1:
        k += 1
    if k >= 3:
        out.append('the opening "%s"' % ' '.join(toks[0][:k]))
    grams = None
    for x in toks:
        g = set(tuple(x[i:i + n]) for i in range(len(x) - n + 1))
        grams = g if grams is None else grams & g
    runs = [' '.join(g) for g in sorted(grams or [], key=lambda g: toks[0].index(g[0]) if g[0] in toks[0] else 0)]
    runs = [r for r in runs if not (k >= 3 and r in ' '.join(toks[0][:k]))][:3]
    if runs:
        out.append('the words ' + ', '.join('"%s"' % r for r in runs))
    return ' and '.join(out)


def short_sentences(text):
    """The sentences of one to three words in TEXT that stand beside other sentences, and any colon followed by three words
    or fewer at a sentence's end (way 61). A leading item label ("3. Full Hearthwork.") is not one."""
    t = re.sub(r'\[([^\]]+)\]\([^)]*\)', r'\1', text)
    t = re.sub(r'[*_`>#]', '', t).replace('\u2019', "'")
    t = re.sub(r'^\s*\d+\.\s+[^.!?\n]{1,60}[.!?]\s*', '', t.strip())
    parts = [x for x in re.split(r'(?<=[.!?])["\u201d\')]*\s+', t) if x.strip()]
    if len(parts) < 2:
        return []
    out = [x.strip() for x in parts if 1 <= len(re.findall(r"[A-Za-z0-9']+", x)) <= 3]
    out += [m.strip() for m in re.findall(r':\s+([^:.!?]+[.!?])', t) if 1 <= len(re.findall(r"[A-Za-z0-9']+", m)) <= 3]
    return out


O12 = re.compile(r"\b(ordinary|regular|boring|everyday|mundane|quietly)\b", re.I)
# Way 76: candidates for a line that announces what is coming (Joel, 2026-12-14 17:41 UTC); a reader judges each.
FORESHADOW = re.compile(r"\b(?:fails? (?:twice|in two ways)|for (?:two|three|several) reasons|(?:two|three) (?:problems|reasons|things|ways) (?:with|to|here)|here(?:\x27|\u2019)s why|let me explain|as we(?:\x27|\u2019)ll see)\b", re.I)
# Way 72: candidates for a mechanical metaphor (Joel, 2026-12-12 20:04 UTC); a reader judges each.
MECH = re.compile(r"\b(hold(?:s|ing)?|held|carr(?:y|ies|ying|ied)|bear(?:s|ing)?|load(?:s|ed|ing)?|load-bearing|weight(?:s|y|ier)?|heav(?:y|ier|iest|ily))\b", re.I)


def fixed_windows(recs, text, min_words=6):
    """Gate E368: the sentences TEXT reworks that sat in a window reading below High in an earlier check (AI at any
    confidence, or Human at Low or Medium; windows under MIN_WORDS, the splits at "Dr." or "For H.", are left out): a
    window sentence TEXT no longer has word for word but has a close version of (the same sentence reworked, ratio 0.6 or
    more). Returns [(prediction id, label, confidence, the old sentence, its new version)]."""
    import difflib
    sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
    import sense_receipt
    new = [(s, _norm(s)) for s in sense_receipt.sentences(text)]
    have = {n for s, n in new}
    out, seen = [], set()
    for r in recs:
        if r.get('type') != 'result':
            continue
        for w in r.get('windows') or []:
            if not isinstance(w, dict) or len((w.get('text') or '').split()) < min_words:
                continue
            label, conf = str(w.get('label') or ''), str(w.get('confidence') or '')
            if not (label.startswith('AI') or conf in ('Low', 'Medium')):
                continue
            for s in sense_receipt.sentences(w['text']):
                old = _norm(s)
                if old in have or old in seen or len(old.split()) < 4:
                    continue
                best, score = None, 0.0
                for t, n in new:
                    m = difflib.SequenceMatcher(None, old, n)
                    if m.real_quick_ratio() >= 0.6 and m.quick_ratio() >= 0.6 and m.ratio() > score:
                        best, score = t, m.ratio()
                if best is not None and score >= 0.6:
                    seen.add(old)
                    out.append((r.get('prediction'), label, conf, s, best))
    return out


def first_fix_gate(a, recs, text, notes=None):
    """Gate E368 as the rules audit of 2026-11-28 left it (card C14): refuses nothing, and returns []. A text of mine that
    reworks a sentence which read below High gets a note in NOTES (a list, when given) naming those sentences, with what
    his fixes did first: the payoff moved up, sentences joined where the stretch reads choppy, the accurate word for the
    thing. --first-fix is optional, and recorded when given, in place of the note. Joel's own text (--his) and a text
    checked as it stands (--unchanged) get none."""
    # Rules audit 2026-11-28, card C14 (approved): no "payoff: ...; join: ...; plain: ..." declaration is required (nor
    # lesson bad-trips-2026-11-20c's "none moved" check of it). His words on the card: "on the last span it was obviously
    # the same issue as always, payoffs coming too late for the reader ... why did you not check the same issue i always
    # fix?" (2026-11-05), and later "it's not about using the same word. it's about using a word that's accurate".
    if a.his or a.unchanged or text is None or notes is None or (a.first_fix or '').strip():
        return []
    hits = fixed_windows(recs, text)
    if hits:
        shown = '; '.join('"%s" (%s %s, %s)' % (old[:70], label, conf, pid) for pid, label, conf, old, new in hits[:3])
        notes.append('this text reworks sentences that read below High before: %s%s. First check where each changed '
                     'sentence\'s payoff lands and move it up; join sentences only where the stretch reads choppy; use the '
                     'accurate, natural word for the thing, never one picked to get past Pangram (gate E368; card C14); '
                     '--first-fix can say what you did, optional now'
                     % (shown, ' and %d more' % (len(hits) - 3) if len(hits) > 3 else ''))
    return []


HUMANIZED = re.compile(r'^\s*(?!(?:none|no|not|nothing|n/?a)\b)\S.{19,}', re.I | re.S)


def humanized_gate(a, text):
    """Gate neuro-2026-11-07c (Joel, 2026-11-07 11:58 UTC: "I'm sure whatever you wrote reads AI, it always does, you don't
    even need to check it to know that it will, unless you actually tried to make it sound human first, make sure that's a
    rule to avoid wasting check times"): a text of mine goes to Pangram only after a pass meant to make it read human,
    which --humanized names. A draft written for its content alone (a science correction, a first draft) is assumed to
    read AI and is not checked. Joel's own text (--his) and a text checked as it stands (--unchanged) need none."""
    if a.his or a.unchanged or text is None:
        return []
    if a.humanized and HUMANIZED.match(a.humanized):
        return []
    return ['this text of mine has not been through a pass meant to make it read human: say with --humanized what that '
            'pass did to this text (where each payoff now leads, which short sentences were joined, which plain words came '
            'back, which terms are explained where they are first used, any of his moves from SKILL.md). A draft written '
            'for its content alone, such as a science correction, reads AI, so checking it spends a check to learn nothing: '
            'humanize it first (gate neuro-2026-11-07c; Joel, 2026-11-07 11:58 UTC: "I\'m sure whatever you wrote reads AI, '
            'it always does, you don\'t even need to check it to know that it will, unless you actually tried to make it '
            'sound human first")']


HIS_OWN = re.compile(r'^\s*his own\s*:\s*\S.{8,}', re.I | re.S)


def provenance_gate(a):
    """Gate E373 (Joel, 2026-11-06 17:30 UTC: "'my words' for an AI article, are not my words, unless those were human
    before we started humanizing (i.e if i wrote that myself inside an ai article) otherwise it's AI words that i
    humanized"): --his is for what Joel wrote himself, "his own: what and where". His version of a model's text, and the
    published text of an article a model drafted, are checked as they stand with --unchanged; a change of mine to either
    is a text of mine, read for sense before its check (its receipt optional since the rules audit of 2026-11-28, card
    C02)."""
    why = []
    if a.his and not HIS_OWN.match(a.his):
        why.append('--his is only for what Joel wrote himself, before any humanizing: say "his own: what and where". His '
                   'version of a model\'s text, and an article\'s published text where a model drafted it, are AI words he '
                   'humanized, not his words (gate E373; Joel, 2026-11-06 17:30 UTC: "\'my words\' for an AI article, are '
                   'not my words, unless those were human before we started humanizing"): check them as they stand with '
                   '--unchanged "what and where", and a change of mine as a text of mine, read for sense first')
    if a.his and a.unchanged:
        why.append('give --his or --unchanged, not both')
    if a.unchanged and len(a.unchanged.strip()) < 10:
        why.append('--unchanged: say what the text is and where it stands (the article as it has it now, or his version as '
                   'he sent it on a card)')
    return why


def final_read(a, text):
    """Return evidence and refusals. A hash alone cannot establish sentence coverage."""
    if a.his or a.unchanged:
        return None, []
    sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
    import early_read
    if text is None or not a.early_read:
        return None, ['R-payoff-first: give --text FILE and --early-read FORM for the final wording (early_read.py)']
    try:
        form = json.loads(pathlib.Path(a.early_read).read_text(encoding='utf-8'))
    except (OSError, ValueError) as exc:
        return None, ['cannot read --early-read: %s' % exc]
    try:
        findings = json.loads(pathlib.Path(a.reader_findings).read_text(encoding='utf-8')) if getattr(a, 'reader_findings', None) else None
    except (OSError, ValueError) as exc:
        return None, ['cannot read --reader-findings: %s' % exc]
    errors = early_read.problems(text, form, findings)
    if isinstance(form, dict) and form.get('findings') and findings is None:
        errors.append('R-payoff-first: supply --reader-findings with the independently captured concerns')
    return form, errors


def cmd_predict(a):
    recs = read(a.ledger)
    text = None
    if a.text:
        # Hashed as Pangram reads it: the box holds the text without the file's final newline, and the page helpers
        # check that SHA-256 before the click (2026-11-05: two batches' predictions had hashed the newline too).
        text = pathlib.Path(a.text).read_text(encoding='utf-8').rstrip('\n')
        sha, words = sha256(text), len(text.split())
    else:
        sha, words = a.sha, a.words
    if not sha:
        raise SystemExit('give --text FILE (preferred) or --sha')
    line = lineage_view(state(recs), a.lineage)
    notes = []   # rules audit 2026-11-28: what used to refuse a try and still helps the worker, said as a note
    gate = provenance_gate(a) + humanized_gate(a, text) + sense_gate(a, text, sha, line, notes) \
        + first_fix_gate(a, recs, text, notes)
    form, problems = final_read(a, text)
    gate.extend(problems)
    if form and isinstance(form, dict) and isinstance(form.get('findings'), list):
        for prior in recs:
            if prior.get('type') == 'prediction' and prior.get('lineage') == a.lineage:
                for finding in (prior.get('early_read') or {}).get('findings', []):
                    if finding not in form.get('findings', []):
                        gate.append('R-payoff-first: prior reader finding missing: ' + finding['id'])
    if gate:
        show_notes(notes)
        print('REFUSED: ' + '\n  '.join(gate), file=sys.stderr)
        return 2
    rec = {'type': 'prediction', 'id': '%s#%d' % (a.lineage, len(state(recs)) + 1), 'at': now(), 'lineage': a.lineage,
           'scope': a.scope, 'sha256': sha, 'words': words, 'call': a.call, 'chance': a.chance, 'tells': a.tells or [],
           'human_tells': a.human_tells or [], 'diagnosis': a.diagnosis, 'decides': a.decides, 'key': a.key, 'batch': a.batch,
           'detector': a.detector, 'shading_expected': a.shading_expected, 'emulate_share': a.emulate_share,
           'after_fix': a.after_fix, 'paid_ok': a.paid_ok, 'narrowed': a.narrowed, 'panel': a.panel,
           'windows_ok': a.windows_ok, 'try': len(line) + 1, 'his': a.his, 'unchanged': a.unchanged, 'receipt': a.receipt,
           'big_change': a.big_change, 'first_fix': a.first_fix, 'humanized': a.humanized, 'trail': a.trail, 'reader': getattr(a, 'reader', None),
           'text': text.rstrip('\n') if text is not None and len(text) < 20000 else None}
    if form:
        rec['early_read'] = {k: form[k] for k in ('schema', 'sha256', 'status', 'links', 'cuts',
                                                  'sentence_quotes', 'findings', 'resolutions')}
    if a.scope == 'article' and text is None:
        raise SystemExit('an article check needs --text: its windows are compared with what the earlier checks showed (E354)')
    why = refusals(recs, rec, text, notes)
    show_notes(notes)
    if why:
        print('REFUSED: ' + '\n  '.join(why), file=sys.stderr)
        return 2
    append(a.ledger, {k: v for k, v in rec.items() if v not in (None, [], '')})
    of = cap_text(a.scope, a.detector)
    if a.scope in TRAIL_SCOPES and of.isdigit() and rec['try'] > int(of):
        of += ' (past them on its trail: cards C05, C07)'
    print('%s: try %d of %s for %s (%s), predicted %s%s' % (rec['id'], rec['try'], of, a.lineage, a.scope, a.call,
                                                          '' if a.chance is None else ' at %.2f' % a.chance))
    return 0


def show_notes(notes):
    """Print each note, on stdout before the prediction's line, which stays the last line there (lane scripts read it)."""
    for n in notes:
        print('NOTE (a note, not a refusal): ' + n)


def cmd_result(a):
    recs = read(a.ledger)
    p = find(recs, sha=a.sha, key=a.key, open_only=True)
    if not p:
        raise SystemExit('no open prediction for that text: predictions come first (an unpredicted check is not scored)')
    # 2026-10-23: the hypnosis lane typed --verdict Human for a "Mostly Human Written" result (10 AI windows), which the
    # ledger reads as Mixed; a typed verdict now has to agree with the headline and fraction it comes with
    # (without a fraction, a headline like "AI Detected" can be AI or Mixed, so only a Human verdict is refused there)
    # 2026-10-23, later: a "Human Written" headline can carry AI windows (Nibbāna's second recheck, 0.27% AI), so with a
    # fraction the fraction decides; without one, a Human headline can be Human or Mixed, and only AI is refused there
    h = (a.headline or '').strip().lower()
    if h and a.ai_fraction is not None and verdict_of(a.headline, None, a.ai_fraction) != a.verdict:
        raise SystemExit('the verdict %s contradicts the headline %r with %s AI (the ledger reads it as %s)'
                         % (a.verdict, a.headline, a.ai_fraction, verdict_of(a.headline, None, a.ai_fraction)))
    if h and a.ai_fraction is None and h.startswith('human') and a.verdict == 'AI':
        raise SystemExit('the verdict AI contradicts the headline %r' % a.headline)
    if h and not h.startswith('human') and a.verdict == 'Human':
        raise SystemExit('the verdict Human contradicts the headline %r: Human means a 100%% Human result (the ledger reads '
                         'it as %s)' % (a.headline, verdict_of(a.headline, None, a.ai_fraction)))
    extra = {'headline': a.headline, 'ai_fraction': a.ai_fraction, 'likelihood': a.likelihood, 'words_read': a.words,
             'shading': a.shading, 'detector': a.detector or p.get('detector'), 'at': a.at}
    rec = result_rec(p, a.verdict, a.link, extra)
    append(a.ledger, rec)
    print('%s: read %s, the prediction (%s) was %s' % (p['id'], a.verdict, p['call'], 'right' if rec['right'] else 'a MISS'))
    return 0


def compact_windows(s, flagged):
    """The web app reader's windows, "label, confidence, words; ...", as dicts, each AI window with its text from the
    flagged list ("AI-Generated (17 words): text", in the same order). Until 2026-11-04 the flagged texts were dropped,
    so E354's article rule (open_windows) couldn't see a web-app check's AI windows."""
    texts = []
    for f in flagged:
        head, _, body = str(f).partition(': ')
        texts.append(body)
    out, k = [], 0
    for w in [w for w in s.split('; ') if w]:
        parts = [x.strip() for x in w.rsplit(', ', 2)]
        if len(parts) != 3:
            out.append(w)
            continue
        label, conf, words = parts
        d = {'label': label, 'confidence': conf, 'words': int(words) if words.isdigit() else words}
        if label.startswith('AI') and k < len(texts):
            d['text'] = texts[k]
            k += 1
        out.append(d)
    return out


def cmd_results(a):
    recs = read(a.ledger)
    res = json.loads(pathlib.Path(a.results).read_text(encoding='utf-8'))
    n = 0
    for key, r in res.items():
        if isinstance(r, list):  # compact form [headline, ai, words, windows, utc, link tail, flagged]
            r = {'headline': r[0], 'likelihood': r[1], 'words': r[2], 'windows': r[3], 'utc': r[4], 'link': r[5],
                 'flagged': r[6] if len(r) > 6 else []}
        if isinstance(r.get('windows'), str):
            # the compact form's windows are one string, "label, confidence, words; ..." (2026-11-01: read as a string,
            # its characters were taken for windows, and every result came out Mixed)
            r['windows'] = compact_windows(r['windows'], r.get('flagged') or [])
        p = find(recs, key=key, open_only=not a.correct)
        if not p:
            continue
        if a.correct and p.get('result') is None:
            continue
        verdict = verdict_of(r.get('headline'), r.get('windows'), r.get('fraction_ai'))
        link = r.get('link') or ''
        if link and not link.startswith('http'):
            link = 'https://www.pangram.com/history/' + link.lstrip('/')   # the compact form's tail is "/uuid"
        rec = result_rec(p, verdict, link, {'headline': r.get('headline'), 'ai_fraction': r.get('fraction_ai'),
                                            'likelihood': r.get('avg_ai_likelihood', r.get('likelihood')),
                                            'words_read': r.get('words'), 'windows': r.get('windows'),
                                            'detector': a.detector or p.get('detector'), 'at': r.get('utc')})
        if a.correct:
            rec['note'] = 'corrects the result line before it for this prediction: ' + a.correct
        append(a.ledger, rec)
        recs.append(rec)
        n += 1
        print('%s: read %s, the prediction (%s) was %s' % (key, verdict, p['call'], 'right' if rec['right'] else 'a MISS'))
    print(n, 'results recorded')
    return 0


def cmd_explain(a):
    recs = read(a.ledger)
    p = find(recs, sha=a.sha, key=a.key, pid=a.prediction)
    if not p or not is_miss(p):
        raise SystemExit('explain is for a miss: no missed prediction matches')
    append(a.ledger, {'type': 'explain', 'prediction': p['id'], 'at': now(), 'cause': a.cause, 'note': a.note})
    print('%s: explained as %s' % (p['id'], a.cause))
    return 0


def cmd_void(a):
    recs = read(a.ledger)
    p = find(recs, sha=a.sha, key=a.key, pid=a.prediction, open_only=True)
    if not p:
        raise SystemExit('void is for a prediction with no result')
    append(a.ledger, {'type': 'void', 'prediction': p['id'], 'at': now(), 'reason': a.reason})
    print('%s: voided (%s)' % (p['id'], a.reason))
    return 0


def cmd_status(a):
    st = state(read(a.ledger))
    lines = {}
    for p in st.values():
        if not p['void'] and (not a.lineage or p['lineage'] == a.lineage):
            lines.setdefault(p['lineage'], []).append(p)
    recs = read(a.ledger)
    for l, ps in lines.items():
        last = ps[-1]
        b = blocks(recs, l, last['scope'], last.get('detector'))
        print('%s (%s): %d of %s tries; last %s%s' % (l, last['scope'], len(ps), cap_text(last['scope'], last.get('detector')),
                                                       (last['result'] or {}).get('verdict', 'pending'),
                                                       ('; BLOCKED: ' + ' / '.join(b)) if b else ''))
    return 0


ADMISSION_SCHEMA = 'joel-reviewed-browser-v1'


def submission_reviews(recs, pairs):
    """Return exact, open predictions and refusals, using the existing review rules.

    Recheck at the boundary, not just when predict was called. In particular an
    old pending row or hand-edited ledger must not lose a prior reader concern
    or the retry's existing --reader requirement. This checks evidence, not
    the truth of the reader's judgment.
    """
    sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
    import early_read
    missing, admitted = [], []
    predictions = state(recs)
    for key, item in pairs:
        text = item if isinstance(item, str) else item.get('text', '') if isinstance(item, dict) else ''
        if not isinstance(text, str) or not text.strip():
            missing.append(str(key) + ' (empty or invalid text)')
            continue
        row = find(recs, sha=sha256(text), open_only=True)
        if not row:
            missing.append(str(key) + ' (no exact open prediction)')
            continue
        if not row.get('his') and not row.get('unchanged'):
            form = row.get('early_read')
            if early_read.problems(text, form):
                missing.append(str(key) + ' (R-payoff-first: missing or stale final review)')
                continue
            lineage = row.get('lineage')
            others = list(predictions.values())
            earlier = others[:next(i for i, p in enumerate(others) if p['id'] == row['id'])]
            if lineage:
                prior = [p for p in earlier if p.get('lineage') == lineage]
                if any(p.get('result') and not p.get('void') for p in prior):
                    reader = row.get('reader')
                    if not isinstance(reader, str) or len(reader.strip()) < READER_MIN:
                        missing.append(str(key) + ' (R-start-from-near-miss: missing retry reader diagnosis)')
                        continue
                prior_findings = [f for p in prior for f in (p.get('early_read') or {}).get('findings', [])]
                if any(f not in form.get('findings', []) for f in prior_findings):
                    missing.append(str(key) + ' (R-payoff-first: prior reader finding omitted)')
                    continue
        admitted.append((key, text, row))
    return admitted, missing


def review_gaps(recs, pairs):
    return submission_reviews(recs, pairs)[1]


def require_reviews(texts, ledger, source):
    """Check all texts before the first new charge or browser payload export."""
    if not texts:
        return []
    path = pathlib.Path(ledger) if ledger else pathlib.Path(source).with_name('pangram-ledger.jsonl')
    admitted, missing = submission_reviews(read(path), texts.items())
    if missing:
        raise SystemExit('REFUSED, nothing sent: use pangram_ledger.py predict on the final wording '
                         'and give --ledger FILE for ' + ', '.join(missing))
    return admitted


def cmd_check(a):
    recs = read(a.ledger)
    items = json.loads(pathlib.Path(a.items).read_text(encoding='utf-8'))
    pairs = list(items.items()) if isinstance(items, dict) else [(i[0], i[1]) for i in items]
    missing = review_gaps(recs, pairs)
    if missing:
        print('no open prediction in the ledger for: ' + ', '.join(missing), file=sys.stderr)
        return 1
    print('every text has its open prediction (%d)' % len(pairs))
    return 0


def cmd_prepare(a):
    """Produce the only input accepted by the current page helper; no network or paid calls."""
    from owner_delivery_gate import deliver_pair, GateError, save_file
    items = json.loads(pathlib.Path(a.items).read_text(encoding='utf-8'))
    if not isinstance(items, dict) or not items:
        raise SystemExit('REFUSED: supply a nonempty JSON map of keys to exact texts')
    if a.text_out and len(items) != 1:
        raise SystemExit('REFUSED: --text-out needs exactly one item')
    paths = [pathlib.Path(p).resolve() for p in (a.ledger, a.items, a.out) +
             ((a.text_out,) if a.text_out else ())]
    if len(set(paths)) != len(paths):
        raise SystemExit('REFUSED: ledger, inputs and output paths must differ')
    output = pathlib.Path(a.out)
    if output.exists() or (a.text_out and pathlib.Path(a.text_out).exists()):
        raise SystemExit('REFUSED: use new output paths; an earlier admission is not a fresh one')
    admitted = require_reviews(items, a.ledger, a.items)
    payload = {'schema': ADMISSION_SCHEMA, 'items': [
        [key, text, row['sha256'], row['id']] for key, text, row in admitted]}
    data = (json.dumps(payload, ensure_ascii=False, indent=2) + '\n').encode('utf-8')
    try:
        if a.text_out:
            deliver_pair(pathlib.Path(a.text_out), admitted[0][1].encode('utf-8'), output, data)
        else:
            save_file(output, data)
    except (GateError, OSError) as exc:
        raise SystemExit('REFUSED: ' + str(exc)) from exc
    for key, _, row in admitted:
        print('ADMITTED %s prediction=%s sha256=%s' % (key, row['id'], row['sha256']))
    return 0


def cmd_build(a):
    cfg = json.loads(pathlib.Path(a.lanes).read_text(encoding='utf-8'))
    per_lane = []
    for lane in cfg['lanes']:
        if a.lane and lane['lane'] != a.lane:
            continue
        ledger = REPO / lane['ledger']
        recs = read(ledger)
        legacy = [r for src in lane.get('legacy', []) for r in legacy_rows(src, lane['lane'])]
        rows = ledger_rows(recs, lane['lane'])
        per_lane.append((lane['lane'], legacy + rows))
        s = stats(legacy + rows)
        if lane.get('page', True) is False:  # an article under a parallel-write lock: its own writer builds its page
            print('%s: %d rows (its page is built by its own writer: %s)' % (lane['lane'], s.get('n', 0), lane.get('why_no_page', '')))
            continue
        page = REPO / lane['page'] if isinstance(lane.get('page'), str) else ledger.parent / 'SCORECARD.md'
        page.write_text(lane_page(lane['lane'], lane, legacy, rows, recs), encoding='utf-8')
        print('%s: %d rows -> %s' % (lane['lane'], s.get('n', 0), page.relative_to(REPO) if REPO in page.parents else page))
    if a.universal:
        pathlib.Path(a.universal).write_text(universal_page(per_lane), encoding='utf-8')
        print('every lane ->', a.universal)
    if a.rows:  # one row per scored call, every lane, for a dashboard page; rebuilt from the sources, so not kept in Git
        pathlib.Path(a.rows).write_text('[\n' + ',\n'.join(json.dumps(r, ensure_ascii=False, sort_keys=True)
                                                             for _, rs in per_lane for r in rs) + '\n]\n', encoding='utf-8')
        print('rows ->', a.rows)
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    sub = ap.add_subparsers(dest='cmd', required=True)
    p = sub.add_parser('predict')
    p.add_argument('ledger')
    p.add_argument('--lineage', required=True)
    p.add_argument('--scope', required=True, choices=sorted(CAPS))
    p.add_argument('--text')
    p.add_argument('--sha')
    p.add_argument('--words', type=int)
    p.add_argument('--call', required=True, choices=CALLS)
    p.add_argument('--chance', type=float, help='my chance of a 100%% Human result, not my confidence in the call: '
                   'a Human call is at least 0.5, an AI call at most 0.5')
    p.add_argument('--tells', action='append')
    p.add_argument('--human-tells', action='append',
                   help='something a model tends not to write, found in his own writing, with what a model would write '
                        'in its place ("Post-ashwa" (a model writes "post-ashwagandha syndrome")); never words a model '
                        'wrote, however rough, and not a phrase of his any model writes (tools/humanization/'
                        'human_tells.md; lessons neuro-2026-11-26a, neuro-2026-11-27g)')
    p.add_argument('--diagnosis')
    p.add_argument('--decides')
    p.add_argument('--key')
    p.add_argument('--batch')
    p.add_argument('--detector', default='Pangram 4.1 (web app)')
    p.add_argument('--shading-expected')
    p.add_argument('--emulate-share', type=float)
    p.add_argument('--paid-ok', help="Joel's words allowing a whole article or a text over 1,200 words through the paid API "
                                     "or the web app (E218, E325, toc-2026-11-23d)")
    p.add_argument('--narrowed', help='a section or stretch whose last try read AI or Mixed: the paragraph lineages checked '
                   'since, each by itself (Joel, 2026-11-04: narrow it down to para level first; E343)')
    p.add_argument('--panel', help='optional now (rules audit 2026-11-28, card C20), recorded when given: the tell panel\'s '
                   'PANEL.md on the text, whose agreed tells this try fixes (tell_panel.py; E346)')
    p.add_argument('--after-fix', help='a section past its two tries: what the fix changed (his answer 28a, one more check '
                   'of the whole section after each fix)')
    p.add_argument('--windows-ok', help='an article check while windows an earlier check showed reading AI or Low are still '
                   'in it: why each stays (E354; Joel, 2026-11-04: fix the windows we can see before checking the article)')
    p.add_argument('--reader-findings', help='original JSON list of independent reader objections, recorded before revisions')
    p.add_argument('--early-read', help='required for model prose: early_read.py review of the exact --text file')
    p.add_argument('--receipt', help='optional now (rules audit 2026-11-28, card C02), recorded when given: the text\'s '
                   'making-sense receipt (tools/humanization/sense_receipt.py); what its check finds is printed as notes. '
                   'The making-sense read still comes before every try of a text of mine (gate E365)')
    p.add_argument('--his', help='what Joel wrote himself, before any humanizing: "his own: what and where" (no receipt '
                   'of mine needed). Not his version of a model\'s text, nor the published text of an article a model '
                   'drafted: those are AI words he humanized (gate E373); use --unchanged')
    p.add_argument('--unchanged', help='a text checked exactly as it stands, with no change of mine: the article as it has '
                   'it now, or his version as he sent it on a card ("what and where"; a later change of mine to it is a '
                   'text of mine, read for sense before its check)')
    p.add_argument('--short-ok', help='why a sentence of one to three words (or a colon before three words or fewer) '
                   'stays in a try of mine; without it such a try is refused (way 61; lesson hearthwork-2026-12-12a)')
    p.add_argument('--big-change', help='optional now (rules audit 2026-11-28, card C01), recorded when given: why a retry '
                   'changes more than 40%% of the words of the try before it; without it such a retry gets a note (gate '
                   'E361)')
    p.add_argument('--first-fix', help='optional now (rules audit 2026-11-28, card C14), recorded when given: what the fix '
                   'of sentences which read below High before did first (where each payoff lands, any joins, the accurate '
                   'word); without it such a text gets a note (gate E368)')
    p.add_argument('--trail', help='past the ten tries of a sentence, heading, paragraph or pair lineage: why more checks '
                   'help, the trail you\'re on or the minimal pair you\'re learning from (at least %d characters; rules '
                   'audit 2026-11-28, cards C05 and C07)' % TRAIL_MIN)
    p.add_argument('--reader', help='a try after a checked try of its lineage: what a reader of that try could take two '
                   'ways, finds vague, repeated or unconnected, and how this try fixes each (or why nothing is left); '
                   'without it such a try is refused (R-start-from-near-miss; lesson hearthwork-2026-12-15b)')
    p.add_argument('--humanized', help='a text of mine: what the pass meant to make it read human did to it; a draft '
                   'written for its content alone is not checked (gate neuro-2026-11-07c)')
    p.set_defaults(fn=cmd_predict)
    p = sub.add_parser('result')
    p.add_argument('ledger')
    p.add_argument('--sha')
    p.add_argument('--key')
    p.add_argument('--verdict', required=True, choices=('Human', 'AI', 'Mixed'))
    p.add_argument('--link', required=True)
    p.add_argument('--headline')
    p.add_argument('--ai-fraction', type=float)
    p.add_argument('--likelihood', type=float)
    p.add_argument('--words', type=int)
    p.add_argument('--shading')
    p.add_argument('--detector')
    p.add_argument('--at')
    p.set_defaults(fn=cmd_result)
    p = sub.add_parser('results')
    p.add_argument('ledger')
    p.add_argument('results')
    p.add_argument('--detector')
    p.add_argument('--correct', help='record these results again for predictions that already have one, with this reason '
                                     '(a later result line replaces the earlier one)')
    p.set_defaults(fn=cmd_results)
    for name, fn in (('explain', cmd_explain), ('void', cmd_void)):
        p = sub.add_parser(name)
        p.add_argument('ledger')
        p.add_argument('--sha')
        p.add_argument('--key')
        p.add_argument('--prediction')
        if name == 'explain':
            p.add_argument('--cause', required=True)
            p.add_argument('--note', required=True)
        else:
            p.add_argument('--reason', required=True)
        p.set_defaults(fn=fn)
    p = sub.add_parser('status')
    p.add_argument('ledger')
    p.add_argument('--lineage')
    p.set_defaults(fn=cmd_status)
    p = sub.add_parser('check')
    p.add_argument('ledger')
    p.add_argument('items')
    p.set_defaults(fn=cmd_check)
    p = sub.add_parser('prepare', help='check the exact open predictions and export a reviewed browser payload')
    p.add_argument('ledger')
    p.add_argument('items', help='JSON map of names to exact text')
    p.add_argument('--out', required=True, help='new reviewed JSON payload for the page helper')
    p.add_argument('--text-out', help='optional new exact text file for single-text manual browser paste')
    p.set_defaults(fn=cmd_prepare)
    p = sub.add_parser('build')
    p.add_argument('--lanes', default=str(LANES))
    p.add_argument('--lane')
    p.add_argument('--universal')
    p.add_argument('--rows')
    p.set_defaults(fn=cmd_build)
    a = ap.parse_args(argv)
    return a.fn(a)


if __name__ == '__main__':
    sys.exit(main())
