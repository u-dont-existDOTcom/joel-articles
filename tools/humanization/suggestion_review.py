#!/usr/bin/env python3
"""suggestion_review.py - the whole article with every suggestion marked where it applies, for Joel to decide.

Joel, 2026-10-25 14:40 UTC, after four lists of suggestions with my picks for the hypnosis guide: "i'm sorry this
current approach is way too dificult, you're giving me half suggestion that are out of context. why don't you give me
the full HTML guide with highlighting where you notice x,y,z type of problems (color-coded) and your suggestion for that
and then my comment box on your suggestion with approve reject reivse buttons etc i'm sure ytou can amek this
muchbetter". UDA's patterns/owner-questions-page.md (multi-item decision pages) had already asked for an interactive
page in the same turn as the suggestions; the four lists broke it (lesson E265).

The page is the article from its Markdown, every block in order with its P-number (para_numbers.py, the numbers on
every page he reads). Each suggestion is highlighted on the exact words it changes, in its type's colour, and its card
sits right under that paragraph: what changes (the paragraph as it would read, cut words struck through and new words
marked), why, what stays, my advice, and his buttons, Approve / Reject / Revise, with a comment box; once he has answered, an
"Undo my answer" button takes the card back to undecided. (1.11, 2026-11-11: the fourth button was labelled "Not approved
yet" and showed, pressed, on every undecided card, where a click did nothing. Joel, 2026-11-11 19:54 UTC: "can you
durably fix this cards thing because 'not approved yet' doesn't work as a button". A button names what it does and shows
only when it can do it.)
Revise opens his own version of the paragraph, starting from mine. Nothing counts as approved until he clicks Approve
(REVIEW-INTERFACE-DIRECT-DECISION-ADDENDUM.md). A suggestion a reader made that I'd leave as it is shows as a quiet
grey line he can open and overrule. Answers save as he clicks (the artifact's store when the page is published with
the db capability, and this browser's storage) and export as JSON, which the page can import again. The form controls
are project-sources/review-form-controls.css, inlined (the 2026-10-23 white-on-white comment boxes).

  python3 tools/humanization/suggestion_review.py check REVIEW.json      # every span and before-text is in the article
  python3 tools/humanization/suggestion_review.py page REVIEW.json OUT.html [--artifact ART.html]

Both print each PROBLEM (page writes nothing while there is one) and each NOTE, which is for the worker and never refuses:
what a card's given receipt shows, and kept words that are only my reading (rules audit 2026-11-28, cards C02 and C12).

REVIEW.json (the lane's build script writes it; see find_quote, block_text and cut_text for its helpers):
  {"format": "joel-suggestion-review-v1", "review_id", "title", "intro": [paragraphs], "git_file": the page's file,
   "article": {"file": repo-relative Markdown, "sha256"}, "built", "links": {"guide", "review"} (GitHub pages to name),
   "whole" (needed on pages built from 2026-11-22, lesson romance-2026-11-22a): {"file", "sha256"} of the whole article
   the page shows; the page's Markdown is that article, every block in order, with its IMAGE and EMBED notes shown as
   boxes with their links, and leaves out only long stretches (at least 8 paragraphs and 800 words, no card in them)
   between a <!-- CUT --> and a <!-- /CUT --> line, which the page shows as a box he can open,
   "fine_grained" (optional): his words and when, where an author asked to approve each change himself; its cards then
   need no "ask_because",
   "types": {key: {"label", "about"}},
   "suggestions": [{
      "id": "CV-2.4" (stable; letters, digits, - . only), "type": a key of types, "title": a few words,
      "advice": "approve" (I suggest it) or "leave" (a reader suggested it, I'd leave the text as it is),
      "spans": [{"block": i, "start", "end"}]   the words to highlight (offsets in block_text(i)),
      "edits": [{"block": i, "before": block_text(i), "after": the block as it would read ("" = the block goes)}],
      "inserts": [{"before": i, "kind": "h1".."h4" (Markdown "#".."####") or "p", "text", "seq"}]   new blocks before block i,
      "moves": [{"blocks": [i, ...], "before": j, "seq"}]   blocks that move to just before block j (at one place,
                 inserts and moves go in "seq" order),
      "what", "why", "stays", "deciding", "advice_note", "found_by", "warning" (optional), "overlaps" (other ids on
      the same paragraphs, optional),
      "approve_label" (optional: "cut it", "use this wording", ...),
      "decided" (optional): {"status": "approved"|"rejected"|"revise", "text", "comment", "by", "at"},
      "keep_ack" (optional): why a card may touch words on the article's keep-as-is list (KEEP-AS-IS.json: a joke, a
                 word or a device Joel said stays, or a cut he meant), which check() otherwise refuses (keep_as_is.py);
                 an entry that is only my reading ("my reading, not asked") is a note on the card, never a refusal (rules
                 audit 2026-11-28, card C12),
      "reads" (optional): [{"text": a paragraph as it would read, "kind" (optional: "p", or "h2".."h4" for a new heading,
                 shown with its Markdown #s so a paste keeps it a heading), "new": [its new words: a string found once,
                 or [the words just before, the new words], found once together], "note"}]   the
                 whole passage as it would read, for a section in a new order; the card shows it in place of the edits
                 and moves, which stay for the check and the record ("reads_label" names it),
      "card_after" (optional): the block the card sits after (else the first span's),
      "reading" (optional): what Pangram read on the stretch, with the link to each result (check() refuses a reading
                 with no Pangram link: Joel, 2026-11-02, "always give me the links"),
      "tested" (needed when there is a reading): what Pangram read on the suggestion itself, with its link; both show
                 on the card (1.5; before it, an approve card didn't show its reading at all). From reviews built
                 2026-12-03 it holds the card's own suggestion only: for each part of it (a paragraph of the "after"), its
                 check and at most a second check,
                 the reading said first in plain words ("Human High, one window"); other tries go in a sentence of
                 "why" at most (lesson neuro-2026-12-03a; Joel, 2026-12-03 00:08 UTC: "it should tell me 'the
                 suggestion is Human high'", "you're supposed to say, 'Here's my best try: ...' instead you give me
                 a whole bunch of versions and i don't know what to click"),
      "early_read": the completed early_read.template(early_read_text(card, bl)) for changed prose and joins
                 on new cards. Include unchanged neighbours at the boundaries of a deletion or move.
      "receipt" (optional): the repo-relative path of the new paragraph's making-sense receipt
                 (tools/humanization/sense_receipt.py), or a list of them, one per new paragraph. From reviews built
                 2026-11-05 a card that added or changed words needed one that passed (gate E365); since the rules audit
                 of 2026-11-28 (card C02) none is needed, and what a given receipt shows (it fails its check, isn't found,
                 or isn't for the card's new text) is printed as a note, not a problem,
      "owner_text" (optional): the new words are Joel's own (whose and where), so no receipt of mine is read; his
                 version of a model's text goes in as he sent it, but stays the model's text, the worker's to fix later
                 (gate E373),
      "sense" (needed, from reviews built 2026-11-07, on a stretch to edit he asked to rewrite on a model's text): what a
                 fresh reader found reading it for sense (unclear words, claims that don't hold up, repeats) and how the
                 card's tries handle each; shown as "What a fresh reader found" (gate bad-trips-2026-11-07i),
      "list_part" (optional, on a stretch to edit): why the card covers only some items of a list; without it, a stretch
                 to edit that covers one item of a list covers them all (gate bad-trips-2026-11-07k),
      "ask_because" (needed, from reviews built 2026-11-07, on an approve or leave card): why the change needs his
                 decision at all, in plain words, 15 characters at least (ASK_MIN): what the meaning might change, the
                 downside, the words he wrote himself, or the fact only he knows; no fixed prefix (rules audit
                 2026-11-28, card C18; the "meaning:", "downside:" and "his own:" of earlier pages still read as plain
                 words); shown on the card as "Why I'm asking". A tested fix that keeps the meaning and has no downside
                 goes into the article without a card (gate bad-trips-2026-11-07a); check() refuses a card without one
                 and shows his record on the article for the card's type, as information (approval_record.py)},
     {"id", "type", "title", "advice": "ask", "question", "why", "stays" (optional, what holds until he answers),
      "advice_note", "spans"}   a question: no change, an answer box, counted apart from the decisions,
     {"id", "type", "title", "advice": "edit", "why", "reading" (optional: what Pangram read there), "advice_note",
      "keep_label" (optional), "spans", "card_after" (optional), "whose" (needed on pages built from 2026-11-06: "his
      own: what he wrote himself, and where" or "he asked: his request to edit it himself")}   a stretch for him to see
      and, if he wants, rewrite himself (2026-10-27, his "give me the editor interface so i can see and edit what needs
      editing"): no change of mine, his buttons Keep it as it is / Edit it / Not decided yet, and Edit opens "Your
      version" filled with the paragraphs as they are now; counted with the decisions. Only for his own words (gate E373,
      2026-11-06: a model's text that reads AI, his humanized versions included, is the worker's to fix, on an approve
      card); any card may say "whose": "his own: ..." when it is about what he wrote himself]}
Each type may give its colours ("color", "bg", "color_dark", "bg_dark"); a type the template has no colours for gets
them from TYPE_PALETTE, so its highlights and cards are never colourless (2026-10-27: batch 481's page had four types the
template didn't know, and none of its 34 highlights showed in the article).

Each changed paragraph shows as two clean texts, as it is now (the words that go struck through) and as it would read
(the new words marked), so a page pasted into a chat still reads right: on the Inner Child sheet of 2026-10-25, pasted
for GPT, one merged diff ran struck and new words together ("I'd keep Keep", "child.child") and a change that only took a
word out showed no change at all (lesson E266 (Inner Child)).
"""
import argparse
import datetime
import difflib
import hashlib
import html
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import keep_as_is  # noqa: E402  (what Joel said stays as it is: lesson E340)
import para_numbers  # noqa: E402
from html_links import join_split_links  # noqa: E402  (a pasted post card's link, split across its heading)

TEMPLATE = HERE / 'suggestion_review_template.html'
FORM_CSS = ROOT / 'project-sources' / 'review-form-controls.css'
FORMAT = 'joel-suggestion-review-v1'
# 1.14: a teaching card's box holds every paragraph it marks; 1.15: the rules audit of 2026-11-28 (cards C02, C12, C18): no
# receipt needed, a plain "ask_because", and a card on words that are only my reading is a note, not a refusal
# 1.16: a heading typed in a "Your version" box is measured against the contents sidebar's room, and the box says whether
# it fits and where it would be cut (rule R-title-length-marker; lesson bad-trips-2026-12-08g)
# 1.17: a paragraph that stands between two a card edits is in the card's Revise box too, in its place (lesson
# bad-trips-2026-12-08i)
# 1.18: the bar says how many cards the page has and how many are answered, the cards are listed by name under the
# introduction and (the unanswered ones) in the save panel, and links in a plain-text introduction are links (lesson
# bad-trips-2026-12-08k)
GENERATOR = 'suggestion_review.py 1.18 (2026-12-08)'
ID_OK = re.compile(r'^[A-Za-z0-9][A-Za-z0-9.\-]{0,80}$')
# a Pangram result's page (2026-11-02, Joel on the hypnosis guide's cards: "why are you not giving me the pangram link so
# i can see? always give me the links", and "you didn't check if your changes passed.. they didn't. don't waste my time")
# reviews built from this day: a card that adds or changes words needed its making-sense receipt (gate E365). Rules audit
# 2026-11-28, card C02 (approved): none is needed now, and what a given receipt shows is printed as a note (receipt_notes)
RECEIPT_FROM = '2026-11-05'
# Gate E373 (Joel, 2026-11-06 17:30 UTC: "don't say 'those are your words so you need to fix it' -- your job is to do the
# fixing"): from this day a stretch to edit says whose words it holds, and no card calls a model's text his words
PROVENANCE_FROM = '2026-11-06'
WHOSE_OK = re.compile(r'^\s*(his own|he asked)\s*:\s*\S.{8,}', re.I | re.S)
# Gate bad-trips-2026-11-07a (Joel, 2026-11-07 12:08 UTC, after approving every card of ten rounds: "you're asking me to
# approve things that are clearly good / you should be learning what you actually need to ask my opinion on, like if meaning
# might have changed or there's a downside to consider"): from this day an approve or leave card says why it goes to him
ASK_FROM = '2026-11-07'
# Gate bad-trips-2026-11-07i (Joel, 2026-11-07 15:38 UTC, on a teaching card whose paragraph said "turn a hard experience
# into content" and "assume ... every fear was false": "uh, what does "content" mean? you didn't notice that immediately?"):
# a stretch he is asked to rewrite on a model's text says what a fresh reader found when reading it for sense
SENSE_FROM = '2026-11-07'
SENSE_OK = re.compile(r'^\s*\S.{19,}', re.S)
LIST_FROM = '2026-11-07'   # reviews built from this day: a stretch to edit on a list covers every item (bad-trips-2026-11-07k)
# Lesson romance-2026-11-22a (Joel, 2026-11-22 22:24 UTC, after a page that showed only its 62 card paragraphs: "it would
# have helped if you just had the whole page so i could see the whole context, make that a rule from now on to show me all
# the context so the part i am looking at makes sense pls" and "make it more clear when you cut parts out (which should
# not happen unless it would take up a lot of space, like don't cut out one paragraph to save space, that's just annoying
# now i have to look at the orig article). make that a repo rule"). From this day a page names the whole article it shows
# ("whole": {"file", "sha256"}) and shows every block of it in order, its pictures and videos as boxes with their links
# where they sit. A stretch may be left out only when it is long (CUT_MIN_BLOCKS blocks and CUT_MIN_WORDS words, with no
# card in it), between a <!-- CUT --> line and a <!-- /CUT --> line; the page shows it as a box that says what is left out
# and opens to show it, so he never has to go to the original.
WHOLE_FROM = '2026-11-22'
# Lesson bad-trips-2026-11-23a (Joel, 2026-11-23 19:13 UTC, on round 50's quiz, where my lines read "12 mg" and "2 mg":
# "don't put space between the number and the unit i told you that before"). The linter's O67 has flagged "12 mg" in the
# guide since 2026-11-04, but what a card shows him (the quiz's lines, a question's wording) never went through it. From
# this day every text a card shows him is read for it.
UNITS_FROM = '2026-11-23'
UNIT_SPACE = re.compile(r"(?<![\w.])\d+(?:[.,]\d+)?(?:\s*[\u2013-]\s*\d+(?:[.,]\d+)?)?\s+(?:mg|mcg)\b")
UNIT_FIELDS = ('title', 'question', 'why', 'stays', 'advice_note', 'card_after', 'after', 'sense', 'options')
CUT_MIN_BLOCKS = 8
CUT_MIN_WORDS = 800
CUT_START = re.compile(r'^\s*<!--\s*CUT\s*-->\s*$')
CUT_END = re.compile(r'^\s*<!--\s*/CUT\s*-->\s*$')
NOTE_RE = re.compile(r'<!--\s*(IMAGE|EMBED)\s+(\S+)\s*:\s*(.*?)\s*-->', re.S)
YT_ID = re.compile(r'(?:youtube(?:-nocookie)?\.com/(?:embed/|watch\?v=|shorts/)|youtu\.be/)([A-Za-z0-9_-]{11})')
# Rules audit 2026-11-28, card C18 (approved): "ask_because" is a plain reason, at least ASK_MIN characters, not one of
# three prefixes ("meaning:", "downside:", "his own:"); his "like if meaning might have changed or there's a downside to
# consider" (2026-11-07 12:08 UTC) gave examples, and a prefix test stood in for the judgment he asked for
ASK_MIN = 15
TEACH_TRIES = 10            # lesson hearthwork-2026-12-13a: tries shown on a teaching card (rule R-budget)
TEACH_TRIES_FROM = '2026-12-13'
ASTRA_FROM = '2026-12-16'   # lesson hearthwork-2026-12-15d: a teaching card says what GPT 6.3 Astra answered
CHATGPT_LINK = re.compile(r'https://chatgpt\.com/(?:g/[^/\s]+/)?c/[0-9a-f-]{20,}')
FINE_OK = re.compile(r'^\s*\S.{14,}', re.S)
YOURS_WORDS = re.compile(r"\byour (?:own )?(?:words|sentences?|lines?|phrasings?|wording)\b|\byours to (?:change|fix|edit|"
                         r"rewrite)\b|\bare yours\b", re.I)
PANGRAM_LINK = re.compile(r'https?://(?:www\.)?pangram\.com/(?:history|feed)/[0-9a-f][0-9a-f-]{7,}')
# A card that asks again what he left open on an earlier page (its title says "(again)", or its why or found_by says he
# left it open or names the earlier page's card): lesson hearthwork-2026-12-19c.
REASKED = re.compile(r'\(again\)|\byou left (?:it|this card|this|the card) open\b|\bleft open\b|\bcard [A-Z]+-?\d+[a-z]? on page\b')
# a link's address may hold one pair of brackets, as Wikipedia's do (2026-11-04, the word-for-sense read: "[Anthony de Mello]
# (https://en.wikipedia.org/wiki/Anthony_de_Mello_(Jesuit_priest))" came out as "Anthony de Mello) is", and both readers of
# that part reported the stray bracket)
LINK = re.compile(r'\[([^\]]+)\]\(((?:[^()\s]|\([^()\s]*\))+)\)')
EMPH = re.compile(r'(?<![\w*])\*([^*\s][^*]*?)\*(?!\*)')
HEAD = re.compile(r'^(#{1,6})\s+(.*)$')
BULLET = re.compile(r'^([-*+])\s+(.*)$')
NUMBERED = re.compile(r'^(\d+)\.\s+(.*)$')
QUOTE_LINE = re.compile(r'^>\s?(.*)$')
NATIVE = {'%%checkout_url%%': 'subscribe button', '%%share_url%%': 'share button'}
STRAIGHT = str.maketrans({'‘': "'", '’': "'", '“': '"', '”': '"', '–': '-', '—': '-', ' ': ' '})


# ---------------------------------------------------------------- the article as blocks

def segments(s):
    """The inline pieces of one Markdown line: [{"t": text, "href": url or None, "em": bool}]."""
    out, pos = [], 0
    while pos < len(s):
        m1, m2 = LINK.search(s, pos), EMPH.search(s, pos)
        m = min((x for x in (m1, m2) if x), key=lambda x: x.start(), default=None)
        if not m:
            out.append({'t': s[pos:], 'href': None, 'em': False})
            break
        if m.start() > pos:
            out.append({'t': s[pos:m.start()], 'href': None, 'em': False})
        if m.re is LINK:
            out.append({'t': m.group(1), 'href': m.group(2), 'em': False})
        else:   # emphasis can hold a link ("*[No Bad Parts](...).*"): its pieces keep their links, and all are emphasis
            out += [dict(x, em=True) for x in segments(m.group(1))]
        pos = m.end()
    return [x for x in out if x['t']]


def native_of(kind, segs, text):
    """What a block is when it isn't prose: an image, a video, a post card, a button (REVIEW-INTERFACE-SPEC.md's native
    objects, so editor text such as "Double click to interact with video" never shows as the article's words)."""
    t = text.strip()
    if t == 'Double click to interact with video':
        return 'video'
    if re.fullmatch(r'\[?image \d+\]?', t):
        return t.strip('[]')
    if len(segs) == 1 and segs[0]['href'] in NATIVE:
        return NATIVE[segs[0]['href']]
    if len(segs) == 1 and segs[0]['href'] and kind.startswith('h'):
        return 'post card: ' + t
    if t.endswith('Copy link') and any(x['href'] for x in segs):
        return 'post card: ' + t[:-len('Copy link')].strip()
    if segs and segs[-1]['href'] and re.fullmatch(r'image \d+', segs[-1]['t'].strip()) and len(segs) > 1:
        return 'post card details'
    if t == 'Read full story' and segs and segs[0]['href']:
        return 'post card link'
    return None


def blocks(md, whole=False):
    """The article's visible blocks in order: dicts with kind, level, marker, segs, text (plain, as a reader reads it),
    pn (its P-number, or None for a heading), section (the nearest heading above), path (the headings above it).
    The Markdown is read the way render_article_so_far.py reads it (a split post card joined first), so the P-numbers
    are the ones on his other pages.

    With WHOLE (pages built from WHOLE_FROM): each IMAGE or EMBED note is a block too (kind "embed": url, note, desc),
    and the blocks between a <!-- CUT --> and a <!-- /CUT --> line are one block of kind "cut", holding them in "inner"."""
    raw = re.split(r'\n\s*\n', join_split_links(md))
    out, heads = [], []
    cut = None

    def put(entry):
        if cut is not None:
            cut.append(entry)
        else:
            entry['i'] = len(out)
            out.append(entry)

    for b, pn in para_numbers.number_blocks(raw):
        if whole and CUT_START.match(b):
            cut = []
            continue
        if whole and CUT_END.match(b):
            if cut is not None:
                out.append({'i': len(out), 'kind': 'cut', 'level': 0, 'marker': '', 'segs': [], 'native': None,
                            'text': '', 'pn': None, 'section': heads[-1][1] if heads else '',
                            'path': [h[1] for h in heads], 'inner': cut})
            cut = None
            continue
        v = para_numbers.visible(b)
        if not v:
            if whole:
                for m in NOTE_RE.finditer(b):
                    put({'kind': 'embed', 'level': 0, 'marker': '', 'segs': [], 'native': None, 'text': '',
                         'pn': None, 'section': heads[-1][1] if heads else '', 'path': [h[1] for h in heads],
                         'note': m.group(1), 'url': m.group(2), 'desc': ' '.join(m.group(3).split())})
            continue
        v = re.sub(r'\s*\n\s*', ' ', v)
        kind, level, marker, body = 'p', 0, '', v
        m = HEAD.match(v)
        if m:
            level = len(m.group(1))
            kind, body = 'h%d' % level, m.group(2).strip()
        elif BULLET.match(v):
            kind, marker, body = 'li', '•', BULLET.match(v).group(2)
        elif NUMBERED.match(v):
            kind, marker, body = 'oli', NUMBERED.match(v).group(1) + '.', NUMBERED.match(v).group(2)
        elif QUOTE_LINE.match(v):
            kind, body = 'quote', QUOTE_LINE.match(v).group(1)
        segs = segments(body)
        native = native_of(kind, segs, ''.join(x['t'] for x in segs))
        if level:
            heads = [h for h in heads if h[0] < level] + [(level, ''.join(x['t'] for x in segs))]
        put({'kind': kind, 'level': level, 'marker': marker, 'segs': segs, 'native': native,
             'text': ''.join(x['t'] for x in segs), 'pn': pn,
             'section': heads[-1][1] if heads else '', 'path': [h[1] for h in heads]})
    return out


def flat_blocks(bl):
    """BL with every cut opened: the blocks in the article's order."""
    out = []
    for b in bl:
        out += b['inner'] if b['kind'] == 'cut' else [b]
    return out


def whole_problems(review, bl):
    """Lesson romance-2026-11-22a: a page built from WHOLE_FROM shows the whole article it names in "whole", every block
    in order, and leaves out only long stretches, in a CUT box."""
    if not re.match(r'^\d{4}-\d{2}-\d{2}', review.get('built') or '') or review['built'] < WHOLE_FROM:
        return []
    said = ('Joel, 2026-11-22: "make that a rule from now on to show me all the context so the part i am looking at '
            'makes sense"')
    w = review.get('whole') or {}
    if not w.get('file'):
        return ['the page must name the whole article it shows, in "whole": {"file", "sha256"}, and show every block of '
                'it (%s)' % said]
    path = ROOT / w['file']
    if not path.exists():
        return ['"whole": no such file %s' % w['file']]
    text = path.read_text(encoding='utf-8')
    if hashlib.sha256(text.encode('utf-8')).hexdigest() != w.get('sha256'):
        return ['"whole": %s changed since the page was built: build it again' % w['file']]
    probs = []
    norm = lambda t: ' '.join(t.split())
    want = [norm(b['text']) for b in flat_blocks(blocks(text, whole=True)) if b['kind'] != 'embed']
    have = [norm(b['text']) for b in flat_blocks(bl) if b['kind'] != 'embed']
    if want != have:
        k = next((j for j, (a, b) in enumerate(zip(want, have)) if a != b), min(len(want), len(have)))
        probs.append('the page leaves out or changes the whole article\'s block %d ("%s"): every block shows, or sits in '
                     'a CUT box (%s)' % (k + 1, (want[k] if k < len(want) else '(the end)')[:60], said))
    for b in bl:
        if b['kind'] != 'cut':
            continue
        n = sum(1 for x in b['inner'] if x['kind'] != 'embed')
        words = sum(len(x['text'].split()) for x in b['inner'])
        if n < CUT_MIN_BLOCKS or words < CUT_MIN_WORDS:
            probs.append('a stretch of %d blocks (%d words) is left out after "%s": only a long one may be, at least %d '
                         'blocks and %d words (Joel, 2026-11-22: "don\'t cut out one paragraph to save space, that\'s just '
                         'annoying now i have to look at the orig article")' % (n, words, b['section'], CUT_MIN_BLOCKS,
                                                                                CUT_MIN_WORDS))
    return probs


def block_text(bl, i):
    return bl[i]['text']


def where(bl, i):
    """"Section, P3" for block i, the way the records name paragraphs; a heading is named by itself."""
    b = bl[i]
    if b['level']:
        return 'the heading "%s"' % b['text']
    return '%s, %s' % (b['section'] or 'the opening', b['pn'] or 'list item')


def norm_map(s):
    """(s with quotes, dashes and spaces made plain, a list giving each of its characters' index in s)."""
    out, idx = [], []
    for k, ch in enumerate(s):
        ch = ch.translate(STRAIGHT)
        if ch == '…':
            out += ['.', '.', '.']
            idx += [k, k, k]
            continue
        if ch.isspace():
            if out and out[-1] == ' ':
                continue
            ch = ' '
        out.append(ch)
        idx.append(k)
    return ''.join(out), idx


def find_quote(bl, quote, near=None):
    """(block index, start, end) of QUOTE: the one block whose text holds it, exactly or with only quote marks, dashes and
    spacing differing. NEAR (a block index) picks the nearest of several. Raises ValueError when it isn't there."""
    q = quote.strip()
    q = re.sub(r'^[-*•]\s+', '', q)
    hits = []
    for b in bl:
        t = b['text']
        for m in re.finditer(re.escape(q), t):
            hits.append((b['i'], m.start(), m.end()))
    if not hits:
        nq = norm_map(q)[0].strip()
        for b in bl:
            nt, idx = norm_map(b['text'])
            for m in re.finditer(re.escape(nq), nt):
                s, e = idx[m.start()], idx[m.end() - 1] + 1
                hits.append((b['i'], s, e))
    if not hits:
        raise ValueError('not in the article: %r' % quote[:120])
    if len(hits) > 1:
        if near is None:
            raise ValueError('in the article %d times: %r' % (len(hits), quote[:120]))
        hits.sort(key=lambda h: abs(h[0] - near))
    return hits[0]


HANGING = re.compile(r'\s*(?:[–—]|--|,|;|:)\s*$')
SENTENCE_END = re.compile(r'[.!?…][”"’\')\]]*$')


def cut_text(line, start, end):
    """LINE with line[start:end] cut, as it will read, tidied only where the cut joins (clarity_read.cut_text's rules:
    a dash, comma or colon left hanging goes, a comma left at a sentence's start goes, the next word gets its capital
    when the cut took a sentence's start, an emptied bracket goes). The rest of the paragraph stays byte for byte, so a
    cut never quietly fixes, or breaks, anything else in it."""
    b, r = line[:start].rstrip(), line[end:].lstrip()
    gone = line[start:end].rstrip()
    if gone[-1:] in '.!?' and b and not SENTENCE_END.search(b) and (not r or r[:1].isupper() or r[:1] in '“"‘\'('):
        b += gone[-1]   # the cut took the sentence's full stop with it
    if b.endswith('(') and r.startswith(')'):
        b, r = b[:-1].rstrip(), r[1:].lstrip()
    if (not r or r[0] in '.,;:!?)]') and HANGING.search(b):
        b = HANGING.sub('', b)
    starts = not b or SENTENCE_END.search(b)
    if starts and r[:1] in (',', ';', ':'):
        r = r[1:].lstrip()
    if starts:
        m = re.match(r'([“"‘\'(\[]*)([^\W\d_])', r)
        if m and m.group(2).islower():
            r = r[:m.start(2)] + m.group(2).upper() + r[m.end(2):]
    if not b or not r:
        return (b or r).strip()
    if r[0] in '.,;:!?)]”’':
        return b + r
    return b + ' ' + r


def links_in(bl, i, start, end):
    """The link texts of block i that the span start..end touches."""
    out, pos = [], 0
    for s in bl[i]['segs']:
        a, z = pos, pos + len(s['t'])
        if s['href'] and a < end and z > start:
            out.append(s['t'])
        pos = z
    return out


# ---------------------------------------------------------------- checks

def receipt_notes(review, s):
    """What the making-sense receipts a card gives show, as notes for the worker: [message], never a refusal.

    Gate E365, enforcing E362 (Joel, 2026-11-05 15:14 UTC: "fix the way you work because i'm not telling you the same stuff
    over and over"), had a card that adds or changes words carry "receipt" (a sense_receipt.py receipt, or a list of them,
    repo-relative) that passed, from RECEIPT_FROM on, and refused one without. Rules audit 2026-11-28, card C02 (approved;
    Joel: "something like this already exists maybe merge"): the making-sense read still comes first, but the receipt is a
    short note of it and no tool refuses a change for lacking one. So a card needs no receipt, and of a receipt it gives,
    these are notes: it isn't found or can't be read, its check finds something wrong (sense_receipt.check), or its text
    is none of the card's new texts (an edit's block as it would read, an insert's text). A card whose new words are Joel's
    own ("owner_text": "whose and where") has none read."""
    if s.get('owner_text') or s.get('advice') in ('ask', 'edit'):
        return []
    paths = s.get('receipt') or []
    paths = [paths] if isinstance(paths, str) else paths
    if not paths:
        return []
    new = [e['after'] for e in s.get('edits', []) if (e.get('after') or '').strip() and e.get('after') != e.get('before')]
    new += [i['text'] for i in s.get('inserts', []) if (i.get('text') or '').strip()]
    sid = s.get('id', '?')
    import sense_receipt
    notes = []
    for rp in paths:
        f = ROOT / rp
        if not f.exists():
            notes.append('%s: receipt %s not found' % (sid, rp))
            continue
        try:
            r = json.loads(f.read_text(encoding='utf-8'))
        except (ValueError, UnicodeDecodeError) as e:
            notes.append('%s: receipt %s can\'t be read (%s)' % (sid, rp, e))
            continue
        if not isinstance(r, dict):
            notes.append('%s: receipt %s is not a receipt' % (sid, rp))
            continue
        t = r.get('text', '')
        notes += ['%s: receipt %s: %s' % (sid, rp, x) for x in sense_receipt.check(t, r)]
        # a receipt is for the card when its text is one of the card's new texts or holds one (a read of the section
        # around the new paragraph is a read of the passage); otherwise the read it records was of other words
        flat = ' '.join(t.split())
        if new and not any(' '.join(x.split()) in flat for x in new):
            notes.append('%s: receipt %s is not for this card\'s new text: its text (beginning "%s") neither is nor holds '
                         'any of the card\'s new paragraphs' % (sid, rp, flat[:60]))
    return notes


def receipt_problems(review, s):
    """Nothing about a card's making-sense receipt is a problem any more (rules audit 2026-11-28, card C02): [] always. It
    stays for scripts that call it; what a given receipt shows is in receipt_notes()."""
    return []


def provenance_problems(review):
    """Gate E373 (Joel, 2026-11-06 17:30 UTC: "'my words' for an AI article, are not my words, unless those were human
    before we started humanizing (i.e if i wrote that myself inside an ai article) otherwise it's AI words that i
    humanized"; "your job is to do the fixing, that's the whole point here"). On pages built from PROVENANCE_FROM, a stretch
    to edit (it hands the rewriting to him) says "whose": "his own: what he wrote himself, and where" or "he asked: his
    request to edit it himself"; and no card, type or introduction calls the text his words ("your words", "your
    sentences", "yours to change") unless the card says "whose" so. A model's text that reads AI, his humanized versions of
    it included, is the worker's to fix, on an approve card he can Revise."""
    built = review.get('built') or ''
    if not re.match(r'\d{4}-\d{2}-\d{2}', built) or built[:10] < PROVENANCE_FROM:
        return []
    probs = []
    why = ('a model\'s text that reads AI, his humanized versions of it included, is yours to fix: put the tested fix on an '
           'approve card he can Revise (gate E373; Joel, 2026-11-06 17:30 UTC: "your job is to do the fixing, that\'s the '
           'whole point here")')
    own = [s for s in review['suggestions'] if WHOSE_OK.match(s.get('whose') or '')]
    for s in review['suggestions']:
        sid = s.get('id', '?')
        if s.get('advice') == 'edit' and s not in own:
            probs.append('%s: a stretch to edit asks him to rewrite it, so it is only for what he wrote himself or asked to '
                         'edit himself: say "whose": "his own: what and where" or "he asked: his words and when"; %s'
                         % (sid, why))
        if s in own:
            continue
        for k in ('title', 'what', 'why', 'stays', 'deciding', 'advice_note', 'question', 'reading', 'tested'):
            m = YOURS_WORDS.search(s.get(k) or '')
            if m:
                probs.append('%s: its %s calls the text his ("%s"): in an article a model drafted, only what he wrote himself '
                             'is his words (say "whose": "his own: ..." if it is); %s' % (sid, k, m.group(0), why))
    texts = list(review.get('intro') or []) + ['%s %s' % (v.get('label', ''), v.get('about', ''))
                                               for v in (review.get('types') or {}).values()]
    for x in texts:
        m = YOURS_WORDS.search(x or '')
        if m and not own:
            probs.append('the page\'s introduction or a type calls the text his ("%s"): only what he wrote himself is his '
                         'words; %s' % (m.group(0), why))
    return probs


def article_record(review):
    """His record on the review's article, type by type (approval_record.py), or {} when the article isn't under articles/."""
    parts = pathlib.PurePosixPath((review.get('article') or {}).get('file') or '').parts
    if len(parts) < 3 or parts[0] != 'articles':
        return {}
    import approval_record
    return approval_record.record(ROOT, parts[1]).get(parts[1], {})


def ask_problems(review, rec=None):
    """Gate bad-trips-2026-11-07a (Joel, 2026-11-07 12:08 UTC: "you're asking me to approve things that are clearly good /
    you should be learning what you actually need to ask my opinion on, like if meaning might have changed or there's a
    downside to consider, make that a repo rule unless the author asks for this kind of fine-grained approval approach").
    On pages built from ASK_FROM, an approve or leave card says in "ask_because" why it needs his decision. A tested fix
    that keeps the meaning and has no downside goes into the article without a card, named in the turn's report with its
    Pangram links (gut-2026-11-07b). A page whose "fine_grained" gives his words and when he asked to approve each change
    needs no reasons.

    Rules audit 2026-11-28, card C18 (approved): the reason is said in plain words, at least ASK_MIN characters, with no
    fixed prefix ("meaning: ...", "downside: ...", "his own: ..." were required before; they still read as plain words) and
    no count. The problem shows his record on the article for the card's type as information (approval_record.py)."""
    built = review.get('built') or ''
    if not re.match(r'\d{4}-\d{2}-\d{2}', built) or built[:10] < ASK_FROM or FINE_OK.match(review.get('fine_grained') or ''):
        return []
    probs = []
    for s in review['suggestions']:
        if s.get('advice') not in ('approve', 'leave') or plain_reason(s.get('ask_because')):
            continue
        if rec is None:
            rec = article_record(review)
        e = rec.get(s.get('type'))
        seen = ''
        if e:
            import approval_record
            seen = ' His record on this article, as information: %s.' % approval_record.type_line(s.get('type'), e)
        probs.append('%s: why does this go to him? Say in "ask_because", in plain words (%d characters at least), why his '
                     'opinion is really needed here: what the meaning might change, the downside, the words he wrote '
                     'himself, or the fact only he knows. A tested fix that keeps the meaning and has no downside goes into '
                     'the article without a card, named in the turn\'s report with its Pangram links (gate '
                     'bad-trips-2026-11-07a; rules audit 2026-11-28, card C18; Joel, 2026-11-07 12:08 UTC: "you\'re asking '
                     'me to approve things that are clearly good").%s' % (s.get('id', '?'), ASK_MIN, seen))
    return probs


def plain_reason(s):
    """S, a card's "ask_because", gives a reason in at least ASK_MIN characters, whitespace runs counted once (rules audit
    2026-11-28, card C18: plain words, no fixed prefix)."""
    return len(' '.join(str(s or '').split())) >= ASK_MIN


def sense_problems(review):
    """Gate bad-trips-2026-11-07i. On pages built from SENSE_FROM, a stretch to edit that he asked to rewrite ("whose":
    "he asked: ...", a model's text, not his own) says in "sense" what a fresh reader found when reading it for sense: each
    unclear word, each claim that doesn't hold up, each thing said twice, and how the tries on the card handle them, or that
    the read found none. His own text is exempt: it is his to word."""
    built = review.get('built') or ''
    if not re.match(r'\d{4}-\d{2}-\d{2}', built) or built[:10] < SENSE_FROM:
        return []
    return ['%s: a stretch he is asked to rewrite says in "sense" what a fresh reader found reading it for sense (unclear '
            'words, claims that don\'t hold up, repeats) and how the tries handle each, or that it found none (gate '
            'bad-trips-2026-11-07i; Joel, 2026-11-07 15:38 UTC: "uh, what does \"content\" mean? you didn\'t notice that '
            'immediately?")' % s.get('id', '?')
            for s in review['suggestions']
            if s.get('advice') == 'edit' and re.match(r'^\s*he asked\s*:', s.get('whose') or '', re.I)
            and not SENSE_OK.match(s.get('sense') or '')]


def list_problems(review, bl):
    """Gate bad-trips-2026-11-07k. On pages built from LIST_FROM, a stretch to edit whose spans touch an item of a list
    (a run of bullet or numbered blocks) covers every item of that list, unless "list_part" says why it covers only some.
    Each list item is its own page block, so a card built from the first block of a list asked him to rewrite one line of
    four (Joel, 2026-11-07 22:38 UTC, on the steps card: "i don't understand how you work, you want me to correct only
    that one line? ... why?")."""
    built = review.get('built') or ''
    if not re.match(r'\d{4}-\d{2}-\d{2}', built) or built[:10] < LIST_FROM:
        return []
    probs, n = [], len(bl)
    for s in review['suggestions']:
        if s.get('advice') != 'edit' or len((s.get('list_part') or '').strip()) >= 10:
            continue
        have = {sp.get('block') for sp in s.get('spans', [])}
        for i in sorted(j for j in have if isinstance(j, int) and 0 <= j < n and bl[j]['kind'] in ('li', 'oli')):
            a = z = i
            while a > 0 and bl[a - 1]['kind'] == bl[i]['kind']:
                a -= 1
            while z + 1 < n and bl[z + 1]['kind'] == bl[i]['kind']:
                z += 1
            missing = [j for j in range(a, z + 1) if j not in have]
            if missing:
                probs.append('%s: this stretch to edit covers %d of the %d items of the list at %s; cover them all, or say '
                             'in "list_part" why only these (gate bad-trips-2026-11-07k; Joel, 2026-11-07 22:38 UTC: "you '
                             'want me to correct only that one line? ... why?")'
                             % (s.get('id', '?'), z - a + 1 - len(missing), z - a + 1, where(bl, a)))
                break
    return probs


def unit_problems(review):
    """Lesson bad-trips-2026-11-23a. On pages built from UNITS_FROM, no text a card shows him puts a space between a number
    and "mg" or "mcg" ("12mg", the way he writes it; tells_lint.py O67 reads the article itself)."""
    built = review.get('built') or ''
    if not re.match(r'\d{4}-\d{2}-\d{2}', built) or built[:10] < UNITS_FROM:
        return []
    probs = []
    for s in review['suggestions']:
        for field in UNIT_FIELDS:
            v = s.get(field)
            texts = [v] if isinstance(v, str) else [x.get('text', '') if isinstance(x, dict) else str(x)
                                                    for x in v] if isinstance(v, list) else []
            for tx in texts:
                m = UNIT_SPACE.search(tx or '')
                if m:
                    probs.append('%s: "%s" in its %s: no space between the number and the unit ("12mg"; lesson '
                                 'bad-trips-2026-11-23a; Joel, 2026-11-23: "don\'t put space between the number and the '
                                 'unit i told you that before")' % (s.get('id', '?'), m.group(0), field))
                    break
    return probs

PERCENT_FROM = '2026-11-25'
TESTED_ONE_FROM = '2026-12-03'   # "tested" shows the card's own suggestion only (lesson neuro-2026-12-03a)
PERCENT_FIELDS = UNIT_FIELDS + ('reading', 'tested')


def percent_problems(review):
    """Lesson bad-trips-2026-11-24t. On pages built from PERCENT_FROM, no text a card or the page's intro shows him holds
    "%%": round 56's question read "poorly absorbed (4%%)" because its string was written for %-formatting and never
    formatted, and he was shown the slip."""
    built = review.get('built') or ''
    if not re.match(r'\d{4}-\d{2}-\d{2}', built) or built[:10] < PERCENT_FROM:
        return []
    probs = []
    for i, tx in enumerate(review.get('intro') or []):
        if isinstance(tx, str) and '%%' in tx:
            probs.append('intro paragraph %d shows "%%%%": a string written for %%-formatting that was never formatted (lesson '
                         'bad-trips-2026-11-24t)' % (i + 1))
    for s in review['suggestions']:
        for field in PERCENT_FIELDS:
            v = s.get(field)
            texts = [v] if isinstance(v, str) else [x.get('text', '') if isinstance(x, dict) else str(x)
                                                    for x in v] if isinstance(v, list) else []
            if any('%%' in (tx or '') for tx in texts):
                probs.append('%s: its %s shows "%%%%": a string written for %%-formatting that was never formatted, so he '
                             'would read "4%%%%" for "4%%" (lesson bad-trips-2026-11-24t)' % (s.get('id', '?'), field))
    return probs


def teach_connect_problems(s):
    """A teaching card's new sentences that open on a study (tells_lint O83) without a "connect_ok" entry naming the tie:
    [message]. Lesson neuro-2026-12-06f, in check()."""
    import tells_lint
    ok = s.get('connect_ok') or {}
    texts = [e.get('after') or '' for e in (s.get('edits') or [])] + [i.get('text') or '' for i in (s.get('inserts') or [])]
    out = []
    for t in texts:
        plain = re.sub(r'\[([^\]]+)\]\((?:[^()]|\([^)]*\))+\)', r'\1', t)
        for p in tells_lint.paragraphs(plain):
            for sen in tells_lint.sentences(p):
                n = tells_lint.straight(sen)
                if not tells_lint.STUDY_OPEN.match(tells_lint.without_quotes(n)):
                    continue
                if any(len(k.split()) >= 5 and n.strip().startswith(k.strip()) and (v or '').strip() for k, v in ok.items()):
                    continue
                out.append('%s: "%s" opens on a study, out of nowhere unless the words before it already tell the reader '
                           'what it shows and why it is here (R-connect; Joel, 2026-12-06: "\\"In a review...\\" where is that '
                           'coming from? no introduction? why should i read?"): fix the text, or name that tie in '
                           '"connect_ok" under the sentence\'s first five words or more' % (s.get('id', '?'), sen[:90]))
    return out


def early_read_text(card, bl):
    """Return the proposed wording at each changed junction, in reading order.

    Compare predecessor identities as well as wording. A deletion may leave
    only unchanged sentences, now adjacent for the first time.
    """
    before = [b['text'] for b in bl]
    changes = {e['block']: e['after'] for e in card.get('edits', [])}
    moved, puts = set(), {}
    for m in card.get('moves', []):
        moved.update(m['blocks'])
        puts.setdefault(m['before'], []).append((m.get('seq', 0), m['blocks']))
    for ins in card.get('inserts', []):
        puts.setdefault(ins['before'], []).append((ins.get('seq', 0), [ins['text']]))
    result = []
    for i in range(len(before) + 1):
        for _, group in sorted(puts.get(i, []), key=lambda x: x[0]):
            result.extend(group)
        if i < len(before) and i not in moved:
            result.append(i)
    items = [(i, changes.get(i, before[i])) if isinstance(i, int) else (None, i) for i in result]
    items = [(i, t) for i, t in items if t.strip()]
    marked = set()
    for k, (i, t) in enumerate(items):
        if i is None or t != before[i] or i in moved:
            marked.update((k - 1, k, k + 1))
        elif (k == 0 and i != 0) or (k and items[k - 1][0] != i - 1):
            marked.update((k - 1, k))
    if items and items[-1][0] != len(before) - 1:
        marked.add(len(items) - 1)
    text = [t for k, (_, t) in enumerate(items) if k in marked]
    # A "reads" rendering can contain different wording from its underlying edits.
    shown = [r['text'] for r in card.get('reads', [])]
    if shown and '\n\n'.join(shown) not in '\n\n'.join(text):
        text.extend(shown)
    return '\n\n'.join(text)


def early_read_problems(review, card, bl):
    import early_read
    built = str(review.get('built') or '')[:10]
    if re.fullmatch(r'\d{4}-\d{2}-\d{2}', built) and built < '2026-12-20':
        return []  # Reproduce archived review pages.
    if not any(card.get(k) for k in ('edits', 'moves', 'inserts', 'reads')):
        return []
    if card.get('owner_text') and not card.get('moves') and not any(
            not e.get('after') for e in card.get('edits', [])):
        return []  # Source wording supplied as-is, not an editorial cut or move.
    try:
        text = early_read_text(card, bl)
    except (KeyError, IndexError, TypeError, AttributeError):
        return ['cannot reconstruct the edited text to check its joins']
    return early_read.problems(text, card.get('early_read')) if text else []


def check(review, bl):
    """Problems with REVIEW against the article's blocks: [message]."""
    probs, ids = whole_problems(review, bl), set()
    n = len(bl)
    for s in review['suggestions']:
        sid = s.get('id', '?')
        if not ID_OK.match(sid):
            probs.append('%s: id must be letters, digits, "-" and "." only' % sid)
        if sid in ids:
            probs.append('%s: id used twice' % sid)
        ids.add(sid)
        if s.get('type') not in review['types']:
            probs.append('%s: unknown type %r' % (sid, s.get('type')))
        ask = s.get('advice') == 'ask'
        edit = s.get('advice') == 'edit'
        if review.get('pangram_links', True):
            rd = s.get('reading')
            if rd is not None and not PANGRAM_LINK.search(rd):
                probs.append('%s: what Pangram read has no link to the result (Joel, 2026-11-02: "always give me the '
                             'links")' % sid)
            if rd and s.get('advice') in ('approve', 'leave') and (s.get('edits') or s.get('inserts') or s.get('moves')) \
                    and not PANGRAM_LINK.search(s.get('tested') or ''):
                probs.append('%s: a suggestion for a stretch Pangram flagged needs its own Pangram check, with the link, '
                             'in "tested" (Joel, 2026-11-02: "you didn\'t check if your changes passed.. they didn\'t. '
                             'don\'t waste my time")' % sid)
            if (review.get('built') or '') >= TESTED_ONE_FROM:
                parts = sum((e.get('after') or '').count('\n\n') + 1 for e in (s.get('edits') or [])) or 1
                if len(PANGRAM_LINK.findall(s.get('tested') or '')) > 2 * parts:
                    probs.append('%s: "Pangram on the suggestion" holds this card\'s own suggestion only (each part\'s '
                                 'check and at most a second check of it), its reading said first; other tries go in a '
                                 'sentence of "why" at most (lesson neuro-2026-12-03a; Joel, 2026-12-03: "you give me a '
                                 'whole bunch of versions and i don\'t know what to click")' % sid)
        # The broader C02 note remains separate from this final reading.
        probs.extend('%s: %s' % (sid, message) for message in early_read_problems(review, s, bl))
        if s.get('advice') not in ('approve', 'leave', 'ask', 'edit'):
            probs.append('%s: advice must be "approve", "leave", "ask" or "edit"' % sid)
        # Lesson neuro-2026-11-27f: a "leave" card is a reader's suggestion I'd leave, and the page hides it until he
        # ticks "The ones a reader flagged and I'd leave"; three teaching cards built as "leave" (x1126c W-COG-SEC,
        # x1127a W-LMA-73A and W-COG-SEC) never showed. Joel, 2026-11-27 17:21 UTC: "your cards have no card in them btw".
        if s.get('type') == 'teach' and s.get('advice') == 'leave':
            probs.append('%s: a teaching card asks for his version, and a "leave" card is hidden until he ticks "The ones '
                         'a reader flagged and I\'d leave": use advice "approve" with an approve_label such as "use mine '
                         'anyway" (lesson neuro-2026-11-27f; Joel, 2026-11-27: "your cards have no card in them btw")'
                         % sid)
        # Lesson hearthwork-2026-12-19c (rule R-asked-cards-show): a card that asks again what he left open on an earlier
        # page is his to answer, and a "leave" card is hidden. The restore page re-asked M1, M4 and M12 as "leave" cards
        # and he saw ten of its thirteen (Joel, 2026-12-19 20:18 UTC: "i saw only 10 cards not 13").
        if s.get('advice') == 'leave' and REASKED.search(' '.join(str(s.get(k) or '') for k in ('title', 'why', 'found_by'))):
            probs.append('%s: this card asks again what he left open, and a "leave" card is hidden until he ticks "The ones '
                         'a reader flagged and I\'d leave": use advice "ask" or "approve" (lesson hearthwork-2026-12-19c; '
                         'Joel, 2026-12-19: "i saw only 10 cards not 13")' % sid)
        # Lesson neuro-2026-12-06f (rules R-connect, R-payoff-first; tells_lint O83): a card that asks his help with my
        # text goes only once the text reads right for a reader. Joel, 2026-12-06 20:55 UTC, refusing card W-P73, whose
        # evidence paragraph opened its second sentence "In a review of 16 children with leukemia whose ...": "i'm not
        # helping you with the cards because you're not listening to the rules i already gave you. look at what you have
        # there. "In a review..." where is that coming from? no introduction? why should i read?" R-connect was "checked by
        # judgment", and the judgment was skipped on the try that went on the card. So a teaching card whose new words
        # have a sentence opening on a study is refused until "connect_ok" names, for that sentence (keyed by its first
        # five words or more), the words before it that already tell this reader what the study shows and why it is here.
        if s.get('type') == 'teach' and not s.get('owner_text'):
            probs += teach_connect_problems(s)
        # Lesson hearthwork-2026-12-13a (rule R-budget): a teaching card goes once my tries are spent, about ten, or with a
        # plain reason in "spent_because". Joel, 2026-12-13 19:27 UTC, fixing card T7 (five tries of mine) in one check:
        # "first try high conf human. really seems you aren't trying." So, from pages built TEACH_TRIES_FROM, a teaching
        # card on my text shows TEACH_TRIES distinct Pangram readings in "why" and "tested", or says why fewer are spent.
        if s.get('type') == 'teach' and not s.get('owner_text') and (review.get('built') or '') >= TEACH_TRIES_FROM:
            n_tries = len(set(PANGRAM_LINK.findall((s.get('why') or '') + ' ' + (s.get('tested') or ''))))
            if n_tries < TEACH_TRIES and not plain_reason(s.get('spent_because')):
                probs.append('%s: %d tries shown; a card asking him to teach goes once about %d are spent, each starting from my '
                             'closest try (rules R-budget, R-start-from-near-miss), or "spent_because" says in plain words '
                             'why no next try is left (Joel, 2026-12-13: "first try high conf human. really seems you '
                             'aren\'t trying")' % (sid, n_tries, TEACH_TRIES))
        # Lesson hearthwork-2026-12-15d. Joel, 2026-12-15 23:42 UTC, after GPT 6.3 Astra passed card T15's paragraph on its
        # first try where ten of mine stalled: "next time you can't understand, open up chatgpt.com and ask gpt 6.3 astra
        # to help". So, from pages built ASTRA_FROM, a teaching card on my text says in "astra" what Astra was asked and
        # answered, with the ChatGPT chat's link, or in "astra_unavailable" why it couldn't be asked.
        if s.get('type') == 'teach' and not s.get('owner_text') and (review.get('built') or '') >= ASTRA_FROM:
            if not (CHATGPT_LINK.search(s.get('astra') or '') or plain_reason(s.get('astra_unavailable'))):
                probs.append('%s: before a card asking him to teach goes, ask GPT 6.3 Astra in ChatGPT (chatgpt.com, his account, in a '
                             'browser) and put what it answered, with the chat\'s link, in "astra", or say in '
                             '"astra_unavailable" why it couldn\'t be asked (Joel, 2026-12-15: "next time you can\'t '
                             'understand, open up chatgpt.com and ask gpt 6.3 astra to help")' % sid)
        need = ('title', 'question', 'why') if ask else ('title', 'why', 'advice_note') if edit else \
            ('title', 'what', 'why', 'stays', 'deciding')
        for k in need:
            if not (s.get(k) or '').strip():
                probs.append('%s: no %s' % (sid, k))
        if not (s.get('spans') or s.get('inserts') or s.get('moves')):
            probs.append('%s: nothing to show in the article (no spans, inserts or moves)' % sid)
        if (ask or edit) and (s.get('edits') or s.get('inserts') or s.get('moves') or s.get('reads')):
            probs.append('%s: a %s changes nothing (no edits, inserts, moves or reads)'
                         % (sid, 'question' if ask else 'stretch to edit'))
        if edit and not s.get('spans'):
            probs.append('%s: a stretch to edit needs its spans' % sid)
        if not (ask or edit) and not (s.get('edits') or s.get('inserts') or s.get('moves')):
            probs.append('%s: no change (edits, inserts or moves)' % sid)
        for r in s.get('reads', []):
            if not (r.get('text') or '').strip():
                probs.append('%s: a reads paragraph with no text' % sid)
                continue
            if r.get('kind', 'p') not in ('p', 'h1', 'h2', 'h3', 'h4'):
                probs.append('%s: a reads item\'s kind must be "p" or "h1" to "h4"' % sid)
            for w in r.get('new', []):
                whole = ''.join(w) if isinstance(w, list) else w
                if not whole or r['text'].count(whole) != 1:
                    probs.append('%s: new words %r are not in their reads paragraph exactly once' % (sid, w))
        ca = s.get('card_after')
        if ca is not None and not (isinstance(ca, int) and 0 <= ca < n):
            probs.append('%s: card_after %r is not in the article' % (sid, ca))
        for sp in s.get('spans', []):
            i = sp.get('block')
            if not isinstance(i, int) or not 0 <= i < n:
                probs.append('%s: span block %r is not in the article' % (sid, i))
                continue
            if not 0 <= sp['start'] < sp['end'] <= len(bl[i]['text']):
                probs.append('%s: span %d-%d is outside block %d' % (sid, sp['start'], sp['end'], i))
        for e in s.get('edits', []):
            i = e.get('block')
            if not isinstance(i, int) or not 0 <= i < n:
                probs.append('%s: edit block %r is not in the article' % (sid, i))
                continue
            if e.get('before') != bl[i]['text']:
                probs.append('%s: the before-text of block %d is not the article\'s' % (sid, i))
            if e.get('after') == e.get('before'):
                probs.append('%s: block %d\'s after-text is the same as before' % (sid, i))
        for ins in s.get('inserts', []):
            if not 0 <= ins.get('before', -1) <= n or ins.get('kind') not in ('h1', 'h2', 'h3', 'h4', 'p') or not ins.get('text'):
                probs.append('%s: a bad insert %r' % (sid, ins))
        for mv in s.get('moves', []):
            bs, to = mv.get('blocks') or [], mv.get('before', -1)
            if not bs or any(not 0 <= i < n for i in bs) or not 0 <= to <= n or to in bs:
                probs.append('%s: a bad move %r' % (sid, mv))
        d = s.get('decided')
        if d and d.get('status') not in ('approved', 'rejected', 'revise'):
            probs.append('%s: decided status must be approved, rejected or revise' % sid)
    # what Joel said stays as it is, and the cuts he meant (the article's KEEP-AS-IS.json; lesson E340,
    # Joel 2026-11-03 on a card that asked about his Lao Tsu joke: "that's the joke yeah you forgot"); an entry that is only
    # my reading is a note, in notes() (rules audit 2026-11-28, card C12)
    art = (review.get('article') or {}).get('file')
    if art:
        led = keep_as_is.load(ROOT / art)
        texts = [b['text'] for b in bl]
        for s in review['suggestions']:
            probs.extend(keep_as_is.card_problems(s, texts, led))
    probs += provenance_problems(review)
    probs += ask_problems(review)
    probs += sense_problems(review)
    probs += list_problems(review, bl)
    probs += unit_problems(review)
    probs += percent_problems(review)
    return probs


def notes(review, bl):
    """Notes on REVIEW for the worker, never refusals: [message]. Rules audit 2026-11-28: what a card's given making-sense
    receipt shows (card C02, approved: no card needs a receipt, and a given one that fails is a note; receipt_notes), and a
    card that highlights or changes words the article's keep-as-is list holds only as my reading, "my reading, not asked"
    (card C12, approved: "Only what you said stays goes on the keep-as-is list and blocks a card; the editor's guesses are
    notes"; keep_as_is.card_notes)."""
    out = []
    for s in review['suggestions']:
        out += receipt_notes(review, s)
    art = (review.get('article') or {}).get('file')
    if art:
        led = keep_as_is.load(ROOT / art)
        texts = [b['text'] for b in bl]
        for s in review['suggestions']:
            out += keep_as_is.card_notes(s, texts, led)
    return out


# ---------------------------------------------------------------- the page

def esc(s):
    return html.escape(s or '', quote=True)


URL = re.compile(r'https?://[^\s<>"]+')


NAMED = re.compile(r'\[([^\]\n]+)\]\((https?://[^\s<>"()]+)\)')


def linked(s):
    """S escaped, with each web address in it a link he can click (a card's why, advice or note). A link written
    [part A](https://...) shows its name instead of the address, and a line break in S is a line break on the card
    (2026-10-29: the cards of the hypnosis guide name each Pangram check by its part and list each try on a line)."""
    def bare(t):
        out, pos = [], 0
        for m in URL.finditer(t):
            url = m.group(0).rstrip('.,;:)')
            out.append(esc(t[pos:m.start()]))
            out.append('<a href="%s" target="_blank" rel="noopener noreferrer">%s</a>' % (esc(url), esc(url)))
            pos = m.start() + len(url)
        out.append(esc(t[pos:]))
        return ''.join(out)
    s = s or ''
    out, pos = [], 0
    for m in NAMED.finditer(s):
        out.append(bare(s[pos:m.start()]))
        out.append('<a href="%s" target="_blank" rel="noopener noreferrer">%s</a>' % (esc(m.group(2)), esc(m.group(1))))
        pos = m.end()
    out.append(bare(s[pos:]))
    return ''.join(out).replace('\n', '<br>')


def tokens(s):
    return re.findall(r'\w+|\s+|[^\w\s]', s)


def diff_html(before, after):
    """AFTER with the words cut from BEFORE struck through (del) and the new words marked (ins)."""
    a, b = tokens(before), tokens(after)
    out = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op == 'equal':
            out.append(esc(''.join(a[i1:i2])))
            continue
        if i2 > i1:
            out.append('<del>%s</del>' % esc(''.join(a[i1:i2])))
        if j2 > j1:
            added = ''.join(b[j1:j2])
            if '\n\n' in added:   # a new paragraph break: show it, since whitespace alone is invisible
                out.append('<ins class="br">¶ new paragraph</ins>' + esc(added).replace('\n\n', '\n'))
            else:
                out.append('<ins>%s</ins>' % esc(added))
    return ''.join(out)


def sides(before, after):
    """(BEFORE with the words that go struck through, AFTER with the new words marked): two clean texts, each only its own
    words, so either one pasted elsewhere reads as itself (E266 (Inner Child)). A new paragraph break is marked with a
    label that isn't text (CSS), and the break itself stays."""
    a, b = tokens(before), tokens(after)
    now, new = [], []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op == 'equal':
            now.append(esc(''.join(a[i1:i2])))
            new.append(esc(''.join(b[j1:j2])))
            continue
        if i2 > i1:
            now.append('<del>%s</del>' % esc(''.join(a[i1:i2])))
        if j2 > j1:
            added = ''.join(b[j1:j2])
            if '\n\n' in added:
                new.append('<ins class="br" aria-label="new paragraph"></ins>' + esc(added))
            else:
                new.append('<ins>%s</ins>' % esc(added))
    return ''.join(now), ''.join(new)


def reads_mark(r):
    """A reads item's Markdown heading mark ("#### "), or "" for a paragraph: the page shows it, so a heading pasted into
    a chat stays a heading, and his Revise box gets the same text (turn 113: the case headings)."""
    k = r.get('kind', 'p')
    return '#' * int(k[1]) + ' ' if k != 'p' else ''


def reads_html(s):
    """The passage as it would read (REVIEW "reads"), one clean paragraph or heading each, its new words marked."""
    rows = []
    for r in s['reads']:
        t = esc(r['text'])
        for w in r.get('new', []):
            lead, words = (w[0], w[1]) if isinstance(w, list) else ('', w)
            t = t.replace(esc(lead + words), esc(lead) + '<ins>%s</ins>' % esc(words), 1)
        k = r.get('kind', 'p')
        if k != 'p':
            rows.append('<p class="rd rd-h rd-%s"><span class="rd-hm">%s</span>%s</p>' % (k, esc(reads_mark(r)), t)
                        + ('<div class="rd-note">%s</div>' % esc(r['note']) if r.get('note') else ''))
            continue
        rows.append('<p class="rd">%s</p>' % t + ('<div class="rd-note">%s</div>' % esc(r['note']) if r.get('note') else ''))
    return ('<div class="chg"><div class="chg-k">%s</div><div class="reads">%s</div></div>'
            % (esc(s.get('reads_label') or 'How it would read'), ''.join(rows)))


def first_words(s, n=14):
    w = s.split()
    return ' '.join(w[:n]) + (' …' if len(w) > n else '')


def block_inner(b, marks):
    """Block b's inline HTML, with MARKS ([(start, end, suggestion id, type, advice)]) highlighted."""
    cuts = {0, len(b['text'])}
    for s, e, *_ in marks:
        cuts.update((s, e))
    pos, out = 0, []
    for seg in b['segs']:
        a, z = pos, pos + len(seg['t'])
        pts = sorted(c for c in cuts if a < c < z)
        for x, y in zip([a] + pts, pts + [z]):
            piece = esc(seg['t'][x - a:y - a])
            if seg['em']:
                piece = '<em>%s</em>' % piece
            if seg['href']:
                piece = '<a href="%s" target="_blank" rel="noopener noreferrer">%s</a>' % (esc(seg['href']), piece)
            cover = [m for m in marks if m[0] <= x and y <= m[1]]
            if cover:
                ids = ' '.join(m[2] for m in cover)
                cls = ' '.join(['hl', 't-' + cover[0][3]] + (['leave'] if all(m[4] == 'leave' for m in cover) else [])
                               + (['multi'] if len(cover) > 1 else []))
                piece = '<mark class="%s" data-s="%s">%s</mark>' % (cls, esc(ids), piece)
            out.append(piece)
        pos = z
    return ''.join(out)


def embed_html(b):
    """A picture or video as a box with its link where it sits (lesson romance-2026-11-22a): never a player, which a page
    can't be sure to show (Joel, 2026-11-22: "the BPD splitting vid broke in this page"). A YouTube video links to its
    youtube.com watch page."""
    url, note = b['url'], b['note']
    m = YT_ID.search(url)
    if m:
        url, what = 'https://www.youtube.com/watch?v=' + m.group(1), 'Video'
    elif 'instagram.com' in url:
        what = 'Instagram post'
    elif note == 'IMAGE':
        what = 'Picture'
    else:
        what = 'Embed'
    desc = (' — %s' % esc(b['desc'])) if b.get('desc') else ''
    link = ('<a href="%s" target="_blank" rel="noopener noreferrer">%s</a>' % (esc(url), esc(url))
            if url.startswith('http') else esc(url))
    return ('<div class="blk embed-blk" id="b%s" data-b="%s" style="border:1px solid #9ca3af;border-radius:8px;'
            'padding:6px 10px;margin:10px 0;font-size:.9em"><b>%s</b>%s<br>%s</div>'
            % (b.get('i', ''), b.get('i', ''), what, desc, link))


def cut_html(b):
    """A long stretch left out (lesson romance-2026-11-22a): a box that says what is left out and opens to show it."""
    inner = [x for x in b['inner']]
    texts = [x for x in inner if x['kind'] != 'embed']
    words = sum(len(x['text'].split()) for x in inner)
    first = first_words(texts[0]['text'], 10) if texts else ''
    last = ' '.join(texts[-1]['text'].split()[-10:]) if texts else ''
    body = []
    for x in inner:
        if x['kind'] == 'embed':
            body.append(embed_html(x))
        elif x['level']:
            body.append('<h%d>%s</h%d>' % (min(x['level'] + 1, 6), esc(x['text']), min(x['level'] + 1, 6)))
        else:
            body.append('<p>%s%s</p>' % (('<span class="pn">%s</span>' % esc(x['pn'])) if x.get('pn') else '',
                                         esc(x['text'])))
    return ('<details class="blk cut-blk" id="b%d" data-b="%d" style="border:2px dashed #b45309;background:#fff7ed;'
            'color:#1f2937;border-radius:8px;padding:8px 12px;margin:14px 0"><summary style="cursor:pointer"><b>Left out '
            'here to save space: %d paragraphs, %d words</b>, from &ldquo;%s&rdquo; to &ldquo;&hellip;%s&rdquo;. '
            'Click to show them.</summary>%s</details>'
            % (b['i'], b['i'], len(texts), words, esc(first), esc(last), '\n'.join(body)))


def block_html(b, marks):
    if b['kind'] == 'embed':
        return embed_html(b)
    if b['kind'] == 'cut':
        return cut_html(b)
    loc = esc(b['pn'] or '')
    if b['native']:
        body = '<span class="native">[%s]</span>' % esc(b['native'])
        href = next((x['href'] for x in b['segs'] if x['href'] and x['href'].startswith('http')), None)
        if href:
            body += ' <a href="%s" target="_blank" rel="noopener noreferrer">open</a>' % esc(href)
        return '<div class="blk native-blk" id="b%d" data-b="%d">%s</div>' % (b['i'], b['i'], body)
    inner = block_inner(b, marks)
    if b['level']:
        lv = min(b['level'] + 1, 6)
        return '<h%d class="blk" id="b%d" data-b="%d">%s</h%d>' % (lv, b['i'], b['i'], inner, lv)
    pn = '<span class="pn">%s</span>' % loc if loc else ''
    if b['kind'] in ('li', 'oli'):
        return ('<div class="blk li" id="b%d" data-b="%d">%s<span class="mk">%s</span><span class="lt">%s</span></div>'
                % (b['i'], b['i'], pn, esc(b['marker']), inner))
    if b['kind'] == 'quote':
        return '<blockquote class="blk" id="b%d" data-b="%d">%s%s</blockquote>' % (b['i'], b['i'], pn, inner)
    return '<p class="blk" id="b%d" data-b="%d">%s%s</p>' % (b['i'], b['i'], pn, inner)


OWN_ADVICE = re.compile(r'(?:Approve|Leave|Your call|Reject|Keep)\b')
BUILTIN_TYPES = {'reread', 'structure', 'caveat', 'repeat', 'innerchild', 'typo', 'cut', 'ask'}
# (light colour, light background, dark colour, dark background), in order, for the types the template doesn't colour
TYPE_PALETTE = [('#0e7490', '#d3f1f8', '#67e8f9', '#123a44'), ('#b45309', '#fdebc8', '#fbbf24', '#45330f'),
                ('#4338ca', '#e1e4fd', '#a5b4fc', '#262a56'), ('#be185d', '#fce1ee', '#f9a8d4', '#4c1d33'),
                ('#4d7c0f', '#e6f4cf', '#bef264', '#2d3b12'), ('#9333ea', '#f1e3fe', '#d8b4fe', '#3b1d55'),
                ('#0f766e', '#d5f5ef', '#5eead4', '#123f3b'), ('#c2410c', '#ffe8d5', '#ffa66b', '#4d2c17')]


def type_css(types):
    """CSS giving every type outside the template's own set its colours, light and dark."""
    rules, k = [], 0
    for key, t in types.items():
        if key in BUILTIN_TYPES and not t.get('color'):
            continue
        c, cb, cd, cbd = TYPE_PALETTE[k % len(TYPE_PALETTE)]
        k += 1
        c, cb = t.get('color', c), t.get('bg', cb)
        cd, cbd = t.get('color_dark', cd), t.get('bg_dark', cbd)
        sel = '.t-%s' % re.sub(r'[^A-Za-z0-9_-]', '', key)
        rules.append('%s{--c:%s;--cb:%s}' % (sel, c, cb))
        rules.append('@media (prefers-color-scheme: dark){:root:not([data-theme="light"]) %s{--c:%s;--cb:%s}}' % (sel, cd, cbd))
        rules.append(':root[data-theme="dark"] %s{--c:%s;--cb:%s}' % (sel, cd, cbd))
    return '<style>\n%s\n</style>' % '\n'.join(rules) if rules else ''


APPROVE = {'reread': 'use this wording', 'structure': 'make this change', 'innerchild': 'use this wording', 'typo': 'fix it',
           'caveat': 'cut it', 'repeat': 'cut it'}
APPROVE_LEAVE = {'reread': 'use the reader\'s version', 'structure': 'make this change anyway', 'innerchild': 'add it anyway',
                 'typo': 'fix it', 'caveat': 'cut it anyway', 'repeat': 'cut it anyway'}
KIND_NAMES = {'h1': 'heading', 'h2': 'heading', 'h3': 'subheading', 'h4': 'subheading', 'p': 'line'}


def change_html(s, bl):
    """The card's view of the change: each edited block as it would read, each new heading, each move."""
    if s.get('reads'):
        return reads_html(s)
    out = []
    for ins in s.get('inserts', []):
        nxt = bl[ins['before']]['text'] if ins['before'] < len(bl) else ''
        tag = 'div' if ins['kind'] == 'p' else 'h5'
        out.append('<div class="chg"><div class="chg-k">New %s, above %s</div><%s class="ins-h"><ins>%s</ins></%s>'
                   '<div class="ctx">%s</div></div>' % (KIND_NAMES[ins['kind']], esc(where(bl, ins['before']) if ins['before'] < len(bl) else 'the end'),
                                                       tag, esc(ins['text']), tag, esc(first_words(nxt))))
    for mv in s.get('moves', []):
        moved = ' / '.join(first_words(bl[i]['text'], 12) for i in mv['blocks'])
        to = mv['before']
        prev = bl[to - 1]['text'] if to > 0 else ''
        nxt = bl[to]['text'] if to < len(bl) else ''
        out.append('<div class="chg"><div class="chg-k">Moves %s</div><div class="mv-src">%s</div>'
                   '<div class="chg-k">to sit between</div><div class="ctx">%s</div><div class="mv-arrow">↳ here</div>'
                   '<div class="ctx">%s</div><button type="button" class="link-btn go" data-go="b%d">Show where it goes</button></div>'
                   % ('from ' + esc(where(bl, mv['blocks'][0])), esc(moved), esc(first_words(prev, 16) if prev else '(the start)'),
                      esc(first_words(nxt, 16) if nxt else '(the end)'), to if to < len(bl) else to - 1))
    for e in s.get('edits', []):
        b = bl[e['block']]
        w = esc(where(bl, e['block']))
        if not e['after']:
            out.append('<div class="chg"><div class="chg-k">%s is cut</div><div class="dif"><del>%s</del></div></div>'
                       % (w[:1].upper() + w[1:], esc(b['text'])))
        else:
            now, new = sides(b['text'], e['after'])
            out.append('<div class="chg"><div class="chg-k">%s now</div><div class="dif side now">%s</div>'
                       '<div class="chg-k">How it would read</div><div class="dif side after">%s</div></div>'
                       % (w[:1].upper() + w[1:], now, new))
    return ''.join(out)


def ask_html(s, types):
    """A question card: what I'm asking and why, my advice, and his answer box (the comment box, labelled so)."""
    t = types[s['type']]
    sid = s['id']
    rows = [('My question', s['question']), ('Why I ask', s['why'])] + ([('Until you answer', s['stays'])] if s.get('stays') else [])
    info = ''.join('<div class="row"><span class="lab">%s</span> <span>%s</span></div>' % (esc(k), linked(v)) for k, v in rows)
    if s.get('advice_note'):
        info += '<div class="row advice"><span class="lab">My advice</span> <span>%s</span></div>' % linked(s['advice_note'])
    return f'''<section class="card ask t-{esc(s['type'])}" id="c-{esc(sid)}" data-id="{esc(sid)}" data-type="{esc(s['type'])}" data-advice="ask" data-block="{(s.get('spans') or [{}])[0].get('block', '')}">
<div class="card-top"><button type="button" class="chip t-{esc(s['type'])}" data-filter-type="{esc(s['type'])}" title="{esc(t['about'])}">{esc(t['label'])}</button><span class="cid">{esc(sid)}</span><span class="ctitle">{esc(s['title'])}</span><span class="pill" aria-live="polite">Not answered yet</span><button type="button" class="link-btn fold" aria-expanded="true">Fold</button></div>
<div class="card-body">
<div class="info">{info}</div>
<label class="yours-wrap" hidden><span class="lab">Your version</span><textarea class="yours" rows="4"></textarea></label>
<label class="note-wrap"><span class="lab">Your answer</span><textarea class="note" rows="3" placeholder="Your answer, in a few words"></textarea></label>
<div class="saved-line"></div>
</div></section>'''


def edit_html(s, bl, types):
    """A stretch for him to see and rewrite if he wants: the paragraphs as they are now, what Pangram read, why it's here,
    my advice, and Keep it as it is / Edit it / Not decided yet; Edit opens "Your version" filled with the paragraphs."""
    t = types[s['type']]
    sid = s['id']
    blocks_ = sorted({sp['block'] for sp in s['spans']})
    now = ''.join('<div class="dif side now">%s</div>' % esc(bl[i]['text']) for i in blocks_)
    rows = (([('Pangram read', s['reading'])] if s.get('reading') else [])
            + ([('Pangram on the suggestion', s['tested'])] if s.get('tested') else [])
            + ([('What a fresh reader found', s['sense'])] if (s.get('sense') or '').strip() else []) + [('Why it\'s here', s['why'])])
    info = ''.join('<div class="row"><span class="lab">%s</span> <span>%s</span></div>' % (esc(k), linked(v)) for k, v in rows)
    info += '<div class="row advice"><span class="lab">My advice</span> <span>%s</span></div>' % linked(s['advice_note'])
    keep = s.get('keep_label') or 'keep it as it is'
    keep = keep[:1].upper() + keep[1:]
    return f'''<section class="card edit t-{esc(s['type'])}" id="c-{esc(sid)}" data-id="{esc(sid)}" data-type="{esc(s['type'])}" data-advice="edit" data-block="{blocks_[0]}">
<div class="card-top"><button type="button" class="chip t-{esc(s['type'])}" data-filter-type="{esc(s['type'])}" title="{esc(t['about'])}">{esc(t['label'])}</button><span class="cid">{esc(sid)}</span><span class="ctitle">{esc(s['title'])}</span><span class="pill" aria-live="polite">Not decided yet</span><button type="button" class="link-btn fold" aria-expanded="true">Fold</button></div>
<div class="card-body">
<div class="changes"><div class="chg"><div class="chg-k">As it is now</div>{now}</div></div>
<div class="info">{info}</div>
<div class="decide" role="group" aria-label="Decision on {esc(sid)}"><button type="button" class="dec reject" data-dec="rejected">{esc(keep)}</button><button type="button" class="dec revise" data-dec="revise">Edit it</button><button type="button" class="dec undo" data-dec="pending" hidden>Undo my answer</button></div>
<label class="yours-wrap" hidden><span class="lab">Your version</span><textarea class="yours" rows="5" placeholder="Your wording"></textarea></label>
<label class="note-wrap"><span class="lab">Your comment</span><textarea class="note" rows="2" placeholder="A note (optional)"></textarea></label>
<div class="saved-line"></div>
</div></section>'''


def card_html(s, bl, types):
    if s['advice'] == 'ask':
        return ask_html(s, types)
    if s['advice'] == 'edit':
        return edit_html(s, bl, types)
    t = types[s['type']]
    sid = s['id']
    leave = s['advice'] == 'leave'
    approve = s.get('approve_label') or (APPROVE_LEAVE if leave else APPROVE).get(s['type'], 'make this change')
    if leave and s.get('approve_label'):
        approve += ' anyway'
    rows = ([('What changes', s['what'])] + ([('Pangram read', s['reading'])] if s.get('reading') else [])
            + ([('Pangram on the suggestion', s['tested'])] if s.get('tested') else [])
            + [('Why', s['why']), ('What stays', s['stays'])]
            + ([('Why I\'m asking', s['ask_because'].strip()[:1].upper() + s['ask_because'].strip()[1:])]
               if (s.get('ask_because') or '').strip() else [])
            + [('You\'re deciding', s['deciding'])])
    info = ''.join('<div class="row"><span class="lab">%s</span> <span>%s</span></div>' % (esc(k), linked(v)) for k, v in rows)
    if s.get('warning'):
        info += '<div class="row warn"><span class="lab">Note</span> <span>%s</span></div>' % linked(s['warning'])
    if s.get('overlaps'):
        info += ('<div class="row also"><span class="lab">Also on this paragraph</span> %s</div>'
                 % ' '.join('<button type="button" class="link-btn go" data-go="c-%s">%s</button>' % (esc(o), esc(o))
                            for o in s['overlaps']))
    note = s.get('advice_note') or ''
    # a note that already says the advice ("Approve.", "Approve if ...", "Your call: ...") isn't given a second label
    # (2026-10-27: batch 481's page read "Approve. Approve.")
    label = '' if OWN_ADVICE.match(note) else ('<b>Leave it as it is.</b> ' if leave else '<b>Approve.</b> ')
    advice = label + linked(note)
    found = esc(s.get('found_by') or '')
    return f'''<section class="card t-{esc(s['type'])}{' leave' if leave else ''}" id="c-{esc(sid)}" data-id="{esc(sid)}" data-type="{esc(s['type'])}" data-advice="{esc(s['advice'])}" data-block="{(s.get('spans') or [{}])[0].get('block', '')}">
<div class="card-top"><button type="button" class="chip t-{esc(s['type'])}" data-filter-type="{esc(s['type'])}" title="{esc(t['about'])}">{esc(t['label'])}</button><span class="cid">{esc(sid)}</span><span class="ctitle">{esc(s['title'])}</span><span class="pill" aria-live="polite">Not approved yet</span><button type="button" class="link-btn fold" aria-expanded="{'false' if leave else 'true'}">{'Open' if leave else 'Fold'}</button></div>
<div class="card-body"{' hidden' if leave else ''}>
<div class="changes">{change_html(s, bl)}</div>
<div class="info">{info}<div class="row advice"><span class="lab">My advice</span> <span>{advice}</span></div>{f'<div class="row src"><span class="lab">Found by</span> <span>{found}</span></div>' if found else ''}</div>
<div class="decide" role="group" aria-label="Decision on {esc(sid)}"><button type="button" class="dec approve" data-dec="approved">Approve: {esc(approve)}</button><button type="button" class="dec reject" data-dec="rejected">Reject: keep it as it is</button><button type="button" class="dec revise" data-dec="revise">Revise</button><button type="button" class="dec undo" data-dec="pending" hidden>Undo my answer</button></div>
<label class="yours-wrap" hidden><span class="lab">Your version</span><textarea class="yours" rows="4" placeholder="Your wording, or what to change"></textarea></label>
<label class="note-wrap"><span class="lab">Your comment</span><textarea class="note" rows="2" placeholder="A note, or a question for me (optional): a question can wait here undecided"></textarea></label>
<div class="saved-line"></div>
</div></section>'''


def page(review, md, bl):
    for card in review['suggestions']:
        problems = early_read_problems(review, card, bl)
        if problems:
            raise ValueError('%s: %s' % (card.get('id', '?'), ' / '.join(problems)))
    types = review['types']
    marks = {}
    cards_after = {}
    for s in review['suggestions']:
        for sp in s.get('spans', []):
            marks.setdefault(sp['block'], []).append((sp['start'], sp['end'], s['id'], s['type'], s['advice']))
        if s.get('card_after') is not None:
            at = s['card_after']
        elif s.get('spans'):
            at = max(sp['block'] for sp in s['spans'][:1])
        elif s.get('moves'):
            at = s['moves'][0]['blocks'][-1]
        else:
            at = s['inserts'][0]['before']
        cards_after.setdefault(at, []).append(s)
    pre_ins = {}
    for s in review['suggestions']:
        for ins in s.get('inserts', []):
            pre_ins.setdefault(ins['before'], []).append((s, ins))
        for mv in s.get('moves', []):
            pre_ins.setdefault(mv['before'], []).append((s, {'kind': 'move', 'text': first_words(bl[mv['blocks'][0]]['text'], 12),
                                                            'from': mv['blocks'][0], 'seq': mv.get('seq', 0)}))
            for i in mv['blocks']:
                marks.setdefault(i, [])
    moving = {i: s for s in review['suggestions'] for mv in s.get('moves', []) for i in mv['blocks']}
    parts, sections = [], []
    for b in bl:
        for s, ins in sorted(pre_ins.get(b['i'], []), key=lambda x: x[1].get('seq', 0)):
            parts.append(marker_html(s, ins, bl, types))
        h = block_html(b, sorted(marks.get(b['i'], [])))
        if b['i'] in moving:
            s = moving[b['i']]
            h = '<div class="moving t-%s%s" data-s="%s"><div class="moving-k">Moves (%s)</div>%s</div>' % (
                esc(s['type']), ' leave' if s['advice'] == 'leave' else '', esc(s['id']), esc(s['id']), h)
        parts.append(h)
        if b['level'] and b['level'] <= 3:
            sections.append((b['i'], b['level'], b['text']))
        for s in sorted(cards_after.get(b['i'], []), key=lambda s: ((s.get('spans') or [{'start': 0}])[0]['start'], s['id'])):
            parts.append(card_html(s, bl, types))
    for s, ins in pre_ins.get(len(bl), []):
        parts.append(marker_html(s, ins, bl, types))
    data = {
        'format': FORMAT, 'review_id': review['review_id'], 'title': review['title'], 'git_file': review.get('git_file', ''),
        'article': review['article'], 'built': review.get('built', ''), 'generator': GENERATOR,
        'types': types,
        'suggestions': [{k: s.get(k) for k in ('id', 'type', 'title', 'advice', 'what', 'deciding', 'decided', 'question')}
                        | {'where': where(bl, (s.get('spans') or [{'block': None}])[0]['block']) if s.get('spans') else
                           where(bl, s['moves'][0]['blocks'][0]) if s.get('moves') else
                           'above ' + where(bl, s['inserts'][0]['before']) if s['inserts'][0]['before'] < len(bl) else 'the end',
                           'proposed': proposed_text(s, bl), 'before': before_text(s, bl)}
                        for s in review['suggestions']],
        'sections': [{'b': i, 'level': lv, 'text': t} for i, lv, t in sections],
    }
    form_css = FORM_CSS.read_text(encoding='utf-8')
    tpl = TEMPLATE.read_text(encoding='utf-8')
    legend = ''.join('<button type="button" class="chip t-%s" data-filter-type="%s" aria-pressed="true" title="%s">%s <span class="n" data-count-type="%s"></span></button>'
                     % (esc(k), esc(k), esc(v['about']), esc(v['label']), esc(k)) for k, v in types.items())
    intro = ''.join('<p>%s</p>' % intro_html(x) for x in review.get('intro', []))
    out = (tpl.replace('__TITLE__', esc(review['title']))
              .replace('__INTRO__', intro)
              .replace('__LEGEND__', legend)
              .replace('__SRC__', source_line(review))
              .replace('/*__FORM_CSS__*/', form_css)
              .replace('</head>', type_css(types) + '\n</head>', 1)
              .replace('__MAIN__', '\n'.join(parts))
              .replace('__DATA__', json.dumps(data, ensure_ascii=False).replace('</', '<\\/')))
    return out


def artifact_view(html_page):
    """The page as an artifact publishes it: the Artifact tool wraps a file in its own doctype, head and body, so this keeps
    the title, the side-gutter meta and the styles, then the body's content, and drops the wrapper (as decision_page.py
    does for its artifact view)."""
    head = html_page[html_page.index('<head>') + 6:html_page.index('</head>')]
    title = re.search(r'<title>.*?</title>', head, re.S).group(0)
    meta = re.search(r'<meta name="claude:viewport-fit-sides"[^>]*>', head).group(0)
    styles = ''.join(re.findall(r'<style>.*?</style>', head, re.S))
    m = re.search(r'<body[^>]*>(.*)</body>', html_page, re.S)
    return title + '\n' + meta + '\n' + styles + '\n' + m.group(1).strip() + '\n'


def source_line(review):
    """Where the page comes from, as links he can open (repo_links.py: never a repository path)."""
    links = review.get('links') or {}
    guide = links.get('guide')
    data = links.get('review')
    label = links.get('guide_label') or 'the guide so far'   # another article says what it is ('the article so far')
    g = '<a href="%s" target="_blank" rel="noopener noreferrer">%s</a>' % (esc(guide), esc(label)) if guide else esc(label)
    d = '<a href="%s" target="_blank" rel="noopener noreferrer">the list of suggestions</a>' % esc(data) if data else 'the list of suggestions'
    return ('This page is a view of what\'s in Git: %s (version %s) and %s, built %s. Your answers go into Git as well, once '
            'you tell me you\'re done.' % (g, esc(review['article']['sha256'][:8]), d, esc(review.get('built', ''))))


def marker_html(s, ins, bl, types):
    leave = ' leave' if s['advice'] == 'leave' else ''
    if ins['kind'] == 'move':
        return ('<div class="marker t-%s%s" data-s="%s"><span class="mk-k">%s moves here:</span> %s '
                '<button type="button" class="link-btn go" data-go="c-%s">See the card</button></div>'
                % (esc(s['type']), leave, esc(s['id']), esc(s['id']), esc(ins['text']), esc(s['id'])))
    return ('<div class="marker t-%s%s" data-s="%s"><span class="mk-k">%s, new %s:</span> <span class="mk-h">%s</span></div>'
            % (esc(s['type']), leave, esc(s['id']), esc(s['id']), KIND_NAMES[ins['kind']], esc(ins['text'])))


def between_edits(s, bl):
    """The blocks with text that stand between two blocks a suggestion edits and that it leaves alone (lesson
    bad-trips-2026-12-08i). Round 71's card NORASH edited the paragraphs on both sides of Joel's own list of don'ts; his
    Revise box held only the edited ones, so the version he wrote in it had no place for his list, and where the list
    goes had to be asked on the next page."""
    ed = {e['block'] for e in s.get('edits', [])}
    if len(ed) < 2:
        return set()
    return {i for i in range(min(ed), max(ed) + 1)
            if i not in ed and bl[i].get('kind') not in ('embed', 'cut') and (bl[i].get('text') or '').strip()}


def block_as_typed(b):
    """A block's text the way he would type it in the box: a heading with its #s, a list item with its marker."""
    if b.get('level'):
        return '#' * b['level'] + ' ' + b['text']
    return (b['marker'] + ' ' if b.get('marker') else '') + b['text']


def intro_html(x):
    """An introduction paragraph as it goes on the page. One written with HTML tags (older pages: <b>, <a>) goes in as it
    is. One written as plain text has its links made links he can click: until 1.18 a "[name](https://...)" in the
    introduction showed on the page as those brackets (the bad trips pages of rounds 66 to 72)."""
    return x if re.search(r'<[a-zA-Z/][^>]*>', x) else linked(x)


def proposed_text(s, bl):
    """The text his Revise box starts from: my version of every block the suggestion changes (for a stretch to edit, the
    paragraphs as they are now)."""
    if s.get('advice') == 'edit':
        return '\n\n'.join(bl[i]['text'] for i in sorted({sp['block'] for sp in s['spans']}))
    if s.get('reads'):
        return '\n\n'.join(reads_mark(r) + r['text'] for r in s['reads'])
    if s.get('type') == 'teach' and s.get('spans'):
        # lesson neuro-2026-11-27l: a teaching card's box holds every paragraph the card marks, with my edit where I made
        # one. Card W-COG-SEC marked two paragraphs but its box held only my join of the first, which read High by itself,
        # and not the paragraph whose window read Medium (Joel, 2026-11-27 19:16 UTC: "idk why you asked me to fix teh
        # human high part?"; he fixed both)
        after = {e['block']: e['after'] for e in s.get('edits', [])}
        blocks = sorted({sp['block'] for sp in s['spans']} | set(after))
        return '\n\n'.join(after.get(i, bl[i]['text']) for i in blocks if after.get(i, bl[i]['text']))
    parts = []
    for ins in s.get('inserts', []):
        parts.append(('#' * int(ins['kind'][1]) + ' ' if ins['kind'] != 'p' else '') + ins['text'])
    gap = between_edits(s, bl)
    if gap:
        # lesson bad-trips-2026-12-08i: what stands between two edited paragraphs is in the box too, in its place
        after = {e['block']: e for e in s['edits']}
        for i in sorted(set(after) | gap):
            if i in after:
                parts.append(after[i]['after'] if after[i]['after'] else '(cut: %s)' % first_words(bl[i]['text'], 10))
            else:
                parts.append(block_as_typed(bl[i]))
    else:
        for e in s.get('edits', []):
            parts.append(e['after'] if e['after'] else '(cut: %s)' % first_words(bl[e['block']]['text'], 10))
    for mv in s.get('moves', []):
        parts.append('(move "%s" to just before "%s")' % (first_words(bl[mv['blocks'][0]]['text'], 8),
                                                         first_words(bl[mv['before']]['text'], 8) if mv['before'] < len(bl) else 'the end'))
    return '\n\n'.join(parts)


def before_text(s, bl):
    if s.get('reads') or s.get('advice') == 'edit' or (s.get('type') == 'teach' and s.get('spans')):
        # the whole passage as it is now: every block it marks, in the article's order (a teaching card's too, lesson
        # neuro-2026-11-27l)
        blocks = {sp['block'] for sp in s.get('spans', [])}
        if s.get('type') == 'teach':
            blocks |= {e['block'] for e in s.get('edits', [])}
        return '\n\n'.join(bl[i]['text'] for i in sorted(blocks))
    gap = between_edits(s, bl)
    if gap:
        return '\n\n'.join(block_as_typed(bl[i]) if i in gap else bl[i]['text']
                           for i in sorted({e['block'] for e in s['edits']} | gap))
    return '\n\n'.join(bl[e['block']]['text'] for e in s.get('edits', []))


def load(review_path):
    review = json.loads(pathlib.Path(review_path).read_text(encoding='utf-8'))
    if review.get('format') != FORMAT:
        raise SystemExit('not a %s file: %s' % (FORMAT, review_path))
    art = ROOT / review['article']['file']
    md = art.read_text(encoding='utf-8')
    sha = hashlib.sha256(md.encode('utf-8')).hexdigest()
    if sha != review['article']['sha256']:
        raise SystemExit('the article changed since REVIEW.json was built (%s, not %s): build it again'
                         % (sha[:12], review['article']['sha256'][:12]))
    built = review.get('built') or ''
    return review, md, blocks(md, whole=bool(re.match(r'^\d{4}-\d{2}-\d{2}', built)) and built >= WHOLE_FROM)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='cmd', required=True)
    c = sub.add_parser('check')
    c.add_argument('review')
    p = sub.add_parser('page')
    p.add_argument('review')
    p.add_argument('out')
    p.add_argument('--artifact', help='also write the page as an artifact publishes it (no doctype, head or body tags)')
    a = ap.parse_args(argv)
    review, md, bl = load(a.review)
    probs = check(review, bl)
    for x in probs:
        print('PROBLEM', x)
    # rules audit 2026-11-28, cards C02 and C12: what a given receipt shows, and kept words that are only my reading, are
    # notes, printed and never refusing
    found = notes(review, bl)
    for x in found:
        print('NOTE', x)
    rec = article_record(review)
    lines = []
    if rec:
        import approval_record
        lines = approval_record.summary(rec, {s.get('type') for s in review['suggestions']})
    if lines:
        # rules audit 2026-11-28, card C18: the record is information; no count decides what goes to him
        print('his record on this article for the types on this page, as information (approval_record.py; a card goes '
              'to him where his opinion is really needed: the meaning might change, there is a downside, the words are '
              'his own, or only he knows the fact):')
        for x in lines:
            print('  ' + x)
    if a.cmd == 'check':
        print('%d suggestions, %d problems, %d notes' % (len(review['suggestions']), len(probs), len(found)))
        return 1 if probs else 0
    if probs:
        print('not writing the page: fix the problems first')
        return 1
    out = page(review, md, bl)
    pathlib.Path(a.out).write_text(out, encoding='utf-8')
    print(a.out, len(out), 'bytes,', len(review['suggestions']), 'suggestions')
    if a.artifact:
        pathlib.Path(a.artifact).write_text(artifact_view(out), encoding='utf-8')
        print(a.artifact, 'the artifact view')
    return 0


if __name__ == '__main__':
    sys.exit(main())
