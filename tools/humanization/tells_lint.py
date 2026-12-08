#!/usr/bin/env python3
"""tells_lint.py - run the written tells audit mechanically before any Pangram check.

Usage:
  python3 tells_lint.py DRAFT [--source SOURCE] [--owner OWNER] [--installed ARTICLE] [--quiet]

DRAFT, SOURCE and OWNER are plain-text or markdown files.
  --source  the AI source section. Enables a review note (D9) when my paragraphs
            walk through the source's points in the source's order. That's not a
            failure by itself: organization is fine when the prose notices things.
  --owner   the owner's own lines, one per line (a line can be a whole paragraph). They're
            excluded from the sentence checks (they're his, not mine) but still counted in the metrics.
  --installed  the article as installed. Its sentences already passed, so they get no flags
            either (a section check holds them), and only the new text can fail.
There is deliberately no check against phrases from failed drafts (Joel, 2026-09-26):
an old phrase is judged like any other, on whether it looks AI. Swapping phrases
between rounds while the structure stays is what humanizer bots do.
Exit code: 2 = FAIL, 1 = REVIEW, 0 = CLEAR.
Rules audit 2026-11-28 (cards C11, C22, C23, C24, all approved; docs/rules-audit/2026-11-27/): a word or shape Joel called
overused, "high frequency" or "be aware of" is a REVIEW for a reader to judge, never a FAIL; no count fails a draft by itself
(two lists, two contrast frames, a run of short lines, so many coach phrases per 100 words, exclamations past the article's
range are REVIEW now; the old "HARD" lines are REVIEW flags); a string tell with no words of his and no result behind it is
a REVIEW (O53 to O60); glosses in brackets are never checked here (there is no bracket rule: E342's "never a bare (X)" and
the "one per passage" count were never enforced by this file). Still FAIL, because his own words ask for removal: "one
ordinary" (O46), "one honest action" (O44), "if it's safe" (O72), a harm with a clock on it (O86), a sentence of one to three words (O87), em dashes and curly quotes (O62, O63), and "quietly" unless
it says how something sounds (O42). New REVIEW rules: O80 "one" where a person writes "a" (C11) and O81 "for the thing" (C14); on 2026-11-28 15:23
UTC, O82 "straight into" (his message: emphasis added to sound human).
A CLEAR only means no mechanical tells were found. The judgment checks
(D2 disparity, A1 meaning and safety, referents) still have to be written by hand.
R1 only catches the "did it" kind of referent; no reviewer caught that one either (2026-09-30).
E125 (2026-10-03): a list of three or more is a REVIEW (a FAIL from 2026-10-17 to 2026-11-28; two in one paragraph
too; see the rules audit below).
E126 (2026-10-03 01:06): the fix is to drop the item that matters least, or split the list when every item is needed.
O8/O9 (2026-10-03 20:51): "smuggled into one sentence here" fails; a "not Y" tail on a finished claim is a REVIEW again since
the rules audit of 2026-11-28 (it failed from E190, 2026-10-17).
H1 and O10 (2026-10-06): headings are text. An x-not-y heading ("The Medicine Part, Without Pretending It Isn't There")
fails, and so does an opener that points at nothing ("Key here is that…"); a pointer word opening the first paragraph
under a heading ("This", "It", "The other") is a REVIEW. Markdown headings only (lines starting with #).
O1 (2026-10-07 15:44): the "doesn't get to decide" family fails only when its subject isn't a person ("the weather doesn't
get to decide"); with a person ("your dad doesn't get to decide") it isn't flagged, and an unclear subject is a REVIEW.
O14, O15 and O16 (Joel, 2026-10-07 01:43; numbered after the Inner Child lane's O11 to O13): Emulate's "and ... and ... and" list fails (two repeated "and"s or "or"s in
one stretch without punctuation are a REVIEW, three a FAIL); an unusual spelling or hyphenation is a REVIEW, his lines
included ("unusual spellings should help pass pangram, but that's also cheating"); a paragraph that closes by summing
itself up ("These are all questions that…") is a REVIEW ("it was way overcompleting itself").
O17 (Joel, 2026-10-07 15:05, and 16:46 in the Inner Child lane: "may have X and still Y"): "may be X and still Y" is a tell ("Humans don't use that as much"): a modal clause tied to
its consequence by "and still" is a REVIEW.
O12 includes "quietly" since 2026-10-10 (Joel: "using quietly all the time like that is a huge AI tell"; AGENTS.md lists boring, quietly
and ordinary together). O20 (2026-10-10): "I want / I don't want" opening a stance, a REVIEW. O21 (2026-10-10): a stock comparison
quip ("with a nicer logo", "with extra steps"), a REVIEW.
O18 (2026-10-07; O14 in the Inner Child lane until the 2026-10-09 merge, renumbered after main's O14 to O17): "not X, but still Y" in one sentence or two, a REVIEW (Joel: "there are other X Y rules, like 'Not x,
but still y.'"). O19 (2026-10-07; was the lane's O15): a bulleted or numbered list, a REVIEW (Joel: "lists in general are overused by AI").
Its word lists and patterns are for exact things (a fixed phrase Joel banned, a count, a list's length). A flag
about meaning is a candidate for a model to judge, never a verdict, and a meaning check is never fixed by adding words
to a list (AGENTS.md, "Checks that judge text"; UDA's pattern-matching fit check, Joel 2026-10-07).
O6 reads the grammar when spaCy (en_core_web_sm) and NLTK's WordNet are installed (Joel, 2026-10-07 23:22: a list of
abstract nouns "sounds brittle... abstract nouns are a real vast open-ended list"); otherwise it falls back to its word
list and says so in the report.

2026-10-11, the tells coverage audit (tools/humanization/TELLS-COVERAGE-20261011.md). Joel: "you mention that boring and
quietly were in the tells list, but never checked? why is that? can we debug that? any time something is not executing as
intended it should be debugged." The five documents (AGENTS.md, SKILL.md, docs/HUMANIZATION-GATE.md and the two lists in
tools/humanization/) name 131 tells, 82 of them mechanical; this file checked 51. Every tell now has an entry in
tells_registry.json, and tests/test_tells_registry.py runs each mechanical one's example through this file.
Matcher fixes:
- Curly quotes. The rules match a copy of each sentence with ’ ‘ made ' and “ ” made " (straight()); a flag still quotes
  the sentence as written. B2, B5, E41 and E138 had missed "That’s where…", "isn’t … it’s", "You’ll want…" and "I’d be
  tempted to…" (AGENTS.md writes "That’s where X matters to me" with the curly one first).
- B11's "That's not X. It's Y." looked inside one sentence, where the split had already cut it in two, so it never matched.
  It reads each sentence with the next one now, with the cousins "Not a hobby. It's a job." and "The point is not X. The
  point is Y." (reviewer/owner_bans.txt: "the "That's not X. It's Y." construction"; JOEL-FIXES-CATALOGUE, "What he cuts"
  2: ""Not X. It's Y." and its cousins").
- O2 fails "Fine." or "Sure." as a sentence of its own and "…, sure. But" across the split (owner_bans.txt: "as a clause or
  a sentence of their own"; the gate's 2026-10-10 prediction review: "sure. But").
- O37 is the chat-acronym flag, which had no ID: it reads any case now, and "lol" fails (gate step 9: ""lol" is wry, so
  it's out"; JOEL-FIXES-CATALOGUE: "lol is different from hehe, it's more wry.").
- E125 counts a list whose items start with "who is" (JOEL-FIXES-CATALOGUE: "The parallel "who is … who is … or who is"
  list became a looser one").
- O20's "I'd like" branch wanted a space after "I", so it never matched.
New rules (REVIEW unless the document bans the thing):
- O22 first-person staging: "I care about", "I'd want to see", "that tells me", "That's where X matters to me", "This is one
  reason I want", "The version I want is", "What matters to me is" (AGENTS.md: "Treat significance-staging constructions
  ... as AI-shaped in Joel-byline prose"; SKILL.md: "Phrases such as `I care about...`, `I want...`, `I don't want...`,
  `I'd want to see...`, `that tells me...`, and close variants are AI-shaped"). "I want" opening a sentence stays O20's.
  Words in double quotes are left out of O22, O23, O24 and O34: they're someone's speech (AGENTS.md: "Quotation or
  literal discussion of the construction is exempt").
- O23 research notes told as narration: "I had heard", "I checked", "I looked it up", "the check I did", "I wasn't sure what
  the term was", and "I thought" in a paragraph that narrates a check (AGENTS.md: "Do not automatically convert research
  notes such as `I thought X`, `I had heard Y`, `I checked it` ... into article narration"; "not as a diary of `I thought →
  I checked → I learned`").
- O24 stock lines: "I see the need to", "It's also important to", "One thing to notice about" (the gate's prediction review:
  "speech markers laid over AI shapes ... and stock lines like "I see the need to", "It's also important to", "One thing to
  notice about"").
- O25 "even" and "actually", with the count (TELLS-FROM-PANGRAM-DATA-20261007.md: "They're words I add to sound casual, and
  they don't help."). "Even if" and "even though" are B1's, and an "Even" that opens a sentence went with the passing drafts
  (same file), so they aren't counted.
- O26 emoji, all FAIL: a pointer (👇 👉 👆 👈 ☝️), 😉, or anything off the allowlist in EMOJI-LIST.md, read from that file
  (gate step 9: "everything else counts as banned until Joel says yes. Never a pointer (👇 👉 👆 👈 ☝️) or 😉: "those look
  super ai, only after seen them from ai slop, don't ever use those."").
- O27 rough edges in my text: two spaces in a row, or a paragraph that ends with no end mark (JOEL-FIXES-CATALOGUE: "Rough
  edges he leaves: typos, double spaces, missing periods. These come from typing. They aren't something for me to
  imitate."). Never on --owner or --installed lines.
- O28 "It's one thing to X. It's another to Y" (JOEL-FIXES-CATALOGUE: Emulate's "one thing ... another thing" "is not quite
  showing that the truth was Y not X"; "A contrast has to say which side is true.").
- O29 a run of three or more questions, once per run (gate step 7: "a few shared AI micro-patterns (question runs, triads,
  "isn't X, it's Y")").
- O30 a phrase said three or more times in one paragraph, his occurrences counted with mine (gate, 2026-10-07 20:21: "My "a
  commitment they make as adults", which he OK'd, gave P22 its fourth "as adults""; JOEL-FIXES-CATALOGUE: "yes fix p222
  take out second adults that's obvious"). A phrase is two to four words with a content word in it, not opening with
  "the", "a" or a possessive or always coming right after one (a thing named again, "the community" or "your little
  one", is ordinary), and not opening a sentence (a run of parallel questions is O29's).
- O31 two parallel "When…, don't…" lines in a paragraph, O32 "is a kind of X, but it's not the whole thing"
  (JOEL-FIXES-CATALOGUE, Minimal-fix lesson 1: the flagged window held "two parallel "When…, don't…" lines" and "an "is a
  kind of love, … but it's not the whole thing" line").
- O33 "Nope." and "Aww, buddy." (gate, "Repairing a failed draft": "The stock casual moves a model reaches for when told to
  sound casual ("Nope.", "Aww, buddy.", a goofy exclamation, a punchy closer) came back 100% AI, high, in eight versions").
- O34 "I wouldn't call that X" (JOEL-FIXES-CATALOGUE, his words: "Ai stuff overuses 'i wouldn't call that X'").
- O35 "with or without X" (gate step 2: Joel: "with or without X is not quite guidance". Say what X is good for).
- O36 a "but also" pair (the gate's prediction review: "P34m passed with "the boring problem", the "nicer logo" quip, a "but
  also" pair and a list; without the one word "connect," it read 100% AI").

O38 (Joel, 2026-10-11 18:35, community section 11 P15): "you can't say "required as pre-reqs" that's redundant, just say
"when things are pre-reqs"". A prerequisite is already required, so "required as pre-reqs", "pre-reqs are required" and
"a necessary prerequisite" fail in my text. It checks only this family. Whether two other words say the same thing is a
reader's call (the registry's J50), not a word list.

O39 (Joel, 2026-10-12 05:33, community section 12 P22): "you can't put p22 into parentheses... that's 2 parentheticals in a
row...". A sentence wholly in parentheses right after another one fails, whether the first ends the paragraph before or
sits just before it in the same paragraph.

O40 (Joel, 2026-10-12 17:23, community section 12 P3): "capacity is an AI tell", "standard efficient therapy-speak". His
Pangram runs: "whether the group has enough capacity to support them" read AI, and "enough free resource/capacity" read
Human ("capacity is ok when explained as free resource"). A REVIEW flag on "capacity" in my text, unless the sentence ties
it to "free resource"; his own P16 uses the word three times and read fully human, so it's not a ban.
"""
import os, re, sys, argparse, math
from statistics import mean, pstdev

def clean(t):
    # A comment between two spaces leaves one space, not two, so O27 doesn't read the gap as a double space (2026-10-11).
    t = re.sub(r'([ \t]*)<!--.*?-->([ \t]*)', lambda m: ' ' if (m.group(1) or m.group(2)) else '', t, flags=re.S)
    t = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', t)
    t = re.sub(r'^#+\s.*$', '', t, flags=re.M)          # drop headings
    t = t.replace('*', '')
    return t.strip()

def paragraphs(t):
    ps = [p.strip() for p in re.split(r'\n\s*\n', t) if p.strip()]
    # drop heading-like lines: short and without sentence punctuation at the end (a sentence in parentheses ends with
    # ".)", and is a paragraph, not a heading: O39 needs to see it, 2026-10-12)
    return [p for p in ps if not (len(p.split()) <= 12 and not p.rstrip().endswith(('.', '?', '!', '"', '”', ':', '.)', '?)', '!)', '.")', '.”)')))]

ABBREVIATIONS = ('Mr.', 'Mrs.', 'Ms.', 'Dr.', 'St.', 'vs.', 'e.g.', 'i.e.')

def sentences(p):
    p = re.sub(r'\s+', ' ', p)
    parts = re.split(r'(?<=[.!?])["”]?\s+(?=["“]?[A-Z0-9])', p)
    # Rejoin splits after an abbreviation: "Mr. Rogers" was read as two sentences,
    # which produced false short-landing and announcing flags (2026-09-26).
    out = []
    for s in (x.strip() for x in parts if x.strip()):
        if out and out[-1].endswith(ABBREVIATIONS):
            out[-1] = out[-1] + ' ' + s
        else:
            out.append(s)
    return out

def words(s): return re.findall(r"[A-Za-z']+", s)

# Curly quotes (2026-10-11 audit): the rules below spell apostrophes and quotes straight, and B2, B5, E41 and E138 missed
# every curly one ("That’s where…" came back CLEAR where "That's where…" got B5). So the rules match against straight(s),
# a copy of the sentence with ’ ‘ made ' and “ ” made ". It's one character for one, so positions in the copy are positions
# in the original, and a flag still quotes the sentence as written: Joel's characters stay his (gate, 2026-10-02).
STRAIGHT = str.maketrans({chr(0x2019): "'", chr(0x2018): "'", chr(0x201C): '"', chr(0x201D): '"'})   # ’ ‘ “ ”

def straight(t): return t.translate(STRAIGHT)

TICS = [r"doing some work", r"load-bearing", r"tells on itself", r"metaboli[sz]", r"\bdigest", r"\bclean\b",
        r"does its work"]
# B11 across two sentences (2026-10-11): "That's not X. It's Y." was the last TICS pattern, tested one sentence at a time.
# The sentence split cuts it in two first, so it could never match. Now each sentence is read with the next one. The
# negated frame opens its clause ("It's not a hobby.", "…, that is not just bad sleep hygiene."), or the sentence is a
# "Not a…" fragment of a few words ("Not a hobby."; "Not a single member came to the meeting that night." is a sentence,
# not a fragment); the next sentence opens with the same kind of frame, not negated. "It was not until…" is a cleft, not
# a contrast. The cousin "The point is not X. The point is Y." repeats its own noun (JOEL-FIXES-CATALOGUE, "What he cuts" 2).
_B11_FRAME = r"(?:it|that|this)(?:'s|\s+is|\s+was)"
# The negated clause runs to its sentence's end with no comma: "that isn't a failure, though checking it off doesn't prove
# it helped either. That's the … question again." goes on past its "not" and isn't the swap (calibration, 2026-10-11).
B11_NOT_ITS = re.compile(r"(?:(?:^|[,;:]\s*|\b(?:and|but|so|because)\s+)(?:" + _B11_FRAME + r"\s+not|(?:it|that|this)\s+(?:isn't|wasn't))\b"
                         r"(?!\s+until\b)[^.?!,;:]{1,80}"
                         r"|^not\s+(?:a|an|the|just|only|really|about|because|for|some|my|your|our|their)\b(?:\s+[\w'-]+){1,5})"
                         r"[.?!]['\"]?\s+" + _B11_FRAME + r"\b(?!\s+not\b)", re.I)
# O64 (Joel, 2026-11-04 13:53 UTC, on Scott's paragraph in the neuro de-armoring protocol, whose "You can't tell from this
# whether UMP rebuilt his D3 receptors overnight. It does suggest that ..." read Human only at Low confidence: "the only
# change i needed to flip the low conf human all to high conf was to merge the sentences with a ", but" ... again it's the
# way it flows. Ai says stuff like "It doesn't X. [But is implied] Blah blah blah"; gate E352). A statement with a negated
# verb ends, and the next sentence opens on the same subject with the contrast's verb, unnegated ("It does", "That can").
# His fix joins them with ", but". The joined "Not X, but Y" is no fix to reach for every time either ("we shouldn't
# overuse that either, but sometimes it is the most clear and natural way to phrase it").
O64_SPLIT_BUT = re.compile(r"\b(?:can't|cannot|can not|couldn't|could not|doesn't|does not|don't|do not|didn't|did not|isn't|is not|"
                           r"aren't|are not|wasn't|was not|won't|will not)\b[^.?!]{0,160}[.?!]['\"]?\s+"
                           r"(?:it|that|this|they|what it)\s+(?:does|do|did|can|could|just|still)\b(?!\s+not\b|n't)",
                           re.I)
B11_POINT_IS = re.compile(r"^the\s+(\w+)\s+(?:is|was)(?:\s+not|n't)\b[^.?!,;:]{1,80}[.?!]['\"]?\s+the\s+\1\s+(?:is|was)\b(?!\s+not\b)", re.I)
CONTRAST = [r"\b(isn't|is not|wasn't|aren't|not)\b[^.?!]{0,50}\b(it's|it is|they're|but)\b",
            r"\brather than\b", r"\binstead of\b", r"doesn't mean[^.?!]*\bmeans?\b", r"\bIt's tempting\b",
            r"\bnot the same as\b", r"\bis still a long way from\b", r"\bthe difference between\b"]
THESIS = [r"\band (still|yet)\b", r"\beven if\b", r"\beven though\b", r"\benough to\b[^.?!]*\b(but|not)\b",
          r"\bnot necessarily\b", r"\bstill counts\b", r"\banyway[.!]", r"\bonly gets you\b",
          r"^(Most|Nobody|Everyone|Everybody|People|Kids|Children|No one|Plenty of|Anybody who)\b"]
# "you can" after "in" is "the adult in you can answer", a part of the reader doing something, not coaching him (2026-10-20:
# the hypnosis guide's "The adult in you can answer, ..." FAILed E41 on one word changed in its quotation).
COACH = [r"(?<!\bin )\byou can\b(?!['’]t)", r"\byou might\b", r"\byou'll (want|need|probably)\b", r"\bat some point\b",
         r"\bthat's (fine|okay|ok|normal|all right)\b", r"\bit helps( to)?\b", r"\bstart (by|with)\b",
         r"\bthe next step\b", r"\bdon't be surprised\b", r"\bit's tempting\b", r"\byou don't (have|need) to\b",
         r"\bkeep in mind\b", r"\bremember (that|to)\b", r"\bgive yourself\b", r"\bit's okay to\b",
         r"\bthe goal is\b", r"\bthe point is\b", r"\bin other words\b", r"\bgo easy\b"]
ANNOUNCE = [r"^(Or maybe|For [a-z]+,|Here's|That's where|The next step|Now,|First,|Second,|Finally,|So the next)",
            r"^[A-Z][a-z]+ (is|are|can be|works like) [^.]{0,30}\.$",
            # Joel, 2026-10-13 (community sections 4 and 12): "Also, a note on agreements:" and "There is a difficult paradox to
            # consider." announce the paragraph; his versions start in the thought ("Speaking of dynamically weaving ourselves
            # together, though, …", "And that also brings us to a difficult catch-22 for fledgling groups.").
            r"^(Also, )?[Aa] (quick |short |brief )?note on\b",
            r"^There (is|are) (a|an|one|another|some) [^.!?]{0,40}\bto consider\s*[.:]?$"]
IMPER = set("""think picture imagine ask try put start leave borrow skip write take let keep stop find notice make give go
use pick tell say be do don't dont notice consider remember breathe turn stay come look call eat sleep sit""".split())
STOP = set("""a an the and or but if so to of in on at for with by from as is are was were be been being it its it's this that
these those you your yours i me my we our they them their he she his her not no do does did done have has had can could
would should will just about into than then there here what which who whom when where why how all any some more most very
up out over under again also too even still yet only own same such own each few other get got""".split())

def content(s): return [w.lower() for w in words(s) if w.lower() not in STOP and len(w) > 2]

def cos(a, b):
    from collections import Counter
    A, B = Counter(a), Counter(b)
    num = sum(A[k]*B[k] for k in A)
    den = math.sqrt(sum(v*v for v in A.values()))*math.sqrt(sum(v*v for v in B.values()))
    return num/den if den else 0.0

ACRONYMS = r"\b(IMO|IMHO|TBH|FWIW|IIRC|AFAIK|NGL|IRL|ICYMI|TL;?DR|BTW|OMG|LOL|SMH|YMMV)\b"

# O7: the balanced "X enough to A and Y enough to B" pair (Joel, 2026-10-02 21:16, on "devoted enough to practice them
# and secure enough to disagree": "looks super highly polished. surprised emulate let that in. and surprised pangram passed it").
ENOUGH_PAIR = r"\b\w+ enough to \w+[^.?!;]{0,60}?\b(?:and|but|yet|while)\b[^.?!;]{0,30}?\b\w+ enough to\b"

# O8: smuggling talk (Joel, 2026-10-03 20:51, on community section 5 P23's "My reasons are in those articles, not smuggled
# into one sentence here": "ai is always saying something like 'not smuggle in' or something about smuggling in"). The
# figurative kind fails (smuggled in or into something, or not/rather than/without smuggling); goods smuggled across a
# border are a REVIEW, for the ledger to clear.
SMUGGLE_FIG = (r"\b(?:not|never|rather than|instead of|without|no)\s+(?:\w+\s+){0,2}?smuggl\w*"
               r"|\bsmuggl\w*\s+(?:\w+\s+){0,4}?(?:in|into)\b(?!\s+(?:the\s+)?(?:country|border|port|prison|jail))")
SMUGGLE = r"\bsmuggl\w*"
# O9: a "not Y" tail on a finished claim (Joel, same message: "And it always wants to add a 'not Y' part"). A FAIL since
# E190 (Joel, 2026-10-17 22:59: "that pollished ai quip pattern where it's like "that's X, not Y""; his fix said both:
# "even if it was also a learning experience"): in the single-paragraph screens of 2026-10-14 to 10-17, 1 of the 19 with
# one read Human (5%), against 171 of the 692 without (25%). Say the claim plainly, or say both sides as his fix does.
# Four words or more must come before the comma or dash, so "No, not today." stays out.
NOT_TAIL = re.compile(r"^(?P<head>.*\w.*?)(?:,|\s[—–]|\s--)\s+(?:and\s+)?(?:not|rather than|instead of)\s+(?:just\s+|only\s+|merely\s+|simply\s+)?[^,;:.!?]{2,90}[.!?\"”’)]*\s*$", re.I)

# O1 (Joel, 2026-09-28; scoped 2026-10-07 15:44): "that was regarding abstract subjects. "the weather doesn't get to
# decide" for example, not "your dad doesn't get to decide"". So the subject decides: a feeling, urge, part, thought or
# thing fails; a person isn't flagged; an unclear one ("your little one", "they") is a REVIEW.
GETS_TO = re.compile(r"\b(?:doesn['’]t|does not|don['’]t|do not|never|won['’]t|shouldn['’]t|can['’]t|cannot)\s+gets?\s+to\b"
                     r"|\bgets?\s+to\s+(?:decide|choose|pick|vote|call|run|set|have the (?:last|final) (?:word|say))\b"
                     r"|\bgets?\s+(?:a|the|any|no)\s+(?:vote|say|veto)\b", re.I)
GT_PERSON = re.compile(r"\b(?:you|i|we|he|she|nobody|no one|somebody|someone|everybody|everyone|anybody|anyone|people|person|"
                       r"parents?|dad|mom|mum|mother|father|partner|friends?|kids?|child|children|therapist|doctor|boss|family|"
                       r"brother|sister|wife|husband|neighbou?r|teacher|guru|leader|members?|man|woman|guy|girl|boy|adults?)\b", re.I)
GT_THING = re.compile(r"\b(?:it|this|that|feelings?|urges?|thoughts?|parts?|fears?|anxiety|anger|shame|grief|critic|voice|"
                      r"weather|rules?|ideas?|mind|brain|body|story|mood|panic|worry|doubts?|pain|hurt|past|wound|habit|"
                      r"impulse|emotions?|craving|instinct|alarm|nervous system)\b", re.I)
GT_CLAUSE = re.compile(r"[,;:—–(]|\b(?:and|but|so|because|since|if|when|while|though|although|unless|until|which|who)\b", re.I)

def gets_to_subject(s, m):
    """'person', 'thing' or 'unclear' for the subject right before a "gets to" match."""
    head = s[:m.start()]
    cuts = [x.end() for x in GT_CLAUSE.finditer(head)]
    seg = head[cuts[-1]:] if cuts else head
    seg = re.sub(r"\b(?:part|parts|side|bit|piece) of (?:you|your|yourself|me|us|them|him|her)\b", 'part', seg, flags=re.I)
    seg = re.sub(r"\b(?:your|my|his|her|their|our|its)\b", '', seg, flags=re.I)
    person, thing = bool(GT_PERSON.search(seg)), bool(GT_THING.search(seg))
    return 'person' if person and not thing else 'thing' if thing and not person else 'unclear'

# O18 (Joel, 2026-10-07 15:44; the lane's O14 until 2026-10-09): "there are other X Y rules, like "Not x, but still y."" The x-not-y family is wider than the
# "not Y" tail (O9) and the heading (H1). REVIEW: say the claim plainly; keep the contrast only when the reader needs it.
NOT_BUT_STILL = re.compile(r"\b(?:isn['’]t|is not|aren['’]t|wasn['’]t|weren['’]t|not|doesn['’]t|don['’]t|didn['’]t|never|no)\b"
                           r"[^.?!;]{0,70}?\b(?:but|though|yet)\b[^.?!;]{0,40}?\bstill\b", re.I)
# "may X and still Y" (Joel, 2026-10-07 16:46) is O17 (main's STILL_TAIL, from his 15:05 note in the community lane).
NOT_SENT = re.compile(r"\b(?:isn['’]t|aren['’]t|wasn['’]t|is not|are not|(?:doesn['’]t|don['’]t|didn['’]t) (?:mean|make|prove|change|count|matter|fix)|not (?:proof|enough|the same|a sign|evidence))\b", re.I)
STILL_NEXT = re.compile(r"(?:But |And )?(?:it|that|this|they|you)(?:['’]s)? (?:still|can still)\b", re.I)
# O19 (Joel, 2026-10-07 15:44; the lane's O15 until 2026-10-09): "lists of 3 especially, and lists in general are overused by AI. try to avoid that unless
# it's really needed." A bulleted or numbered list in the draft is a REVIEW (lists in a sentence are E125).
LIST_LINE = re.compile(r"^\s*(?:[-*+•]|\d+[.)])\s+\S", re.M)
# O71: the reader's action or the verdict, said after the list or questions it serves (see the check below)
ACT71 = re.compile(r"\b(?:call|calls|calling) (?:medics|an ambulance|emergency|911|for help)\b|\bcall to (?:medics|911)\b|\b(?:get|seek) (?:urgent |medical )?help\b"
                   r"|\bI'?d (?:just |also |still )?(?:use|give|call|try|get|keep|start|skip|reach|calm)\b"
                   r"|\bI would (?:use|give|call|try|start|calm)\b|\bkeep (?:the )?\w+ going\b|\b(?:may|might|can) be enough\b"
                   r"|^(?:So |Then )?(?:Call|Use|Give|Get|Take|Keep|Move|Dim|Offer|Stop|Put|Turn|Start|Continue|Go|Let|Have|"
                   r"Don't|Do not|Try|Bring|Hold|Leave|Lower|Clear|Cool|Remove|Apply|Treat)\b", re.I)
VERDICT71 = re.compile(r"^(?:So |Then |And )?(?:if|when) (?:all|any|none|everything|each|both)\b", re.I)
O71 = ('O71 the action comes after the list or questions it serves (Joel 2026-11-12: "most of all, when the payoff comes too '
       'late"; his try 7 on my chest-c3 said "I\'d also call medics" before the list and changed nothing else, AI Generated, '
       '100% to Human Written): say what to do in the lead-in, the way he did ("For the following more serious signs (or if '
       'unsure), I\'d also call medics:"), and rebuild the paragraph around it (moving only the action left brain-p1 AI; '
       'acute-c1, rebuilt, read Human, High)')
# O72 (Joel, 2026-11-12 18:19 UTC, round 38: "that ai tell "if it's safe" which ai says ALLL THE TIME ... pretty much any
# time you see the word "safe" make sure it needs to be there and there's no ambiguitiy about what it's referring to or how
# one would ensure that"; his "If you can safely hold them as they try" for my "If it's safe" took the window 15% toward
# Human). The bare condition fails; any other "safe" of mine is a flag to look at.
SAFE_BARE = re.compile(r"\b(?:if|when|once|where|as long as) (?:it's|it is|it’s|that's|that is|that’s|it seems) safe\b|\b(?:if|when) safe\b", re.I)
SAFE_ANY = re.compile(r"\bsafe(?:ly|ty|r|st)?\b", re.I)
# O79: a count spelled out before what it counts (lesson neuro-2026-11-06f; lesson neuro-2026-11-27v). Lower case only, so
# a number word opening a sentence is left alone; "one" is never a count here; what follows has to be a plural or a noun
# people count ("times", "adults", "days", "people"), not "of", "or", "and" or "to" ("the two of them", "one or
# two"), and a fraction ("two-thirds", "one-sixteenth") or a compound ("four-year-old") has a hyphen after the word.
_O79_NOT_PLURAL = r"(?!(?:is|was|has|does|goes|this|thus|us|his|its|as|yes|less|unless|plus|always|perhaps|across|whereas)\b)"
COUNT_WORD = re.compile(
    r"(?<![\w-])(?<!one or )((?:twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety)"
    r"(?:-(?:one|two|three|four|five|six|seven|eight|nine))?"
    r"|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|"
    r"nineteen)\s+(?!(?:of|or|and|to|more|less|times? (?:as|more|less))\b)"
    r"((?:" + _O79_NOT_PLURAL + r"[a-z]+ ){0,2}" + _O79_NOT_PLURAL +
    r"(?:[a-z]{2,}s|people|children|men|women|feet|teeth|minute|hour|day|week|month|year)\b)")
# O80 (rules audit 2026-11-28, card C11): where "one" is not the count a person means. Before it: "the", "this", "that", "no",
# "any", "every", "each", "which", "only", "just", "at least", "more than". After it: "of", "or", "another", "more", "by", "at a
# time", "thing at a time", "time", "times", and the function words and verbs a pronoun "one" or a pair ("one by one",
# "one on one") puts there.
O80_BEFORE = re.compile(r"\b(?:the|this|that|no|any|every|each|which|only|just|at least|more than)\s+$", re.I)
O80_NEXT_SKIP = {'of', 'or', 'and', 'but', 'another', 'more', 'less', 'by', 'at', 'on', 'in', 'to', 'for', 'with', 'from', 'as',
                 'than', 'then', 'so', 'if', 'the', 'an', 'it', 'he', 'she', 'they', 'we', 'you', 'there', 'not', 'also', 'too',
                 'still', 'who', 'whom', 'whose', 'which', 'that', 'where', 'when', 'what', 'can', 'could', 'will', 'would',
                 'should', 'may', 'might', 'must', 'shall', 'is', 'was', 'are', 'were', 'has', 'have', 'had', 'does', 'did', 'doesn',
                 'didn', 'don', 'isn', 'wasn', 'won', 'can', 'cannot', 'time', 'times', 'hundred', 'thousand', 'two', 'three',
                 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'half', 'third', 'quarter'}
# O87 (Joel, 2026-12-08 13:54 UTC, on round 72's card for Dealing With Sorrow, whose quote "Missing hurts. Sending love feels
# good." had read Human Medium on its first two words: "pangram doesn't like super short sentences like 2-3 words or so.
# fixed:" with the quote as one sentence, "Missing hurts, but sending love feels good.", the section Human High 168 in one
# window where it had been High 37, Medium 2, High 123). A sentence of one to three words in a paragraph that has other
# sentences: a flag to look at, since his own text has a few he wrote ("Hello, Lovey Bunny!").
O87 = ('O87 a sentence of one to three words (Joel 2026-12-08: "pangram doesn\'t like super short sentences like 2-3 words '
       'or so"): join it to the sentence before or after it, the way he made "Missing hurts. Sending love feels good." into '
       '"Missing hurts, but sending love feels good."')
SHORT_SENT_SPLIT = re.compile(r'(?<=[.!?])["\u201d\')]*\s+(?=["\u201c(]?[A-Z0-9])')
# O86 (Joel, 2026-12-08 12:57 UTC, round 71, on my "it's still not OK tonight to murder or assault someone" and the guide's
# "it doesn't make it safe tonight for you to murder or assault someone": "it sounds like you're saying it might be ok
# tomorrow to murder someone ... like maybe tomorrow it could be "safe" to murder them? how does ai come up with this crap").
# A harm that is never OK, said with a word that limits when: the limit says it may be OK outside it. It fails when the
# sentence also says OK, safe or the like; any other harm with a clock on it in a negative sentence is a flag to look at.
NEVER_HARM = re.compile(r"\b(?:murder|kill|assault|rape|molest|coerce|stab|shoot|strangle|"
                        r"(?:harm|hurt|attack) (?:yourself|themselves|someone|anyone|somebody|anybody|others|another|them|him|her)|"
                        r"cross (?:their|his|her|someone's|anyone's) (?:sexual )?boundaries)\b", re.I)
WHEN_LIMIT = re.compile(r"\b(?:tonight|today|right now|for now|just yet|not yet|at the moment|this evening|for the next|"
                        r"until|till|while you(?:'re| are)|for \d)", re.I)
NEG_WORD = re.compile(r"n't\b|\bnot\b|\bnever\b|\bno\b|\bunsafe\b|\bavoid\b", re.I)
OK_WORD = re.compile(r"\b(?:OK|okay|safe|fine|wise|allowed|acceptable|all right|alright)\b", re.I)
O86 = ('O86 a harm that is never OK, said with a word that limits when ("tonight", "for now", "until ..."): the limit says it '
       'may be OK outside it (Joel 2026-12-08, on "it\'s still not OK tonight to murder or assault someone": "it sounds like '
       'you\'re saying it might be ok tomorrow to murder someone"). Say it with no clock on it, or cut the sentence if the '
       'one before it already covers it, as he did')
O72 = ('O72 "safe" with nothing saying what it refers to or how to make sure (Joel 2026-11-12: "that ai tell \"if it\'s '
       'safe\" which ai says ALLL THE TIME ... make sure it needs to be there and there\'s no ambiguitiy about what it\'s '
       'referring to or how one would ensure that"): say how, the way he did ("If you can safely hold them as they try"), or '
       'cut it')
# O73 (the same answer: "you didn't notice that your first symptom was not a symptom? it was the opposite, a sign of
# health. fixed that and now it's 80% human"; his one-line change "First, are they awake and breathing normally?" to
# "First, are unconscious or breathing abnormally?" took eleven AI windows to seven Human and one AI Low). A list whose
# lead-in names warning signs, with a line that says the healthy state.
WARN_LEAD = re.compile(r"\b(?:warning|signs?|symptoms?|serious|danger(?:ous)?|red flags?|call (?:medics|for help|an ambulance|911)|get (?:urgent )?help)\b", re.I)
HEALTHY = re.compile(r"\b(?:normally|normal|awake|alert|fine|okay|steady|stable|calm|healthy|safe)\b", re.I)
# the healthy word said as what is missing ("inability to wake normally", "without normal recovery", "before they're back to normal") is the sign
NOT_HEALTHY = re.compile(r"\b(?:inability|unable|not|no longer|without|can't|cannot|loss of|lose|losing|fails?|before (?:they're|they are|it's)(?: back)?|isn't|aren't|never)\b[^.?!]*$", re.I)
O73 = ('O73 a sign of health in a list of warning signs (Joel 2026-11-12: "you didn\'t notice that your first symptom was not a '
       'symptom? it was the opposite, a sign of health"): each line says the sign the list is for ("are they unconscious or '
       'breathing abnormally?"), not the healthy state')

# O74 (Joel, 2026-11-13 14:15 UTC, lesson bad-trips-2026-11-12m: "i fixed the call list, you had to remove the periods at the
# end of each list item (i wouldn't put them in anyway, since they aren't full sentences)"; his check read Human, 0% AI,
# where my two tries with the periods read Human with a Medium window and two others AI). A list item that finishes its
# lead-in's sentence ("Call medics if any of these happen:", "Call medics for:", "Bring in mental-health support when:")
# is not a sentence of its own, so it ends with no period. An item of two sentences or more is left alone.
COMPLETES_LEAD = re.compile(r"\b(?:if|when|whenever|for|like|such as|include|includes|including|these|this|the following|"
                            r"any of|one of|either|happen|happens|is|are|means?|signs?)\s*:\s*$", re.I)
O74 = ('O74 a list item that finishes its lead-in ends with a period (Joel 2026-11-13: "you had to remove the periods at the end '
       'of each list item (i wouldn\'t put them in anyway, since they aren\'t full sentences)"): end it with no period')

# O6: a feeling or an abstract idea doing what a person does (Joel, 2026-10-02 00:52: "the usage of abstract concepts
# or feelings as agents is one AI tell because it permits high efficiency of words"; he changed "so the anger goes
# there, trying to get some justice" to "so the angry communard goes there"). REVIEW only: an idiom can stay, and so
# can his own words. It catches the noun right before the verb, so a subject with a long clause after it slips by.
# 2026-10-07 20:21, on community section 8 P28's "goodwill doesn't answer those questions": "that AI tell again, in the
# linter. abstracts doing things." The check had missed it: "goodwill" wasn't in the list, a negation ("doesn't",
# "won't", "can't") stood between the noun and the verb, and "answer" wasn't a verb it knew. The sentence read AI in
# about 25 wordings, and almost every first sentence drafted for it kept goodwill as the one answering; the cut passed.
ABSTRACT_AGENT = (r"\b(anger|fear|grief|shame|hurt|pain|longing|loneliness|resentment|jealousy|envy|desire|rage|guilt|"
                  r"sadness|anxiety|panic|feelings?|emotions?|objection|vision|insight|truth|idea|wish|need|hope|love|trust|"
                  r"goodwill|good will|good intentions?|kindness|ideology)"
                  r"\s+(?:(?:\w+ly|alone|still|also|just|doesn['’]t|does not|didn['’]t|did not|won['’]t|will not|can['’]t|"
                  r"cannot|can not|never)\s+){0,2}"
                  r"(goes|went|comes|came|arrives|arrived|tries|tried|wants|wanted|seeks|sought|demands|"
                  r"demanded|decides|decided|chooses|chose|refuses|refused|pushes|pushed|waits|waited|hides|hid|insists|"
                  r"insisted|asks|asked|teaches|taught|shows up|showed up|returns|returned|travels|traveled|files|filed|"
                  r"knocks|knocked|creeps|crept|sneaks|snuck|wanders|wandered|votes|voted|speaks|spoke|whispers|whispered|"
                  r"looks for|looked for|leaks|leaked|settles in|settled in|takes over|took over|wins|won|"
                  r"answers?|answered|settles?|settled|solves?|solved|fix|fixes|fixed|protects?|protected|saves?|saved|"
                  r"heals?|healed|handles?|handled|knows?|knew|decide|choose|refuse|want|try|ask|go|come)\b")

# O6, parsed (Joel, 2026-10-07 23:22, on the list above: "that sounds brittle... is that the best way to handle the
# abstracts doing things check? abstract nouns are a real vast open-ended list in my mind"). He's right: no list covers
# an open class. When spaCy (en_core_web_sm) and NLTK's WordNet are installed, the check reads each sentence's grammar
# instead. It finds each clause's subject, and asks WordNet what kind of thing that noun mostly names: a feeling, an
# idea, a quality, a state or a motive (abstract), or a person, an animal or a group (who may do anything). For the
# verb it asks whether WordNet's sentence frames give it only "Somebody" as a subject (answer, decide, refuse, vote)
# or also "Something" (destroy, prevent, need). A few verbs that also take things but read as a person's act after
# an idea are added by hand (SEED_PERSON_VERBS). It follows the verb into an infinitive or a participle with no subject
# of its own ("doesn't get to decide", "goes there, trying to"). It skips everyday phrasal verbs ("wears off", "comes
# up"), light verbs (do, give, take, make, have, get) and "is going to". On the community article as installed (15,460
# words, 926 sentences) it flags 13 sentences, most of them real cases ("Modern life trains us", "Nobody's status buys
# silence", "The vaccination policy arrives two years later carrying documents"), with four misparses; on the Inner
# Child article, 6, among them "Guilt may keep shouting at you". The word list found one sentence in both articles.
# Without those libraries the word list above is the fallback, and the report says so.
# Joel, 23:50, on "Modern life trains us": "actually very human to say ... so common it's almost cliche, it's not a witty
# AI quip ... isn't that what LLMs are great at?" The grammar finds candidates; only a reader can judge them. So an O6 flag
# is a candidate, and abstract_agents_prompt.py has a fresh agent sort them (everyday, in between, quip) against his ratings.
SEED_PERSON_VERBS = set("""arrive try want seek demand decide choose refuse push wait hide insist ask teach return travel
file knock creep sneak wander vote speak whisper settle win answer solve fix protect save heal handle know buy
train""".split())
LIGHT_VERBS = set('be do give take make have get keep put let become seem remain stay mean'.split())
_ABSTRACT_LEX = {'noun.feeling', 'noun.cognition', 'noun.attribute', 'noun.state', 'noun.motive'}
_ANIMATE_LEX = {'noun.person', 'noun.animal', 'noun.group'}
_PARSER = None

def parser():
    """(spaCy pipeline, WordNet) when both are installed, else False."""
    global _PARSER
    if _PARSER is None and os.environ.get('TELLS_LINT_PARSE', '1') == '0':
        _PARSER = False  # turned off: the tests do this, since loading spaCy costs a second or two per run
    if _PARSER is None:
        try:
            import spacy
            from nltk.corpus import wordnet as wn
            wn.synsets('fear')  # LookupError when the corpus isn't downloaded
            _PARSER = (spacy.load('en_core_web_sm'), wn)
        except Exception:
            _PARSER = False
    return _PARSER

def _noun_mostly_abstract(wn, name):
    ss = wn.synsets(name, 'n')
    if not ss:
        return None
    w = {'animate': 0.0, 'abstract': 0.0, 'other': 0.0}
    for s in ss:  # each sense weighted by how often it's used (SemCor counts), plus one
        c = sum(l.count() for l in s.lemmas() if l.name().lower() == name.lower()) + 1
        w['animate' if s.lexname() in _ANIMATE_LEX else 'abstract' if s.lexname() in _ABSTRACT_LEX else 'other'] += c
    return w['abstract'] >= 0.5 * sum(w.values())

def _person_verb(wn, lemma):
    if lemma in LIGHT_VERBS:
        return False
    if lemma in SEED_PERSON_VERBS:
        return True
    p = t = 0.0
    for s in wn.synsets(lemma, 'v'):
        c = sum(l.count() for l in s.lemmas() if l.name().lower() == lemma.lower()) + 1
        frames = [f for l in s.lemmas() if l.name().lower() == lemma.lower() for f in l.frame_strings()]
        if frames and not any(f.startswith(('Something', 'It ')) for f in frames):
            p += c
        t += c
    return t > 0 and p / t >= 0.6

def _light_verb_act(wn, verb_tok):
    """For a light verb, the person's act its object names: "makes the decision" (decide), "gives an answer"."""
    for o in (c for c in verb_tok.children if c.dep_ == 'dobj'):
        for s in wn.synsets(o.lemma_, 'n')[:2]:
            for l in s.lemmas():
                for d in l.derivationally_related_forms():
                    n = d.name()
                    if d.synset().pos() == 'v' and n not in LIGHT_VERBS and _person_verb(wn, n):
                        return n
    return None

def abstract_agents(sentence):
    """[(noun, verb)] for each clause whose subject is mostly an abstraction doing what a person does; None without
    the parser."""
    pw = parser()
    if not pw:
        return None
    nlp, wn = pw
    out = []
    for tok in nlp(sentence):
        if tok.dep_ != 'nsubj' or tok.pos_ != 'NOUN':
            continue
        mods = [c for c in tok.children if c.dep_ in ('compound', 'amod')]
        kinds = [_noun_mostly_abstract(wn, m.lemma_ + '_' + tok.lemma_) for m in mods]
        kind = next((k for k in kinds if k is not None), None)
        if kind is None:
            kind = _noun_mostly_abstract(wn, tok.lemma_)
        v = tok.head
        if not kind or v.pos_ not in ('VERB', 'AUX'):
            continue
        if any(c.dep_ == 'prt' for c in v.children):
            continue  # "the euphoria wears off", "anger comes up": everyday phrasal verbs
        if v.lemma_ == 'go' and any(c.dep_ == 'xcomp' for c in v.children):
            continue  # "is going to": the future
        chain = [v] + [c for c in v.children if c.dep_ in ('xcomp', 'advcl') and c.pos_ == 'VERB'
                       and not any(g.dep_ in ('nsubj', 'nsubjpass', 'expl') for g in c.children)]
        for x in chain:
            if x.pos_ != 'VERB':
                continue
            act = x.lemma_ if _person_verb(wn, x.lemma_) else _light_verb_act(wn, x) if x.lemma_ in LIGHT_VERBS else None
            if act:  # "Fear makes the decision before you've even noticed it" (Joel's ratings, 2026-10-02: 4 of 5)
                out.append((tok.text, act))
                break
    return out

# E125: lists of three. Joel, 2026-10-03 00:00 UTC, on Start With Whatever Showed Up P1 (66% AI): "P! failed b ecause
# it has 2 lists of 3. I did a minimal fix and now it's human med conf"; 00:01: "lists of 3 in general are an ai pattern".
# His fix kept two items in each and gave the rest its own sentence ("Maybe it just has something to say.").
# On the calibration corpus (2026-10-03), single paragraphs: one list or more in 45% of the 77 that failed and 28% of the
# 96 that passed; two or more in one paragraph, 16% (12) against 5% (5). Back to back or not made no difference.
# So one list is a REVIEW, and two in one paragraph are a FAIL. The detector is regex, not grammar: coordinate
# adjectives ("non-forced, slower exhales and a little self-massage") can still read as a list, and a list inside an
# opening if-clause with long items is skipped on purpose.
LEAD = set("""but so because since though although if when whenever while as once until unless which that who whom whose
where why how then than like even just before after""".split())
PRON = set("i you he she it we they there this that these those".split())
# E186 (2026-10-17): with a list of three now a FAIL, an opening phrase and a speaker aside stopped counting as items
PREP = set("in on at for from by with within without during over under about after before across among around between "
           "beyond inside outside through throughout toward towards upon".split())
ASIDE = re.compile(r"(?:it|he|she|they|you|i|we)\s+(?:say|says|said|think|thinks|thought|know|knows|mean|guess|suppose|hope)\b", re.I)
NOT_OR = re.compile(r"\bor\s+(not|so|less|more|else|other|two|three|whatever)\b", re.I)
QUOTED = re.compile(r'"[^"]*"|“[^”]*”')
WHO_ITEM = re.compile(r"who(?:'s|\s+(?:is|are|was|were))\b", re.I)

# fixed pairs that are one item: a doubled word ("over and over", "again and again") or a set phrase
PAIR_IDIOM = re.compile(r"(?:(\w+) (?:and|or) \1|back and forth|up and down|here and there|now and then|on and off|more or less|"
                        r"sooner or later|give or take|black and white|safe and sound|rise and shine|over and done)\b[.!?\"”)]*$", re.I)

def _segments(s):
    out, pos = [], 0
    for part in s.split(','):
        out.append((pos, part)); pos += len(part) + 1
    return out

def _w0(seg):
    """The segment's first word, past a leading And/But/So/Or, without a contraction ending."""
    ws = seg.split()
    while ws and ws[0].lower() in ('and', 'but', 'so', 'or'):
        ws = ws[1:]
    return re.sub(r"['’](s|ll|re|d|ve|m)$", '', ws[0].lower()) if ws else ''

def _find(s):
    hits = []
    # 1. the same conjunction twice after commas: "A, or B, or C" / "A, and B, and C"
    for m in re.finditer(r",\s+(or|and)\s+[^,.;:!?]+?,\s+\1\b", s, re.I):
        hits.append(('repeated ' + m.group(1).lower(), m.start(), m.end()))
    # 2. "A or B or C" with no commas, items of up to five words
    for m in re.finditer(r"\bor\s+(?:[^\s,.;:!?]+\s+){1,5}?or\b", s, re.I):
        if NOT_OR.match(s, m.end() - 2): continue
        hits.append(('repeated or', m.start(), m.end()))
    seg = _segments(s)
    # 3. the serial list "A, B, and C" / "A, B, or C": an and/or segment after two comma segments
    for k in range(2, len(seg)):
        last = seg[k][1].strip(); mid = seg[k-1][1].strip(); first = seg[k-2][1].strip()
        if not re.match(r"(and|or)\s+\S", last, re.I): continue
        if re.match(r"(and|or)\b", mid, re.I): continue          # rule 1 has it
        if re.search(r"\b(and|or)\b", mid, re.I): continue       # "Nurturer, Protector and Guide are all you, and": rule 4
        mw = mid.split()
        # Items that each start with "who is" are a list, long items too (2026-10-11 audit, W63; JOEL-FIXES-CATALOGUE:
        # "The parallel "who is … who is … or who is" list became a looser one"). "who" is in LEAD, which had skipped them.
        who_list = WHO_ITEM.match(mid) and re.match(r"(?:and|or)\s+" + WHO_ITEM.pattern, last, re.I)
        if who_list:
            if len(mw) > 14: continue
        elif not (1 <= len(mw) <= 6) or mw[0].lower() in LEAD | {'not'}: continue
        # E186 (2026-10-17): "the mind, it says, and that keeps going" is an aside, not an item
        if ASIDE.match(mid): continue
        if k - 2 == 0:
            fw = first.split()
            if len(fw) <= 1: continue                             # "Honestly, I think so, and he agreed"
            # an opening clause ("If the room itself triggers your spidey sense, leave, or lock the door"),
            # unless the items are short ("If you're stuck, tired, or bored"); since 2026-10-17 (E186) an opening phrase
            # too ("In Buddhism, death isn't an off switch, and it isn't...")
            if _w0(first) in LEAD | PREP and not (len(mw) <= 2 and len(last.split()) <= 3): continue
        a = seg[k-2][0] + len(seg[k-2][1].rstrip()) - len(' '.join(first.split()[-5:]))
        b = seg[k][0] + len(seg[k][1]) - len(seg[k][1].lstrip()) + len(' '.join(last.split()[:5]))
        hits.append(('serial', a, b))
    # 4. the serial list without its last comma: "A, B and C" (a short "B and C" segment after a comma)
    for k in range(1, len(seg)):
        part = seg[k][1].strip()
        m = re.match(r"[^\s]+(?:\s+[^\s]+)?\s+(and|or)\s+([^\s]+)(?:\s+[^\s]+){0,3}[.!?\"”)]*$", part, re.I)
        if not m: continue
        if _w0(part) in LEAD | PRON | {'not'} or re.match(r"(and|or)\b", part, re.I) or NOT_OR.search(part): continue
        # E186 (2026-10-17): a doubled word or a fixed pair is one item, not two ("intending, over and over, bends the mind")
        if PAIR_IDIOM.match(part): continue
        if _w0(m.group(2)) in PRON or part.startswith('"'): continue  # "“No, that's not right for me,” and they call it": a clause
        prev = seg[k-1][1].strip()
        if not prev or (k - 1 == 0 and (len(prev.split()) <= 1 or _w0(prev) in LEAD | PREP)): continue   # "If words are there, speak or write them"; "In that view, thought and intention shape the mind" (E186)
        # "Or something does come, a voice or a hunch, and": the pair says what came (an aside), it isn't a third item
        if re.match(r"(a|an|the|some)\s", part, re.I) and re.search(r"\b(does|do|did|is|are|was|were|can|could|will|would|might|may|has|have|had|comes?|came)\b", prev, re.I):
            continue
        a = seg[k-1][0] + len(seg[k-1][1].rstrip()) - len(' '.join(prev.split()[-4:]))
        hits.append(('serial, no last comma', a, seg[k][0] + len(seg[k][1])))
    # one long list can match twice, or by two rules: count it once
    hits.sort(key=lambda h: h[1]); out = []
    for kind, a, b in hits:
        same = [i for i, o in enumerate(out) if (o[0] == kind and (kind.startswith('repeated') or a <= o[2] + 3))
                or (o[0].startswith('serial') and kind.startswith('serial') and a < o[2] and b > o[1])]
        if same:
            i = same[-1]; out[i] = (out[i][0], out[i][1], max(b, out[i][2])); continue
        out.append((kind, a, b))
    return out

def triads(s):
    """[(kind, excerpt, quoted)] for each list of three or more in sentence s. Quoted words (a prayer, a line
    someone says) are read on their own, so their commas don't split the sentence, and their lists are marked."""
    s = re.sub(r'\s+', ' ', s).strip()
    # E186 (2026-10-17): the sentence splitter can leave a quote's closing mark on the next sentence ('make it simpler: "I
    # miss you, and I care.'), and an unclosed quote wasn't masked, so its words read as a list with the sentence's own
    if straight(s).count('"') % 2:
        s += '"'
    n = straight(s)   # matched with straight quotes; one character for one, so the excerpts come from s as written
    masked = QUOTED.sub(lambda m: '"' + 'Q' * (len(m.group(0)) - 2) + '"', n)
    res = [(k, s[a:b].strip(' ,'), False) for k, a, b in _find(masked)]
    for m in QUOTED.finditer(n):
        inner = s[m.start() + 1:m.end() - 1]
        res += [(k, inner[a:b].strip(' ,'), True) for k, a, b in _find(straight(inner))]
    return res


# H1 (Joel, 2026-10-06): "oh yeah that heading looks way ai for sure. always trying to do an x not y statement, isn't that
# on your tells list? humans don't do x not y as much." The published "The Medicine Part, Without Pretending It Isn't There"
# read AI with the paragraph after it in Pangram's web app, while that paragraph passed alone; his "The Medicine Part - Yes,
# I'm Naming It" passed. The linter dropped headings until then, so no rule ever saw one.
HEAD_XNOTY = re.compile(r"(?:,|\s[-—–:])\s*(?:without|not|never|no)\b|^(?:not|never)\b[^,]*,|\b(?:without pretending|not just|not only)\b", re.I)
HEAD_NEG = re.compile(r"\b(?:isn['’]t|aren['’]t|wasn['’]t|doesn['’]t|don['’]t|not|without)\b", re.I)
# O10 (Joel, 2026-10-06): "'Key here' can't be how you open a section. that's referring to something. Key where? what?"
# A trace had flagged its "here" as unanchored; the finding was kept and he caught it.
POINTER_FAIL = re.compile(r"^(?:the\s+)?key\s+(?:here|thing here|point here)\b|^here['’]?s the (?:thing|deal|key)\b|^here is the (?:thing|deal|key)\b", re.I)

# O14 (Joel, 2026-10-07 01:43, on section 7 P3): "you replaced commas and even 'or' with 'and and and and' that looks like
# emulate trying to cheat, and it wasn't needed. still passes pangram with normal syntax". Emulate's sentence was "It's not
# like calling something by a certain name dissolves the childhood panic and the comparison and the terror of abandonment
# and the desire to control another person." His: "...dissolves the childhood panic, the comparison, the terror of
# abandonment, or the desire to control another person." So a list keeps commas and its own "or". Counted per stretch of
# a sentence between punctuation marks: two repeats of the same "and" or "or" are a REVIEW, three a FAIL.
POLY_SPLIT = re.compile(r"[,;:()\[\]—–]|\s-\s|\s--\s")
def polysyndeton(s):
    """The longest chain of one conjunction repeated with short items between (six words or fewer; a pair counts only
    when the item between is three words or fewer), within a stretch between punctuation marks. "and who would notice
    and act" is a pair; "a relationship secret from the child's mother or another" is not a chain."""
    worst = 0
    for seg in POLY_SPLIT.split(QUOTED.sub(' ', s)):
        toks = re.findall(r"[\w'’]+", seg.lower())
        for conj in ('and', 'or'):
            idx = [i for i, t in enumerate(toks) if t == conj]
            run = 1; best = 1 if idx else 0
            for a, b in zip(idx, idx[1:]):
                gap = b - a - 1
                run = run + 1 if 1 <= gap <= 6 else 1
                best = max(best, run)
            if best == 2:
                pairs = [b - a - 1 for a, b in zip(idx, idx[1:])]
                if not any(1 <= g <= 3 for g in pairs):
                    best = 1
            worst = max(worst, best)
    return worst

# O15 (Joel, same message): "section 5 unusual spellings should help pass pangram, but that's also cheating i'd say, so
# you can fix them." His "priveleged", "contageous", "re-incarnation" and the like. A REVIEW, for his lines too: a coinage
# ("pl/ork", "technosphere") or a rare word stays; a misspelling or an odd hyphenation gets fixed, without a Pangram recheck
# (20:38: "no need to recheck pangram to fix a typo"). Needs pyspellchecker; without it the check is skipped and says so.
try:
    from spellchecker import SpellChecker
    _SPELL = SpellChecker()
except Exception:
    _SPELL = None
# prefixes whose closed form is the usual one ("re-incarnation", "pre-requisite", "contra-indications"); a compound like
# "grown-up" is left alone
HYPHEN_PREFIXES = {'re', 'pre', 'contra', 'co', 'non', 'anti', 'counter', 'inter', 'multi', 'semi', 'sub', 'super', 'un', 'over', 'under'}
def odd_spellings(s):
    if _SPELL is None:
        return []
    out = []
    for tok in re.findall(r"[A-Za-z][A-Za-z'’-]*[A-Za-z]", QUOTED.sub(' ', s)):
        if any(c.isupper() for c in tok) or '/' in tok:
            continue   # names, and coinages written with a slash
        t = re.sub(r"['’](s|t|re|ve|ll|d|m)$", '', tok.lower())
        if t.endswith("n") and tok.lower().endswith(("n't", "n’t")):
            continue
        if '-' in t:
            joined = t.replace('-', '')
            if t.split('-')[0] in HYPHEN_PREFIXES and _SPELL.known([joined]):
                out.append(tok + ' (the closed form "%s" is standard)' % joined)
            continue
        if len(t) > 3 and not _SPELL.known([t]):
            out.append(tok)
    return out

# O16 (Joel, same message, on section 6 P8 and P9): "i fixed p8p9, it was way overcompleting itself, now it passes pangram
# together". He cut the closing "These are all questions that a community should consider in advance." and a five-item
# list of protections. A REVIEW on a paragraph's last sentence when it sums the paragraph up. Cutting is his call: propose
# the cut with the passage quoted, don't make it.
SUMMARY_CLOSE = re.compile(r"^(?:these|those|all (?:of )?(?:these|those|this)|this|that)(?:\s+\w+){0,2}\s+(?:are|is|were)\s+all\b"
                           r"|^(?:all (?:of )?(?:these|those|this)|this is (?:all )?why|that['’]?s (?:all )?why|in short|in the end|"
                           r"ultimately|taken together|in sum|to sum up)\b", re.I)
# O17 (Joel, 2026-10-07 15:05, on community section 8 P18's "A scared or confused kid may get mixed up telling it and
# still need protection"): "Another AI tell is 'may be X and still Y' make sure that's in the shared tells list. Humans
# don't use that as much." The same section's P14 had "Fear like that can destroy that gift and still not prevent
# abuse". A REVIEW: say the two things plainly and keep the original's modal over both halves ("can destroy that gift,
# and it might not even prevent abuse" passed Pangram in the whole section and kept the possibility).
STILL_TAIL = re.compile(r"\b(?:may|might|can|could|will|would|should|must)\b[^.!?;:]{1,80}?\band\s+still\b", re.I)
POINTER_HEAD = re.compile(r"^(?:this|that|these|those|it|here|there|the other|another|such)\b(?!\s+(?:is a|are)\b)", re.I)

def heading_checks(raw):
    """Flags (severity, rule, text) for each markdown heading and the opener of the paragraph under it."""
    raw = re.sub(r'<!--.*?-->', '', raw, flags=re.S)
    blocks = []
    for b in (x.strip() for x in re.split(r'\n\s*\n', raw) if x.strip()):
        ls = b.split('\n')
        if len(ls) > 1 and re.match(r'^#+\s', ls[0]):      # a heading line with its paragraph right under it
            blocks += [ls[0], '\n'.join(ls[1:]).strip()]
        else:
            blocks.append(b)
    out = []
    for i, b in enumerate(blocks):
        m = re.match(r'^#+\s+(.*)$', b)
        if not m:
            continue
        h = m.group(1).strip()
        hn = straight(h)
        if HEAD_XNOTY.search(hn):
            out.append(('FAIL', 'H1 x-not-y heading (Joel 2026-10-06: "always trying to do an x not y statement ... humans don\'t do x not y as much"; 2026-10-07: "should be fully banned"); name the thing, as his "The Medicine Part - Yes, I\'m Naming It"', h))
        elif HEAD_NEG.search(hn):
            out.append(('REVIEW', 'H1 a negation in a heading: check it isn\'t an x-not-y frame (Joel 2026-10-06)', h))
        for sev, rule in emoji_flags(h):   # O26: a heading's emoji is on the allowlist too
            out.append((sev, rule, h))
        for nb in blocks[i + 1:]:
            if re.match(r'^#+\s', nb):
                break
            t = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', nb).replace('*', '').strip()
            if not t or t.startswith('![') or re.match(r'^image \d+$', t, re.I) or (len(t.split()) <= 3 and not t.endswith(('.', '?', '!'))):
                continue
            first = sentences(t)[0] if sentences(t) else t
            if POINTER_HEAD.match(straight(first)) and not POINTER_FAIL.match(straight(first)):
                out.append(('REVIEW', 'O10 the first sentence under a heading opens with a pointer: say what it points at, since nothing above it in the section does (Joel 2026-10-06, on "Key here": "that\'s referring to something. Key where? what?")', first))
            break
    return out


# ---- 2026-10-11: the tells the linter didn't check (TELLS-COVERAGE-20261011.md, table 1). Each is in tells_registry.json
# with its source and an example, and the module docstring says where each comes from. All match straight(sentence).
# O22: first-person staging (AGENTS.md "Code review rules"; SKILL.md "Fake personal stake"). "I want" at a sentence's
# start is O20's; these are the other forms the two files name.
STAGING = re.compile(r"\bI care about\b|\bI(?:'d| would) want to see\b|\bthat tells me\b"
                     r"|\bthat(?:'s| is) where\b[^.?!]{1,60}?\bmatters? (?:to|for) me\b"
                     r"|\b(?:this|that|it) is (?:one|another|the) reason (?:why )?I want\b"
                     r"|\bthe version I want is\b|\bwhat matters (?:most )?to me is\b", re.I)
# O23: research notes told as narration (AGENTS.md, "Research-process compression gate"). "I thought" alone is too common
# to flag; it's flagged in a paragraph that also narrates the check, where it starts the diary.
RESEARCH_NOTE = re.compile(r"\bI(?:'d| had) heard\b|\bI (?:double-)?checked\b|\bI looked (?:it|this|that) up\b"
                           r"|\bthe check I did\b|\bI wasn't sure what the (?:term|word|name)\b", re.I)
RESEARCH_THOUGHT = re.compile(r"\bI (?:had )?thought\b", re.I)

def without_quotes(n):
    """n (straight quotes) with the words in double quotes taken out, for the first-person rules. sentences() drops a
    closing quote at the end of a sentence, so an odd last quote runs to the end."""
    return QUOTED.sub('""', n + '"' if n.count('"') % 2 else n)

# O24: stock lines (the gate's 2026-10-10 prediction review). "sure. But", from the same list, is O2's.
STOCK_LINE = re.compile(r"\bI see the need (?:to|for)\b|\bit(?:'s| is) also important to\b|\bone thing to (?:notice|note) about\b", re.I)
# O25: "even" and "actually" (TELLS-FROM-PANGRAM-DATA-20261007.md, finding 3). Not "even if"/"even though" (B1), and not
# an "Even" that opens a sentence (finding 4: it went with the passing drafts).
EVEN_ACTUALLY = re.compile(r"\bactually\b|\beven\b(?!\s+(?:if|though)\b)", re.I)
# O28: "It's one thing to X. It's another to Y", in one sentence or across two (JOEL-FIXES-CATALOGUE, Joel's fixes of
# 2026-10-02, community section 3 P6: "A contrast has to say which side is true.").
ONE_THING = re.compile(r"\bit(?:'s| is) one thing to\b[^.?!;]{1,150}?[.?!;,]['\"]?\s+(?:but\s+)?(?:it|that)(?:'s| is) "
                       r"(?:quite )?(?:another|a different (?:thing|matter|story)|something else)\b", re.I)
# O29: a question ends with "?", a closing quote or bracket allowed after it.
QUESTION_END = re.compile(r"\?[\"')\]]*$")
# O31 and O32: from the window Pangram flagged in Minimal-fix lesson 1 (JOEL-FIXES-CATALOGUE).
WHEN_DONT = re.compile(r"^(?:(?:and|but|so|or)\s+)?when\b[^.?!]{1,120}?,\s*(?:don't|do not|never)\b", re.I)
KIND_OF_WHOLE = re.compile(r"\b(?:a|one) kind of\b[^?!]{1,60}?\bbut\b[^.?!]{0,30}?\bnot the whole\b", re.I)
# O33: the stock casual moves (gate, "Repairing a failed draft").
STOCK_CASUAL = re.compile(r"^(?:nope[.!]+$|aww+[,.!]?\s+buddy\b)", re.I)
# O34, O35, O36: fixed phrases (JOEL-FIXES-CATALOGUE "In his words"; gate step 2; the gate's prediction review).
WOULDNT_CALL = re.compile(r"\bI (?:wouldn't|would not) call (?:that|this|it)\b", re.I)
WITH_OR_WITHOUT = re.compile(r"\bwith or without\b", re.I)
# E186 (Joel, 2026-10-17 14:01 UTC, on How Much Happiness P4: "here we got that X can without Y ai tell"; my version had "A
# meal can help, and so can a boundary or a kind sentence, without touching the question underneath"). In the single-
# paragraph screens stored in articles/inner-child-therapy/tools/pangram-runs (2026-10-14 to 10-17), "without" and an -ing
# word was in 67 of the 534 that read AI (13%) and 6 of the 181 that read Human (3%); "can ... without ...ing" in 20 and 2.
# So that form is a FAIL in my sentences, the rest a REVIEW.
CAN_WITHOUT = re.compile(r"\bcan(?:not|['’]t)?\b[^.?!;]{0,90}?\bwithout\s+(?!(?:any|some|no|every)thing\b)[\w'’]+ing\b", re.I)
WITHOUT_ING = re.compile(r"\bwithout\s+(?!(?:any|some|no|every)thing\b)[\w'’]+ing\b", re.I)
# E186: his fixes of a list of three end it on a casual catch-all ("or a bit of each", 2026-10-03; "whatever works",
# 2026-10-17), which keeps it a REVIEW; any other list of three in my sentence is a FAIL.
CATCH_ALL = re.compile(r"(?:,\s*|\b(?:or|and)\s+)(?:a bit of (?:each|both|everything|all)|whatever (?:works|helps|fits)|whatever|"
                       r"all of the above|something like that|stuff like that|that kind of thing|that sort of thing|so on|all that|what have you|"
                       r"you name it|and the like)\b", re.I)
BUT_ALSO = re.compile(r"\bbut also\b", re.I)
# O38: a prerequisite is already required (Joel, 2026-10-11 18:35: "you can't say "required as pre-reqs" that's redundant")
PREREQ = r"pre-?req(?:uisite)?s?"
# O40: "capacity" as therapy-speak (Joel, 2026-10-12 17:23: "capacity is an AI tell"; "capacity is ok when explained as free resource")
CAPACITY = re.compile(r"\bcapacit(?:y|ies)\b", re.I)
FREE_RESOURCE = re.compile(r"\bfree[\s-]+resources?\b", re.I)
REDUNDANT_PREREQ = re.compile(r"\b(?:required|mandatory|necessary|needed)\s+(?:as\s+)?(?:an?\s+)?" + PREREQ + r"\b"
                              r"|\b" + PREREQ + r"\s+(?:(?:that|which)\s+)?(?:(?:are|is|were|was|be|been)\s+(?:(?:all|also|still|first)\s+)?)?"
                              r"(?:required|mandatory|necessary|needed)\b", re.I)

# O39: two parentheticals in a row (Joel, 2026-10-12 05:33: "you can't put p22 into parentheses... that's 2 parentheticals
# in a row..."). A sentence counts when the whole of it is in parentheses.
def paren_sentences(p):
    """The spans (start, end) of the parenthetical sentences in paragraph p: a top-level group in parentheses that starts
    where a sentence can (the paragraph's start, or after . ! ? with an optional closing quote or parenthesis) and ends the paragraph or
    is followed by a space. The sentence splitter keeps "right now. (This doesn't mean ...)" as one sentence, so this
    reads the paragraph's characters instead."""
    spans, depth, start = [], 0, None
    for i, ch in enumerate(p):
        if ch == '(':
            if depth == 0:
                start = i
            depth += 1
        elif ch == ')' and depth:
            depth -= 1
            if depth == 0 and start is not None:
                before = p[:start].rstrip()
                after = p[i + 1:]
                if (not before or re.search(r'[.!?…]["\'”’]?\)?$', before)) and (not after.strip() or after[:1].isspace()):
                    spans.append((start, i + 1))
                start = None
    return spans

# O26: emoji (gate step 9, "Joel's bans and the allowlist"; tools/humanization/EMOJI-LIST.md). An emoji is a pictograph
# (U+1F000 to U+1FAFF), a symbol drawn as an emoji (followed by U+FE0F or a skin tone), or one of the symbols that are
# emoji by default (⚡ ✨ ✅ ❌ ⭐ and the like), with its skin tone and any zero-width-joined parts (🧘🏿‍♀️ is one).
_EMOJI_BASE = (r'[\U0001F000-\U0001FAFF]'
               r'|[\U000000A9\U000000AE\U00002000-\U00002BFF\U00003030\U0000303D\U00003297\U00003299](?=\U0000FE0F|[\U0001F3FB-\U0001F3FF])'
               r'|[\U0000231A\U0000231B\U000023E9-\U000023EC\U000023F0\U000023F3\U000025FD\U000025FE\U00002614\U00002615\U0000261D'
               r'\U00002648-\U00002653\U0000267F\U00002693\U000026A1\U000026AA\U000026AB\U000026BD\U000026BE\U000026C4\U000026C5'
               r'\U000026CE\U000026D4\U000026EA\U000026F2\U000026F3\U000026F5\U000026FA\U000026FD\U00002705\U0000270A\U0000270B'
               r'\U00002728\U0000274C\U0000274E\U00002753-\U00002755\U00002757\U00002795-\U00002797\U000027B0\U000027BF'
               r'\U00002B1B\U00002B1C\U00002B50\U00002B55]')
_EMOJI_PART = r'(?:' + _EMOJI_BASE + r')\U0000FE0F?[\U0001F3FB-\U0001F3FF]?[\U000E0020-\U000E007F]*'
EMOJI = re.compile(r'[\U0001F1E6-\U0001F1FF]{2}|' + _EMOJI_PART +
                   r'(?:\U0000200D[\U0001F000-\U0001FAFF\U00002000-\U00002BFF]\U0000FE0F?[\U0001F3FB-\U0001F3FF]?)*')
POINTER_EMOJI = set('\U0001F447\U0001F449\U0001F446\U0001F448\U0000261D')   # 👇 👉 👆 👈 ☝
EMOJI_LIST = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'EMOJI-LIST.md')
_ALLOWED = None

def _emoji_key(e):
    return e.replace(chr(0xFE0F), '').replace(chr(0xFE0E), '')   # the variation selectors: ❤️ and ❤ are one emoji

def emoji_allowlist():
    """The emoji in EMOJI-LIST.md's "## Allowlist" section: his list, his own placements and each later yes, read from the
    file so a yes he gives there counts at once. A line that tells of a wrong guess is skipped (the 🫩 bullet). None
    when the file isn't there; then only the pointers and 😉 are checked."""
    global _ALLOWED
    if _ALLOWED is None:
        try:
            md = open(EMOJI_LIST, encoding='utf-8').read()
        except OSError:
            _ALLOWED = False
        else:
            m = re.search(r'^## Allowlist.*?(?=^## |\Z)', md, re.S | re.M)
            _ALLOWED = {_emoji_key(e) for line in (m.group(0) if m else '').split('\n') if 'guessed' not in line
                        for e in EMOJI.findall(line)}
    return _ALLOWED or None

def emoji_flags(s):
    """[(severity, rule)] for the emoji in s: a pointer, 😉, or one off the allowlist; one flag of each kind."""
    out, allowed = [], emoji_allowlist()
    for e in EMOJI.findall(s):
        k = _emoji_key(e)
        if k[0] in POINTER_EMOJI:
            f = ('FAIL', 'O26 owner ban: a pointer emoji (👇 👉 👆 👈 ☝️; Joel 2026-10-01: "i don\'t want those pointer emojis those look super ai, only after seen them from ai slop, don\'t ever use those")')
        elif k == '\U0001F609':
            f = ('FAIL', 'O26 owner ban: 😉 (Joel 2026-10-01: "that one also looks like mainly used by AI (or by scammers)")')
        elif allowed is not None and k not in allowed:
            f = ('FAIL', 'O26 an emoji off the allowlist in tools/humanization/EMOJI-LIST.md (gate step 9: "everything else counts as banned until Joel says yes"); take it out, or ask him about that one')
        else:
            continue
        if f not in out:
            out.append(f)
    return out

# O27: rough edges in my text (JOEL-FIXES-CATALOGUE "What he adds" 9). An end mark is . ! ? … : or ;, before any closing
# quotes or brackets; an emoji or an ASCII face can end a paragraph too.
DOUBLE_SPACE = re.compile(r'(?<=\S) {2,}(?=\S)')
END_MARK = re.compile(r'(?:[.!?…:;]|[:;]-?[()DPp]|' + _EMOJI_PART + r')[\s"\')\]*_]*$')

def sentence_spans(p, ss):
    """(start, end) of each sentence of paragraph p in p with its whitespace collapsed, the text sentences() splits."""
    cp, spans, cur = re.sub(r'\s+', ' ', p), [], 0
    for s in ss:
        k = cp.find(s, cur)
        k = cur if k < 0 else k
        spans.append((k, k + len(s)))
        cur = k + len(s)
    return spans

# O30: a phrase said three or more times in one paragraph (gate, 2026-10-07 20:21; JOEL-FIXES-CATALOGUE, P22). A phrase is
# two to four words with a content word in it; a hyphenated word is one word. Left out: a phrase that opens with "the",
# "a" or a possessive, or always comes right after one, since that's a thing named again ("the community"; "your little
# one", the Inner Child article's word for the reader's inner child, was 38 of the first 43 hits on the calibration texts),
# and an occurrence that opens a sentence (a run of parallel questions is O29's). "ability to" four times in a list of
# rights, twice as "the ability to", still counts.
PHRASE_SKIP_FIRST = set('the a an this that these those my your his her its our their'.split())

def repeated_phrases(ss, mine):
    """[(phrase, count, [sentence indexes])] for each phrase said three or more times in a paragraph's sentences ss, at
    least once in a sentence of mine; the longest form of each, not its parts."""
    toks = [re.findall(r"[a-z]+(?:['-][a-z]+)*", straight(s).lower()) for s in ss]
    found = {}
    for n in (4, 3, 2):
        counts = {}
        for i, t in enumerate(toks):
            for j in range(1, len(t) - n + 1):   # j = 0 opens the sentence
                g = tuple(t[j:j + n])
                if g[0] in PHRASE_SKIP_FIRST or not any(w not in STOP and len(w) > 2 for w in g):
                    continue
                counts.setdefault(g, []).append((i, t[j - 1] in PHRASE_SKIP_FIRST))
        for g, occ in counts.items():
            where = [i for i, _ in occ]
            if len(where) >= 3 and not all(named for _, named in occ) and any(mine[i] for i in where):
                phrase = ' '.join(g)
                # "them as adults" three times holds "as adults" three times: report the longer one only, unless the
                # shorter one is said more often
                if not any(' ' + phrase + ' ' in ' ' + longer + ' ' and len(where) <= c for longer, (c, _) in found.items()):
                    found[phrase] = (len(where), sorted(set(where)))
    return [(ph, c, w) for ph, (c, w) in found.items()]


# O42: "quietly" right after one of these says how a sound or a movement was made, which is the word's own job.
QUIET_LITERAL = (r"(?:said|say|says|saying|spoke|speak|speaks|speaking|talk\w*|whisper\w*|sang|sing\w*|hum\w*|laugh\w*|cr(?:y|ied|ies|ying)|"
                 r"sob\w*|breath\w*|clos(?:e|ed|es|ing)|shut\w*|walk\w*|tiptoe\w*|play\w*|knock\w*|mov(?:e|ed|es|ing)|left|leave|leaving|"
                 r"enter\w*|sat|sit\w*|slipped|slip|wept|weep\w*)")
# O41: a count pointing back at the text's own advice
_NUM = r"(?:two|three|four|five|six|seven|2|3|4|5|6|7)"
COUNT_BACK = re.compile(r"\b(?:do|try|follow|keep|remember|use|start with|practice|apply|get through)\s+(?:all\s+)?(?:these|those|the)\s+"
                        + _NUM + r"\s+(?:things|steps|tips|rules|ideas|practices|points|moves|habits|ways)\b"
                        r"|^(?:These|Those)\s+" + _NUM + r"\s+(?:things|steps|tips|rules|ideas|practices|moves|habits)\b", re.I)
# S1/S2 (Joel, 2026-10-17 13:11, on section 16: "damn you have three sentences ending in exclamation marks in a row that's pretty
# nuts, you should check the article style before you do something so far out of range"). The article's own range comes from
# --style (an article's STYLE.json) or from --installed; without either, these defaults (the community article on 2026-10-17:
# no stretch of four sentences outside quotes with more than two exclamations, and about 4% of sentences end with one).
BANG_WINDOW, BANG_MAX_DEFAULT, BANG_SHARE_DEFAULT = 4, 2, 0.04
QUOTED = re.compile(r'"[^"\n]*"|“[^”\n]*”')
# captions, image lines and embeds are the page's, not the writer's sentences (a caption quotes the graffiti it shows)
NOT_PROSE = re.compile(r'^(?:\[caption\]|\[image \d+\]|image \d+\b|Double click to interact|\[[^\]]+\]\(https?://[^)]*\)\s*(?:Copy link)?$)')


def bang_sequence(paragraph_texts):
    """[(ends with "!", paragraph index)] for every sentence outside quotes, in reading order. A quotation ("Tolerance!
    Openness! ...") becomes one token, so someone else's exclamations aren't the writer's."""
    out = []
    for k, p in enumerate(paragraph_texts):
        if NOT_PROSE.match(p.strip()):
            continue
        q = QUOTED.sub(lambda m: 'Q.' if re.search(r'[.!?]["”]$', m.group(0)) else 'Q', re.sub(r'\s+', ' ', p))
        for s in sentences(q):
            t = s.rstrip(' )"”’\'')
            out.append((t.endswith('!'), k))
    return out


def bang_range(paragraph_texts):
    """(the most exclamations in any BANG_WINDOW sentences in a row, the share of sentences that end with one)"""
    seq = bang_sequence(paragraph_texts)
    most = max((sum(b for b, _ in seq[i:i + BANG_WINDOW]) for i in range(max(1, len(seq) - BANG_WINDOW + 1))), default=0)
    return most, (sum(b for b, _ in seq) / len(seq) if seq else 0.0)


# R2 (Joel, 2026-10-17 13:11, on section 15's "It's also the thorny boundary issue ..." for the published "This is also the
# boundary problem ...": ""this" is not the same as "it"... you can't use those interchangeably all the time"). A published sentence
# whose subject is a pointing "this" or "that" points at what was just said; "it" names a thing. Trace r4 T7 had called the two
# the same referent. A sentence of mine that turned one into the other fails; the published word goes back.
DEMONSTRATIVE_OPEN = re.compile(r"^(?:And |But |So )?(This|That|These|Those)\s+(?:is|was|are|were|'s|means|meant|makes|made|does|did|"
                                r"doesn't|didn't|isn't|wasn't|has|had|can|could|will|would|should|may|might|must|gives|leaves|matters|"
                                r"explains|shows|keeps|becomes|became|seems|sounds|happens|works|helps|takes|turns|puts|changes|also|"
                                r"alone|all|one)\b")
IT_OPEN = re.compile(r"^(?:And |But |So )?(It|It's|Its|They|They're)\b")
# a dummy "it" points at nothing ("It's possible that records are private"), so it can't have taken a "that"'s place
DUMMY_IT = re.compile(r"^(?:And |But |So )?It(?:'s| is| was| may be| might be| could be| would be)\s+(?:\w+ly\s+)?(?:possible|likely|unlikely|"
                      r"true|clear|hard|easy|important|worth|obvious|interesting|fine|okay|OK|better|best|good|bad|sad|funny|strange|weird|"
                      r"rare|common|tempting|tough|difficult|impossible|necessary|unclear|time|up to|no wonder|not that)\b")
# A2 (Joel, 2026-10-17 13:11, on section 15's "I like that." after the Zapatista negotiation: "for p6 at the end you added "i like
# that." why? I actually don't know that i like that"). A reaction that states the writer's liking, approval or feeling is an
# opinion, not a pause, and the published text has to hold it. The trace brief had told reviewers a short reaction is there on
# purpose unless it states something new about the world (trace r4 T8: ""I like that." is the deliberate reaction and states no
# new fact").
EVAL_OPINION = re.compile(r"\bI\s+(?:really\s+|kind of\s+|sort of\s+|actually\s+|totally\s+|just\s+|do\s+)?(?:like|love|admire|appreciate|"
                          r"enjoy|adore|prefer|hate|dislike|respect)\s+(?:that|this|it|them|those|these|how|what|the way)\b"
                          r"|^(?:Love|Like|Gotta love) (?:that|this|it)\b|\bwhich I (?:love|like|admire|appreciate)\b"
                          r"|^I'm (?:so )?(?:glad|happy|thrilled|impressed)\b", re.I)
EVAL_IN_SOURCE = re.compile(r"\bI\s+(?:\w+\s+){0,2}(?:like|love|admire|appreciate|enjoy|adore|prefer|hate|dislike|respect|glad|happy)\b", re.I)


# O48: a form of "be" or "get" and a past participle (regular "-ed", or a common irregular one), with an adverb allowed between
# ("is being used", "are disclosed", "was quietly told"); adjectives that end in -ed ("is interested") are counted too, which is
# why the check is a REVIEW for a run of three or more in a paragraph, not a FAIL.
# O52: three or more things in a row, each with its own small word ("a task, a boundary, a meal"), the run ending the question
NOUN_RUN = re.compile(r"(?:\b(?:a|an|the|some|your|any)\s+[a-z]+(?:\s+[a-z]+)?\s*,\s*){2,}(?:(?:or|and)\s+)?"
                      r"\b(?:a|an|the|some|your|any)\s+[a-z]+(?:\s+[a-z]+)?\s*\?", re.I)
# O53 to O58: phrases Joel cut in his Pangram history (fix-20261102/joel-pangram/history/HISTORY-LEARNING.md): the rule, the
# pattern (straight quotes), what it is, and what he did instead.
HISTORY_CUTS = [
    ('O53', r"\bwon't mind\b", '"won\'t mind" ("A good therapist or helpline won\'t mind.")',
     'say the plain thing, the way he did ("That\'s a normal and expected question."), or take it out'),
    ('O54', r"\bone more thing\b", '"One more thing about…"', 'start with the thing itself, the way he did ("Let\'s say…")'),
    ('O55', r"\bthat's not good because\b", '"And that\'s not good because…"',
     'fold it into its sentence, the way he did ("…it, which is humiliating.")'),
    ('O56', r"\ba last resort\b", '"a last resort" ("A full break from your little one is a last resort, unless…")',
     'say when it applies, or take it out (he cut it)'),
    ('O57', r"\bthough it's often\b", '"though it\'s often"', 'say it the way he did ("and of course that\'s")'),
    ('O58', r"\bcan feel a lot like\b", '"can feel a lot like" ("which can feel a lot like doing it")',
     'say what actually happened, the way he did ("the strategy was not actually implemented, just read")'),
    # O59 and O60: his second account, read 2026-11-02 at his invitation (21:59 UTC: "i logged into the other pangram account if
    # you want to read that history"; fix-20261102/joel-pangram/history2/HISTORY-LEARNING-2.md). "The same goes for" is in his
    # inner child guide, so O59 names the signpost nouns and verbs he cut, not "the same" alone.
    ('O59', r"\bthe same (?:principle|limit|logic|rule|idea|pattern) (?:extends|applies|appears|holds)\b",
     '"The same principle extends to…" ("The same limit appears…")', 'start with the case itself, the way he did ("In…")'),
    ('O60', r"\bnot a recipe\b", '"not a recipe" ("…not a recipe you have to follow.")', 'take it out, the way he did'),
]
# O61: a label of up to four words at the start of a sentence, a colon, and a dose within the next two words ("Trial: UMP
# 150–300 mg", "Magnesium Glycinate: 400mg (Night)", "NAC: 1.8g – 2.4g")
# O83 (R-connect; Joel 2026-11-28 "In one trial on.." and 2026-12-06 "In a review..."): a sentence that opens on a study
_STUDY = (r"(?:review|trial|study|studies|meta-analysis|analysis|survey|experiment|case report|case series|cohort|RCT|"
          r"test|lab|scan|scans)")
STUDY_OPEN = re.compile(
    r"\W*(?:In\s+(?:(?:a|an|one|two|three|four|five|six|seven|eight|nine|ten|\d+|the|that|this|their|its|another|later)\s+)?"
    r"(?:[\w-]+\s+){0,4}?" + _STUDY + r"s?\b"
    r"|In\s+(?:rats?|mice|a mouse|animals|(?:rat|mouse|human|animal)\s+(?:brain\s+)?cells|test tubes?|the lab)\b"
    r"|When\s+(?:\d+|a few|a group of|some)\s+(?:[\w-]+\s+){0,2}?(?:people|adults|men|women|patients|kids|children|"
    r"volunteers|students|subjects|veterans|rats|mice)\b"
    r"|(?:A|An|One|Another|Two|Three)\s+(?:[\w-]+\s+){0,3}?" + _STUDY + r"\s+(?:of|on|in|with|found|showed|shows|reports)\b)",
    re.I)
# O84 (Joel, 2026-12-06 22:58 UTC, his fix of the potassium science paragraph: "i keep fixing this kind of thing over and
# over"): a claim whose study is tucked behind a small connective with its citation trailing at the end of the sentence.
STUDY_TUCKED = re.compile(r"\b(?:since\b|as\s+(?:\w+\s+){1,3}?(?:did|does|do|had|has)\b|at least among\b)", re.I)
CITE_END = re.compile(r"\((?:[^()]*?\b(?:et al|[A-Z][a-z]+)\b[^()]*?(?:19|20)\d\d[a-z]?)\)\s*[.!?]?[\"'\u201d]*\s*$")
EVIDENCE_SAID = re.compile(r"\b(?:as (?:shown|evidenced|found|reported|seen)|(?:that|which) (?:showed|shows|found|finds|"
                           r"studied|followed|tested)|(?:was|were|been) shown|showed that|found that|shown by|evidence)\b", re.I)
# O85 (Joel, 2026-12-07 17:24 UTC, his fix of the DMSO paragraph, question 83, after 17 tries of mine kept two Low windows):
# a claim tied to its study by punctuation, a claim line then a colon ("It quiets glutamate right at its receptors, at
# least in rat brain cells in a dish: at 0.5 to 1.5%, DMSO quickly ...") or a "where" clause (", where DMSO made up 0.5
# to 1.5% of the fluid and ..."). He said the link in words: "We know from rat studies that at a concentration of ...".
STUDY_PUNCT = re.compile(r"\b(?:in|among|with|on)\s+(?:[\w-]+\s+){0,4}?(?:rats?|mice|mouse|people|adults|patients|children|"
                         r"volunteers|subjects|cells|neurons|sheep|dogs|animals|trials?|studies|study|dish|culture)\b"
                         r"[^.:;!?]{0,40}?(?::\s+\S|,\s+where\b)", re.I)
DOSE_SPEC = re.compile(r"^\W*[A-Z][\w'&/-]*(?:\s+[\w'&/()-]+){0,3}\s*:\s*(?:[^\s\d]\S*\s+){0,2}~?\d+(?:[.,]\d+)?\s*"
                       r"(?:[-–]\s*\d+(?:[.,]\d+)?\s*)?(?:mg|g|mcg|µg|ml|mL|IU)\b")
PASSIVE = re.compile(r"\b(?:am|is|are|was|were|be|been|being|get|gets|got|gotten|getting)\s+(?:\w+ly\s+)?(?:being\s+)?"
                     r"(?:\w+ed|told|given|taken|made|done|seen|known|shown|held|kept|left|lost|found|brought|bought|caught|"
                     r"taught|thought|sold|built|sent|spent|put|set|led|said|paid|meant|felt|heard|written|driven|hidden|"
                     r"chosen|broken|spoken|forgotten|forgiven|drawn|grown|thrown|worn|torn|born|borne)\b", re.I)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('draft'); ap.add_argument('--source')
    ap.add_argument('--owner'); ap.add_argument('--quiet', action='store_true')
    ap.add_argument('--installed', help='the article as installed: its sentences passed already and get no flags')
    ap.add_argument('--style', help="the article's STYLE.json (tools/humanization/style_profile.py): the range S1 and S2 hold a draft to")
    a = ap.parse_args()
    raw = open(a.draft, encoding='utf-8').read()
    text = clean(raw)
    owner = set()
    if a.owner:
        owner = {re.sub(r'\s+', ' ', l.strip()) for l in open(a.owner, encoding='utf-8') if l.strip()}
    # --installed (2026-10-03): a section check holds paragraphs that already passed alone and in their sections,
    # some with two lists of three (the When the Adult Voice Feels Fake opening, Love Doesn't Wait P12). Their sentences
    # are treated like the owner's: counted in the metrics, never flagged, so only the new text can fail.
    old = set()
    if a.installed:
        old = {re.sub(r'\s+', ' ', x) for q in paragraphs(clean(open(a.installed, encoding='utf-8').read())) for x in sentences(q)}
        # 2026-10-17: the published section a draft replaces is often still in the installed article, so its sentences counted
        # as passed, and published wording carried into the draft was never judged ("Do those three things", which Joel
        # flagged at 13:11; O12's own text says "judge published wording like new wording"). The --source sentences are the
        # ones being rewritten: they're judged like mine.
        if a.source:
            old -= {re.sub(r'\s+', ' ', x) for q in paragraphs(clean(open(a.source, encoding='utf-8').read())) for x in sentences(q)}
    known = owner | old
    def is_known(x):
        # An owner file can hold whole paragraphs, one per line (the calibration .owner files do); until
        # 2026-10-03 only a sentence that was a whole line matched, so his multi-sentence paragraphs were
        # flagged as mine. A sentence of three words or more inside one of his lines is his.
        n = re.sub(r'\s+', ' ', x)
        return n in known or (len(n.split()) >= 3 and any(n in l for l in owner))
    # chat acronyms the source or the owner lines already use are the article's own register (Joel, 2026-10-01 18:19);
    # read in any case since 2026-10-11 (O37: "lol" got through in lower case)
    src_acronyms = set()
    for extra in ([open(a.source, encoding='utf-8').read()] if a.source else []) + list(owner):
        src_acronyms |= {x.upper() for x in re.findall(ACRONYMS, extra, re.I)}
    ps = paragraphs(text)
    allw = words(straight(text)); nw = len(allw) or 1
    flags = []   # (severity, rule, sentence)
    def flag(sev, rule, s): flags.append((sev, rule, s))
    # H1 and O10 (2026-10-06): headings and the opener under each, from the raw markdown. A heading or opener the owner
    # wrote, or one already installed, isn't flagged.
    installed_raw = open(a.installed, encoding='utf-8').read() if a.installed else ''
    for sev, rule, x in heading_checks(raw):
        if x in installed_raw or is_known(x):
            continue
        flag(sev, rule, x)
    # O19 (2026-10-07): a bulleted or numbered list in the draft, once per list; a list the owner wrote or that's installed isn't flagged
    body = re.sub(r'<!--.*?-->', '', raw, flags=re.S)
    in_list = False
    for line in body.split('\n'):
        if LIST_LINE.match(line):
            item = re.sub(r'^\s*(?:[-*+•]|\d+[.)])\s+', '', line).strip()
            if not in_list and not (item in installed_raw or is_known(item)):
                flag('REVIEW', 'O19 a list (Joel 2026-10-07: "lists of 3 especially, and lists in general are overused by AI. try to avoid that unless it\'s really needed"): keep it only if the meaning really needs it', item)
            in_list = True
        elif line.strip():
            in_list = False
    # O71 (Joel, 2026-11-12 16:48 UTC: "most of all, when the payoff comes too late"). A list, or a run of three questions or
    # more, whose lead-in says no action, with the action or the verdict said after it. His try 7 on my chest-c3 changed only
    # that ("It's more serious if:" made "For the following more serious signs (or if unsure), I'd also call medics:", the two
    # sentences after the list cut): AI Generated, 100% to Human Written. Measured the same day: chest-c3, brain-c3 (h46) and
    # acute-r1-fix2 (h45) all have it and all read AI; his Chest Pain version doesn't. His Serotonin Syndrome list has it ("So
    # if you see any of these patterns, call medics." after it) and reads High, so it is a flag to look at, not a failure; and
    # moving only the action left brain-p1 AI (h48), so the paragraph is rebuilt around it, as acute-c1 was (Human, High).
    def o71_sents(t):
        return [x.strip() for x in re.split(r'(?<=[.?!:])\s+(?=[A-Z"(])', t.strip()) if x.strip()]
    def o71_mine(x):
        return not (x in installed_raw or is_known(x))
    lines71 = body.split('\n')
    for line72 in lines71:
        for x72 in o71_sents(re.sub(r'^\s*(?:[-*+•]|\d+[.)])\s+', '', line72)) if line72.strip() and not line72.lstrip().startswith('#') else []:
            if not o71_mine(x72):
                continue
            if SAFE_BARE.search(x72):
                flag('FAIL', O72, x72)
            elif SAFE_ANY.search(x72):
                flag('REVIEW', O72, x72)
            if NEVER_HARM.search(x72) and WHEN_LIMIT.search(x72) and NEG_WORD.search(x72):
                flag('FAIL' if OK_WORD.search(x72) else 'REVIEW', O86, x72)
    for line87 in lines71:
        if not line87.strip() or line87.lstrip().startswith('#'):
            continue
        body87 = re.sub(r'\[([^\]]+)\]\([^)]*\)', r'\1', re.sub(r'^\s*(?:>\s*)?(?:[-*+•]|\d+[.)])?\s*', '', line87))
        body87 = re.sub(r'[*_`]', '', body87).strip()
        parts87 = [x.strip() for x in SHORT_SENT_SPLIT.split(body87) if x.strip()]
        if len(parts87) < 2:
            continue
        for x87 in parts87:
            n87 = len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'’-]*", x87))
            if 1 <= n87 <= 3 and re.search(r'[.!?]["\u201d\')]*$', x87) and o71_mine(x87):
                flag('REVIEW', O87, x87)
    k71 = 0
    while k71 < len(lines71):
        if LIST_LINE.match(lines71[k71]):
            a71 = k71
            while k71 < len(lines71) and LIST_LINE.match(lines71[k71]):
                k71 += 1
            before71 = [l for l in lines71[:a71] if l.strip()]
            after71 = [l for l in lines71[k71:] if l.strip() and not LIST_LINE.match(l)]
            lead71 = o71_sents(before71[-1])[-1] if before71 else ''
            nxt71 = o71_sents(after71[0])[0] if after71 else ''
            # a sentence ending in a colon after the list is the next list's lead-in, not this one's payoff
            if lead71 and nxt71 and not nxt71.endswith(':') and not ACT71.search(lead71) \
                    and (ACT71.search(nxt71) or VERDICT71.search(nxt71)) and (o71_mine(lead71) or o71_mine(nxt71)):
                flag('REVIEW', O71, lead71 + ' ... ' + nxt71)
            if lead71 and COMPLETES_LEAD.search(lead71):
                for item74 in lines71[a71:k71]:
                    it74 = re.sub(r'^\s*(?:[-*+•]|\d+[.)])\s+', '', item74).strip()
                    if it74.endswith('.') and len(o71_sents(it74)) == 1 and o71_mine(it74):
                        flag('REVIEW', O74, lead71 + ' ... ' + it74)
            if lead71 and WARN_LEAD.search(lead71):
                for item73 in lines71[a71:k71]:
                    it73 = re.sub(r'^\s*(?:[-*+•]|\d+[.)])\s+', '', item73).strip()
                    healthy73 = [m for m in HEALTHY.finditer(it73)
                                 if not NOT_HEALTHY.search(it73[max(0, m.start() - 40):m.start()])]
                    if healthy73 and o71_mine(it73):
                        flag('REVIEW', O73, lead71 + ' ... ' + it73)
            continue
        ss71 = o71_sents(lines71[k71]) if lines71[k71].strip() and not lines71[k71].lstrip().startswith('#') else []
        runs71 = []
        for j71, x71 in enumerate(ss71):
            if not x71.endswith('?'):
                continue
            if runs71 and runs71[-1][-1] == j71 - 1:
                runs71[-1].append(j71)
            else:
                runs71.append([j71])
        for r71 in runs71:
            if len(r71) >= 3 and r71[-1] + 1 < len(ss71):
                lead71 = ss71[r71[0] - 1] if r71[0] > 0 else ''
                nxt71 = ss71[r71[-1] + 1]
                if not ACT71.search(lead71) and (ACT71.search(nxt71) or VERDICT71.search(nxt71)) \
                        and (o71_mine(lead71) or o71_mine(nxt71)):
                    flag('REVIEW', O71, (lead71 + ' ... ' if lead71 else '') + nxt71)
        k71 += 1
    mine_words = 0; coach_hits = 0; you_hits = 0
    para_final_short = 0; imper_heavy = 0
    openers = []
    para_mine = []   # B13 (2026-10-18): whether each paragraph has a sentence of mine
    sent_lens = []
    casual = []   # O25: (sentence, count) of "even" and "actually" in my sentences, flagged once the draft's count is known
    prev_paren = None   # O39: (sentence, mine) when the paragraph before ended on a sentence wholly in parentheses
    O39 = ('O39 owner ban: two parentheticals in a row (Joel 2026-10-12 05:33: "you can\'t put p22 into parentheses... '
           'that\'s 2 parentheticals in a row..."): take the second one out of its parentheses, or join it to the text')
    for p in ps:
        ss = sentences(p)
        # The rules match nss, the sentences with straight quotes; the flags quote ss, as written (2026-10-11).
        nss = [straight(x) for x in ss]
        mine_s = [not is_known(x) for x in ss]
        pp = p.strip()
        spans = paren_sentences(pp)
        groups = [(pp[a:b], not is_known(pp[a:b])) for a, b in spans]
        if spans and spans[0][0] == 0 and prev_paren and (prev_paren[1] or groups[0][1]):
            flag('FAIL', O39, prev_paren[0] + ' / ' + groups[0][0])
        for j in range(1, len(spans)):
            if not pp[spans[j - 1][1]:spans[j][0]].strip() and (groups[j - 1][1] or groups[j][1]):
                flag('FAIL', O39, groups[j - 1][0] + ' / ' + groups[j][0])
        prev_paren = groups[-1] if spans and spans[-1][1] == len(pp) else None
        openers.append(' '.join(words(nss[0])[:1]).lower() if ss else '')
        para_mine.append(any(mine_s))
        imps = 0
        passives = 0   # O48: passive verbs in my sentences
        plists = []   # (mine, excerpt) for each list of three outside a quote (E125)
        para69 = []   # O69: my sentences in this paragraph with a correction or contrast frame
        checked = any(m and RESEARCH_NOTE.search(without_quotes(x)) for x, m in zip(nss, mine_s))   # O23: the paragraph narrates a check
        for i, s in enumerate(ss):
            n = nss[i]
            nxt = nss[i + 1] if i + 1 < len(ss) else None
            pair = n if nxt is None else n + ' ' + nxt   # for the rules that read a sentence with the next one
            def spans_next(mt):
                """For a match on pair: None if it doesn't start in this sentence, else what to quote (this sentence, or
                both when it runs into the next one); False when the next one is his."""
                if not mt or mt.start() >= len(n):
                    return None
                if mt.end() <= len(n):
                    return s
                return s + ' ' + ss[i + 1] if mine_s[i + 1] else False
            for o in odd_spellings(s):
                flag('REVIEW', 'O15 unusual spelling or hyphenation, his lines included (Joel 2026-10-07: "unusual spellings should help pass pangram, but that\'s also cheating"); a coinage or a rare word stays, a misspelling gets fixed: ' + o, s)
            mine = mine_s[i]
            w = words(n); sent_lens.append(len(w))
            tri = triads(s)
            plists += [(mine, x) for k, x, q in tri if not q]
            if not mine: continue
            # O69 (Joel, 2026-11-12 14:45 UTC, round 36 of the bad trips guide, after reading my carries of his fixes: "you still use a
            # lot of ai patterns like "this is different. that's different, this other thing is also different" and "x but not y" and
            # so forth, like you're not even trying"). A correction or contrast frame in my sentence, outside brackets: "X is a Y
            # rather than a Z", "does not mean/prove", "isn't X, it's Y", "not X but Y", "X but not Y". Measured on his 112 fixes
            # that day (articles/bad-trips/humanize/h46-20261112/his-fixes/HOW-HE-FIXES.md): he writes these too, 0.97 per 1,000
            # words against 1.37 in the texts he fixed, when one answers a reader's real worry ("Just because it's unplanned
            # doesn't mean it will be more shocking"), and a contrast he keeps often sits in brackets as a pictured aside
            # ("severe overheating (not just regular sweating)"), so bracketed text is left alone. One is a candidate for the
            # read against his fixes; two in one paragraph of mine fail (para69 below; none of his 112 versions has two).
            nb = re.sub(r'\([^()]*\)', '', n)
            m69 = (re.search(r"\b(?:is|are|was|were|as|be|been)\b[^.?!;]{0,80}?\brather than\b", nb, re.I)
                   or re.search(r"\b(?:does not|doesn't|do not|don't|did not|didn't)\s+(?:mean|prove|imply)\b", nb, re.I)
                   or re.search(r"\b(?:isn't|is not|aren't|are not|wasn't|was not)\b[^.?!;]{1,60}?[,;:]\s*(?:it's|it is|they're|"
                                r"they are|that's|that is)\b", nb, re.I)
                   or re.search(r"\bnot (?:just |only |merely |simply )?(?!sure\b|yet\b)[^.?!;,]{1,40}?,?\s+but\s+(?:rather\s+|also\s+)?\w",
                                nb, re.I)
                   or re.search(r"\bbut not\b", nb, re.I))
            # O75 (Joel, 2026-11-19 00:52 UTC, his round-40 tries on the bad trips guide's chest pain evidence: "now i changed
            # the perfect past to simple past and it's again back to 100% "possibly ai assisted" instead of ai"; his check went
            # from AI Detected, 99.6% to AI Assisted, 50% with "had started" made "started", lesson bad-trips-2026-11-19a).
            # A past perfect in my sentence: the simple past says it, unless the order of two past events is the point.
            m75 = re.search(r"\bhad\s+(?:not\s+|never\s+|already\s+|just\s+)?(?:been|\w+(?:ed|en))\b", nb, re.I)
            if m75 and not re.search(r"\bhad\s+(?:seen|been through|hidden|ridden|written)\b", m75.group(0), re.I):
                flag('REVIEW', 'O75 a past perfect ("%s"; Joel 2026-11-19: "i changed the perfect past to simple past and it\'s again '
                     'back to 100%% "possibly ai assisted" instead of ai"): say it in the simple past, unless the order of two '
                     'past events is the point' % m75.group(0), s)
            if m69:
                para69.append(s)
                flag('REVIEW', 'O69 a correction or contrast frame ("%s"; Joel 2026-11-12: "you still use a lot of ai patterns like ... "x '
                     'but not y""): keep it only if it answers a worry the reader really has; otherwise say the thing itself, or its '
                     'likely cause, the way he does ("So if you see any of these patterns, call medics." for "a recognition aid '
                     'rather than a command to wait")' % m69.group(0).strip()[:40], s)
            for k, x, q in tri:
                # E186 (Joel, 2026-10-17 14:01 UTC: "we got that list of 3 going on again. how is that not detected?"): it was
                # detected, as a REVIEW, and a REVIEW doesn't block, so it went to Pangram and to him. In the single-paragraph
                # screens of 2026-10-14 to 10-17, 17% of the 221 with one list read Human, 29% of the 492 with none. Now a list
                # in my sentence is a FAIL, unless it ends on a casual catch-all, his move; a list inside a quote stays a REVIEW.
                # Rules audit 2026-11-28, card C22 (approved): "Keep each tell as yours (a list of three ...) ... No count fails a draft by
                # itself"; "for P3 it's a list of 3 that's why it's AI": the list goes to a reader, who cuts an item only where it overlaps or is vague.
                level = 'REVIEW'
                flag(level, 'E125 list of three' + (' inside a quote (someone else\'s words can keep theirs)' if q else '') +
                     ': an AI pattern in general (Joel 2026-10-03: "lists of 3 in general are an ai pattern"; 2026-10-07: "lists in general are overused by AI. try to avoid that unless it\'s really needed"). If the meaning doesn\'t need '
                     'all three, drop the one that matters least; if it does, split them into sentences, the way he fixed P1 ("Maybe it just '
                     'has something to say."), or give the items different shapes and end on a catch-all, the way he fixed Borrowed Adulthood P2 '
                     '("Other jobs can go to friends or community, outsource to the tools or pros, whatever works."). Joel, 01:06: "when there\'s no actual need for 3 items you can remove one of them"'
                     + '. A REVIEW (C22: "no count fails a draft by itself"); cut an item only where it overlaps another or is vague, and never something important to pass', x)
            mine_words += len(w)
            for r in TICS:
                if re.search(r, n, re.I): flag('FAIL', 'B11 tic', s)
            q11 = spans_next(B11_NOT_ITS.search(pair) or B11_POINT_IS.search(pair))
            if q11:
                flag('FAIL', 'B11 tic: "That\'s not X. It\'s Y." and its cousins across two sentences (owner_bans.txt, Joel\'s Claude tics; JOEL-FIXES-CATALOGUE "What he cuts" 2: "The point is not perfect measurement. The point is pattern recognition." became "You won\'t measure stuff perfectly, but this way you might start seeing some important patterns jump out."); say what it is', q11)
            for mg in GETS_TO.finditer(n):
                subj = gets_to_subject(n, mg)
                if subj == 'thing':
                    flag('FAIL', 'O1 owner ban: "doesn\'t get to decide" family with a subject that isn\'t a person (Joel 2026-09-28: "humans just rarely use [it] for non-humans"; 2026-10-07: "\'the weather doesn\'t get to decide\' for example, not \'your dad doesn\'t get to decide\'")', s)
                elif subj == 'unclear':
                    flag('REVIEW', 'O1 "gets to" with an unclear subject: a person can stay, a feeling, part, thought or thing can\'t (Joel 2026-10-07)', s)
                break
            # O2: "Fine," as a clause, "Fine." or "Sure." as a sentence of its own (owner_bans.txt), and "…, sure. But" across the
            # split (2026-10-11; the gate's prediction review: "sure. But"). The split had cut "Sure. But" and "Fine. They're…" apart.
            o2 = None
            if re.search(r"(^|[.!?]\s+)(Fine|Good|Great|Sure|Okay|OK|Fair enough)[,.!]\s", n) or re.fullmatch(r"(?:Fine|Good|Great|Sure|Okay|OK|Fair enough)[.!]+", n.strip()):
                o2 = s
            elif nxt is not None and re.search(r",\s*(?:sure|fine)[.!]$", n, re.I) and re.match(r"But\b", nxt):
                o2 = s + ' ' + ss[i + 1]
            if o2:
                flag('FAIL', 'O2 owner ban: "Fine," "Good," "Great," "Sure" as a clause or a sentence of its own, and "sure. But" (Joel 2026-09-28: "i told you to stop saying \'Fine, Good, Great\' as clauses before"; the gate\'s 2026-10-10 prediction review: "sure. But")', o2)
            # E139 (2026-10-07): SKILL.md's "Synthetic specificity and fake concreteness" rule was never loaded here (O11 to O13; main's O8 to O10 came first).
            if re.search(r"\b(Mon|Tues|Wednes|Thurs|Fri|Satur|Sun)days?\b", n):
                flag('FAIL', 'O11 owner ban: a weekday put in to sound concrete (Joel 2026-10-07: "AI is always saying Tuesday, on Tuesday, '
                     'or some specific day like this. on a regular Tuesday is the worst"; SKILL.md "Synthetic specificity"). Keep one only '
                     'when it is a real fact from the source and matters to the thought', s)
            if re.search(r"\b(ordinary|regular|boring|everyday|mundane)\b", n, re.I):
                flag('REVIEW', 'O12 "ordinary/regular/boring": overused by AI, not a sure tell (Joel 2026-10-07 03:24: "boring, regular etc are not '
                     'for sure AI tells, almost nothing is a for sure AI tell, but they are way overused by AI"); keep one that says something, judge published wording like new wording', s)
            # O43 (Joel, 2026-10-18 19:06, on Altered States Can Require Reparenting P2 and the guide's Borrow Hindsight line): hedges he
            # names as high-frequency AI tells. "professional assessment may be warranted in some situations" ("may in some situations is a
            # double hedge, and the language is more formal which doesn't quite match the informality of the article"); "it meant something
            # that ..." ("a subtle hedging (ai doesn't know what it meant, but it meant... something)"); "This is a fallible perspective to
            # borrow, not proof that ..." ("This is limited X, not over-scoped Y.... and especially "not proof that" is another high freq ai tell").
            if (re.search(r"\b(?:may|might|could)\b[^.!?]{0,60}\bin (?:some|certain|many) (?:situations|cases|circumstances)\b", n, re.I)
                    or re.search(r"\b(?:is|are|be|seems?)\s+warranted\b", n, re.I)):
                flag('REVIEW', 'O43 a double or formal hedge ("professional assessment may be warranted in some situations"; Joel 2026-10-18: '
                     '"may in some situations is a double hedge, and the language is more formal"): one hedge, in plain words, as his "it\'d make '
                     'sense to get a professional to weigh in for some situations"', s)
            if re.search(r"\bit meant something\b", n, re.I):
                # Rules audit 2026-11-28, card C11 (approved): a phrase he called "high freq AI" is reported for a reader to judge, never failed.
                flag('REVIEW', 'O43 "it meant something" (Joel 2026-10-18: "high freq AI phrasing which is like a subtle hedging (ai doesn\'t know '
                     'what it meant, but it meant... something)"): say what it meant, as his "I really appreciate that my parents took it seriously '
                     'without catastrophizing."', s)
            # Joel, 2026-10-24 19:52 UTC, cutting "Presence of one of these alone isn't proof of abuse, but" from the community
            # article (64.23): "i think this is another high freq AI pattern to be aware of: "isn't proof of/doesn't prove"". The
            # contracted "isn't proof of" had only reached REVIEW, and "doesn't prove" nothing (E259).
            # Rules audit 2026-11-28, card C11 (approved): "i think this is another high freq AI pattern to be aware of" is a word to
            # judge, not a failure: "isn't proof of", "doesn't prove" and "it's not proof" are REVIEW now (they failed before).
            if (re.search(r"\bnot proof (?:that|of)\b", n, re.I)
                    or re.search(r"\b(?:isn't|aren't|wasn't|weren't)\s+(?:\w+\s+)?proof (?:that|of)\b", n, re.I)):
                flag('REVIEW', 'O43 "not proof that" (Joel 2026-10-18: "This is limited X, not over-scoped Y.... and especially "not proof that" is '
                     'another high freq ai tell"; 2026-10-24: "isn\'t proof of/doesn\'t prove"): say what the thing is', s)
            elif re.search(r"\b(?:doesn't|does not|don't|do not|didn't|did not)\s+(?:\w+\s+)?prove\b", n, re.I):
                flag('REVIEW', 'O43 "doesn\'t prove" (Joel 2026-10-24: "another high freq AI pattern to be aware of: "isn\'t proof of/doesn\'t '
                     'prove""): say what it does show, or cut it', s)
            elif re.search(r"\b(?:isn't|aren't|is not|are not)\s+proof\b", n, re.I):
                flag('REVIEW', 'O43 "isn\'t proof" (Joel 2026-10-18 named "not proof that" a high-frequency AI tell): say what it is instead', s)
            # Joel, 2026-10-30 14:35 UTC, on the hypnosis guide's no-trance steps ("without interpreting it as proof"): ""proof"..
            # "it's not proof" "that doesn't prove" ... high freq AI". "it's not proof" fails with "doesn't prove"; any other "proof"
            # or "prove" in my sentence is a REVIEW: say what it shows, or what to do with it.
            if re.search(r"\b(?:it's|that's|this is|it is|that is|this isn't|it isn't|that isn't)\s+(?:not\s+)?(?:\w+\s+)?proof\b(?!\s+(?:that|of))", n, re.I) \
                    and re.search(r"\bnot\b|n't\b", n[:n.lower().find('proof')], re.I):
                flag('REVIEW', 'O43 "it\'s not proof" (Joel 2026-10-30: ""proof".. "it\'s not proof" "that doesn\'t prove" ... high freq AI"): say what '
                     'it is, or what to do with it', s)
            elif re.search(r"\b(?:as|secret|any|no|real)\s+proof\b|\bproof\s+(?:that|of)\b|\bproves?\b|\bproving\b", n, re.I) \
                    and not re.search(r"\bnot proof (?:that|of)\b|\b(?:doesn't|does not|don't|do not|didn't|did not)\s+(?:\w+\s+)?prove\b", n, re.I):
                flag('REVIEW', 'O43 "proof"/"prove" (Joel 2026-10-30: ""proof".. "it\'s not proof" "that doesn\'t prove" ... high freq AI"): say what '
                     'it shows instead, unless proving is the subject', s)
            # O46 (Joel, 2026-10-30 14:35 UTC, on the same steps' "do one small thing based on it" and "ask one clear question": "AI
            # overuses "one" where humans often say "an" or "a". add that to the list of high freq tells. especially "one small
            # thing""). "one small thing/step" fails; "one" before a describing word and a noun, where "a" or "an" would do, is a
            # REVIEW: it stays when the count is the point ("one metaphor, not six").
            if re.search(r"\bone (?:small|little|tiny|simple) (?:thing|step|action|act|move|change|task)s?\b", n, re.I):
                # Rules audit 2026-11-28, card C11 (approved): "one" plus a noun is "high freq" and goes to a reader; "one ordinary" below still fails.
                flag('REVIEW', 'O46 "one small thing" (Joel 2026-10-30: "AI overuses "one" where humans often say "an" or "a" ... especially "one '
                     'small thing""): "a small thing", or say the thing', s)
            # O46 also (Joel, 2026-11-03 18:59 UTC, on the bad trips guide's "Do one ordinary task you can clearly finish": "we gotta
            # remove "one ordinary" anywhere lol so ai"): "one ordinary" fails, with a word between them too ("one boring ordinary task").
            elif re.search(r"\bone (?:[a-z]+ )?ordinary\b", n, re.I):
                flag('FAIL', 'O46 "one ordinary" (Joel 2026-11-03: "we gotta remove "one ordinary" anywhere lol so ai"): say the task or the '
                     'thing itself', s)
            elif re.search(r"(?<!\bat )(?<!\bno )(?<!\bonly )(?<!\bjust )\bone (?:small|little|tiny|simple|clear|single|quick|short|concrete|"
                           r"specific|fitting|real|honest|gentle|good|true|steady|careful|brief|plain|direct) (?!of\b|or\b|at a time\b)[a-z]+",
                           n, re.I):
                flag('REVIEW', 'O46 "one" where "a" or "an" would do (Joel 2026-10-30: "AI overuses "one" where humans often say "an" or "a""): '
                     'keep "one" only when the count is the point', s)
            # O46 again (Joel, 2026-11-07 15:38 UTC, on the bad trips guide's "one intense night", after "an intense night" moved
            # that window from AI High to AI Medium: "i told you "one" is high freq ai"): "one" before any word and a noun is a
            # REVIEW, not only before the describing words above ("one intense night", "one grounded person"). It stays when the
            # count is the point ("one hand on the heart and the other on the belly", "one or two things").
            elif re.search(r"(?<!\bat )(?<!\bno )(?<!\bonly )(?<!\bjust )(?<!\bthe )(?<!\bthis )(?<!\bthat )(?<!\bevery )(?<!\bany )"
                           r"\bone (?!of\b|or\b|another\b|more\b|by\b|at\b|to\b|day\b|way\b|time\b|side\b|hand\b|thing\b|who\b|that\b)"
                           r"[a-z]+ (?!of\b|or\b|and\b|on\b|in\b|at\b|to\b|for\b|with\b|from\b|by\b|the\b|a\b|an\b|is\b|was\b|that\b|"
                           r"who\b|which\b|can\b|will\b|would\b|should\b|could\b|may\b|might\b)[a-z]{3,}", n, re.I):
                flag('REVIEW', 'O46 "one" where "a" or "an" would do (Joel 2026-11-07: "i told you "one" is high freq ai"; "one intense '
                     'night" to "an intense night" took that window from AI High to Medium): "a" or "an", unless the count is the point', s)
            # X1 (Joel, 2026-11-03 18:59 UTC, on the bad trips guide's "“I saw it” does not create a duty to act. “It felt cosmic” does not
            # make obedience wise.": "let's make sure "X does not Y" is changed in general that's super ai, humans don't use that so much").
            # A statement that a thing does not, is not or cannot do something (not an instruction, not about a person) is a candidate a
            # reader judges: said as what to do, or as what is so, it usually reads human.
            mx = re.search(r"(?:^|[.;:!?]\s+|[\u201c\u201d\"]\s*)(?!(?:I|you|we|he|she|they|people|somebody|someone|nobody|everyone|"
                           r"anyone|it|this|that|there)\b)([A-Z\u201c\"][^.;:!?]{0,60}?)\s+(?:does not|doesn't|do not|don't|is not|isn't|"
                           r"are not|aren't|cannot|can't|will not|won't)\s+(?!have to\b|need to\b)[a-z]+", n)
            if mx and not re.match(r"\s*(?:don't|do not|never|please)\b", n, re.I):
                # Rules audit 2026-11-28, card C11 (approved): changed by default, kept where it is the clearest way to say it.
                flag('REVIEW', 'X1 "X does not Y" (Joel 2026-11-03: "let\'s make sure "X does not Y" is changed in general that\'s super ai, '
                     'humans don\'t use that so much"): change it by default (Joel: "super ai"), keep it only where it is the clearest way to say it; '
                     'say what to do, or what is so', s)
            # O47 (Joel, 2026-10-30 14:35 UTC, on "so no answer can secretly mean "deeper"": ""secretly/silently" is an AI tell btw,
            # AI always using those words"). Like "quietly" (O42), they fail in my text, unless "silently" says how something is
            # said or read ("read it silently").
            for mq in re.finditer(r"\b(?:secretly|silently)\b", n, re.I):
                before = words(n[:mq.start()])[-3:]
                if mq.group(0).lower() == 'silently' and any(re.fullmatch(r"(?:read|reads|reading|say|says|saying|count|counting|"
                                                                          r"repeat|repeating|speak|speaking|mouth|recite)", x, re.I)
                                                              for x in before):
                    continue
                flag('FAIL', 'O47 "%s" (Joel 2026-10-30: ""secretly/silently" is an AI tell btw, AI always using those words"): say what '
                     'actually happens, or take it out' % mq.group(0).lower(), s)
                break
            # O48 (Joel, 2026-10-30 14:35 UTC: "passive voice overuse also high freq AI"): counted per paragraph, below.
            passives += len(PASSIVE.findall(n))
            # O49 (Joel, 2026-11-02, on E-406: ""what's the next small thing" have you noticed that Ai says this like 1 trazillion
            # times, any chance it gets, it wants the next small thing? ... you literally said "one next step" right before "the
            # next small thing""; his fix took both out). A step that is named ("the next step is to eat") isn't matched.
            if re.search(r"\bnext (?:small|little|tiny) (?:thing|step)s?\b|\bsmall next steps?\b|\bone next step\b", n, re.I):
                flag('FAIL', 'O49 "the next small thing" or "one next step" (Joel 2026-11-02: "Ai says this like 1 trazillion times, '
                     'any chance it gets"): say the step itself', s)
            # O50 (Joel, 2026-11-02, on W-685: ""still matters" is another ai tell").
            if re.search(r"\bstill (?:matters|matter)\b", n, re.I):
                flag('FAIL', 'O50 "still matters" (Joel 2026-11-02: ""still matters" is another ai tell"): say what it changes, or '
                     'take it out', s)
            # O51 (Joel, 2026-11-02, on E-368: ""do the normal thing" "normal" ordinary, "the thing" "do the thing"...  Ai is always
            # saying this portable stuff that could go anywhere"; his tries on W-164: "do whatever helps you come back to yourself a
            # bit" became "do whatever makes you feel adult", and the paragraph went from AI Detected to Human Written).
            if re.search(r"\bdo (?:the|that|this) (?:normal |ordinary |next |real )?thing\b|\bthe (?:normal|ordinary) thing\b|"
                         r"\bcome back to yourself\b", n, re.I):
                flag('FAIL', 'O51 a portable phrase ("do the normal thing", "do the thing", "come back to yourself"; Joel 2026-11-02: '
                     '"Ai is always saying this portable stuff that could go anywhere"): name what to do', s)
            # O52 (Joel, 2026-11-02, on E-406: "and then a listicle. how could you not see all this?"; his fix asked each item as
            # its own question and read Human (High)): a question made of a run of things ("A task, a boundary, a meal, some
            # rest, a repair, a conversation?").
            if n.rstrip().endswith('?') and NOUN_RUN.search(n):
                flag('FAIL', 'O52 a list of things asked as one question (Joel 2026-11-02: "and then a listicle"): ask each as its '
                     'own question, the way he fixed it ("Is there a task I\'m ignoring? Or a boundary I need to set?")', s)
            # O53 to O60 (Joel's Pangram history, read 2026-11-02 at his invitation, 18:16 UTC: "i signed back into one of my
            # pangrams if you want to learn from that history"): phrases he cut from texts that read AI, after which they read Human
            # Written (articles/inner-signal/humanize/fix-20261102/joel-pangram/history/HISTORY-LEARNING.md). None of them is in
            # his original guide or his inner child guide; "can feel like" without "a lot" is, so O58 needs "a lot".
            for rid, rx, what, fix in HISTORY_CUTS:
                if re.search(rx, n, re.I):
                    # Rules audit 2026-11-28, card C23 (approved): "Drop or demote the entries with no words of yours and no result behind them": a REVIEW, not a failure.
                    flag('REVIEW', '%s %s (cut from his texts in his Pangram history; none of his words names it, so a reader judges it): %s' % (rid, what, fix), s)
            # O61 (gate E335, his three examples of 2026-11-03): a dose as a label and its spec ("Trial: UMP 150–300 mg in the
            # morning with food for 3–7 days."), which read AI in his post and in my round 1 however it was worded; he said it
            # as an instruction with a verb ("Do a trial with 150-300mg Uridine, in the morning with food") and it passed.
            if DOSE_SPEC.search(n):
                flag('FAIL', 'O61 a dose as a label and its spec ("Trial: UMP 150–300 mg …"; E335): say it as an instruction with '
                     'a verb, the way he did ("Do a trial with 150-300mg Uridine, in the morning with food")', s)
            # O62 and O63 (gate E337 (gut); Joel, 2026-11-03 22:02 UTC: "yes make that swapping standard"): read in the sentence as
            # written (s), since every other rule reads the straightened copy (n). typography_swap.py makes both swaps.
            if re.search('[\u2018\u2019\u201c\u201d]', s):
                flag('FAIL', 'O62 a curly quote mark (E337 (gut)): straighten it, with tools/humanization/typography_swap.py', s)
            if '\u2014' in s:
                flag('FAIL', 'O63 an em dash (E337 (gut), E353 (Inner Child)): his two hyphens, "--", with tools/humanization/typography_swap.py', s)
            # O64: a negation and its contrast in two sentences ("You can't tell X. It does suggest Y."; gate E352)
            # an instruction ("Don't start it on the same day. It is a separate variable.") is no negated statement, and a contrast
            # said with "though" in the next sentence is his own move ("Uridine isn't for everyone with depression. It could be
            # helpful, though, for folks that show ...", his "Who this is for", Human (High))
            q64 = None if re.match(r"\W*(?:don't|do not|never|please)\b", n, re.I) or \
                (nxt and re.search(r"^(?:\W*\w+){0,8}?[,\s]+though\b", nxt, re.I)) else spans_next(O64_SPLIT_BUT.search(pair))
            if q64:
                flag('FAIL', 'O64 a negation, then its contrast as a new sentence ("You can\'t tell X. It does suggest Y."; Joel '
                     '2026-11-04: "Ai says stuff like \"It doesn\'t X. [But is implied] ...\""): join them with ", but", the way '
                     'he did', q64)
            # O65 (E357; Joel, 2026-11-04 18:09 UTC: "give the reader payoff sooner so they understand why they should read ...
            # we have to read all the way to the end of the sentence before we understand why we were reading the sentence"):
            # a long opening "If ..." clause before the point; his version says the advice first, then who it's for
            m65 = re.match(r"\W*(?:If|When|Whenever|Since|Because|Although|Though|While|Unless|Until|Once)\b(.*?),\s+"
                           r"(?:you|it|this|that|they|we|he|she|I|there|your)\b", n)
            if m65 and len(m65.group(1).split()) >= 10:
                flag('REVIEW', 'O65 the point waits for the end of the sentence (Joel 2026-11-04: "give the reader payoff sooner so '
                     'they understand why they should read"): say the advice or the point first, then who it is for and why, '
                     'the way he did ("I\'d avoid casually experimenting with 5-HTP if you\'re agitated or manic, as ...")', s)
            # O66 (E357; Joel, 2026-11-04 18:09 UTC: "Ai is always saying stuff "MATTERS" ... very high freq AI word"); O22 has
            # "matters to me" and O50 "still matters"
            if re.search(r"\bmatters\b(?! to me| for me)", n, re.I) and not re.search(r"\b(?:still|what) matters\b", n, re.I):
                flag('REVIEW', 'O66 "matters" (Joel 2026-11-04: "super extremely portable, can mean almost anything ... don\'t use it '
                     'if a more specific word would give more sense"): say what it does', s)
            # O77 (Joel, 2026-11-23 17:27 UTC: "honestly is a high freq ai word i think you already should know that. so if
            # another word fits we can use that"; lesson romance-2026-11-23f). In the romance blind test, "can we sit down and
            # honestly rethink what we agreed to?" read 67% AI and the same paragraph with his word, "compassionately", 0%.
            # Overused, not banned (Joel, 2026-11-23 19:36 UTC: "you can't just switch honestly for compassionately always
            # that's working sometimes, but like authentically, genuinely, those are more real synonyms, and honestly is also ok
            # sometimes just it's overused"; lesson romance-2026-11-23g).
            if re.search(r"\bhonestly\b", n, re.I):
                # Rules audit 2026-11-28, card C11 (approved): "the only one nearby" was not his; his own use is never changed unasked.
                flag('REVIEW', 'O77 "honestly" (Joel 2026-11-23: "honestly is also ok sometimes just it\'s overused"): keep it '
                     'where it is the exact word; otherwise a real synonym ("genuinely", '
                     '"authentically") or the word for what the sentence means ("compassionately" fit one sentence of his, '
                     'not every one)', s)
            # O79 (lesson neuro-2026-11-06f; Joel, 2026-11-06: "I know AI hates using digits and always goes for the spell out
            # version, altho that's also a cheap fix, so we shouldn't rely on that unless other tells aren't there"; and
            # 2026-11-27 22:59 UTC, card W-SW23: "you forgot not to spell out twenty i think that's also a repo rule, ai is
            # always spelling numbers out"; lesson neuro-2026-11-27v). The 06f lesson had no check, so the post's "twenty times
            # a day" stayed through six tries of the pair. A count spelled out in a sentence of mine, outside quotes, where he
            # writes the digit ("20 times a day", his "4" for "four"). REVIEW: a cheap fix, which on 2026-11-27 left his pair's
            # Medium window as it was ("but that didn't help"), so it comes after the order, the links and what a reader could
            # take two ways, never instead of them.
            for m79 in COUNT_WORD.finditer(without_quotes(n)):
                flag('REVIEW', 'O79 "%s %s" spelled out (Joel 2026-11-27: "ai is always spelling numbers out"): the digit, '
                     'as he writes it ("20 times a day"), once the order, the links and the two-way words are right '
                     '(lesson neuro-2026-11-06f: "a cheap fix")' % (m79.group(1), m79.group(2)), s)
                break
            # O80 (Rules audit 2026-11-28, card C11, his note: "what i meant is, i often find AI using "one" where a human would use
            # "a" so if it sounds better to use "a" than "one" do that. "one time is too many" would still be "one time is too many"
            # of course."). "one" before a singular noun in a sentence of mine, outside quotes: a REVIEW, "a" if it reads better.
            # Not after "the", "this", "that", "no", "any", "every", "each", "which", "only", "just", "at least", "more than"; not
            # before "of", "or", "another", "more", "by", "at a time", "thing at a time", "time" or "times".
            unq80 = without_quotes(n)
            for m80 in re.finditer(r"\bone\s+([a-z]+)\b", unq80, re.I):
                w80 = m80.group(1).lower()
                if O80_BEFORE.search(unq80[:m80.start()]) or w80 in O80_NEXT_SKIP or len(w80) < 3 \
                        or (w80.endswith('s') and not w80.endswith(('ss', 'us', 'is'))) \
                        or (w80 == 'thing' and re.match(r"thing at a time\b", unq80[m80.start() + 3:].strip(), re.I)):
                    continue
                flag('REVIEW', 'O80 "one" where a person writes "a" (Joel 2026-11-28, rules audit card C11: "i often find AI using "one" where a human would use "a" so if it sounds better to use "a" than "one" do that. "one time is too many" would still be "one time is too many" of course."): use "a" if it reads better; "one time is too many" stays', s)
                break
            # O81 (Rules audit 2026-11-28, card C14, his note: "and btw "for the thing" is an ai tell"): "for the thing" and "the thing
            # for", outside quotes, in a sentence of mine: a REVIEW, say what the thing is.
            if re.search(r"\bfor the thing\b|\bthe thing for\b", without_quotes(n), re.I):
                flag('REVIEW', 'O81 "for the thing" (Joel 2026-11-28, rules audit card C14: "and btw "for the thing" is an ai tell"): say what the thing is', s)
            # O82 (rule R-emphasis-only-where-called-for; Joel, 2026-11-28 15:23 UTC: "btw"straight into" is a high freq ai tell,
            # sounds often like you're trying to sound human but straight into is emphatic, don't overuse emphasis to sound more
            # human unless the context calls for more emphasis"): "straight into", outside quotes, in a sentence of mine: a
            # REVIEW, keep it only where the context calls for that emphasis.
            if re.search(r"\bstraight into\b", without_quotes(n), re.I):
                flag('REVIEW', 'O82 "straight into" (Joel 2026-11-28: "straight into is emphatic, don\'t overuse emphasis to sound more human unless the context calls for more emphasis. it\'s not synonymous with "converted into""): keep it only where the context calls for emphasis; otherwise the accurate word', s)
            # O84 (rule R-connect, way 47 of his_fixes_brief.md; lesson neuro-2026-12-06g; Joel, 2026-12-06 22:58 UTC, after
            # fixing the potassium science paragraph himself: "i keep fixing this kind of thing over and over"): a claim with
            # its study tucked behind "since ...", "as supplements did for ..." or "at least among ...", the citation trailing.
            # His fix said each study as the evidence ("as evidenced by one diet trial that showed", "as shown in the ... study
            # that followed", "That was shown by ..., in a study of"), and in minimal pairs every such sentence had to change:
            # one alone never lifted the paragraph (articles/neuro-de-armoring/humanize/fix-20261108/x1206g/RESULTS.md). A
            # REVIEW, and a pointer only: a fresh writer that made all the moves in its own polished words read AI 100%.
            if CITE_END.search(n) and STUDY_TUCKED.search(without_quotes(n)) and not EVIDENCE_SAID.search(n):
                flag('REVIEW', 'O84 the study is tucked behind a connective, its citation trailing (Joel 2026-12-06, his potassium '
                     'fix: "i keep fixing this kind of thing over and over"): say the study as the evidence ("as evidenced by '
                     'one diet trial that showed ...", "That was shown by ..., in a study of ..."), and do it in every '
                     'claim-and-study sentence of the paragraph, not one', s)
            # O85 (rule R-connect, way 49 of his_fixes_brief.md; lesson neuro-2026-12-07a; Joel, 2026-12-07 17:24 UTC, "83
            # fixed" with his DMSO paragraph): a claim joined to its study by a colon or a "where" clause. In minimal pairs
            # his "We know from rat studies that" alone, in place of my claim line and colon, lifted my rat sentences from
            # Human Low to High (articles/neuro-de-armoring/humanize/fix-20261108/x1207d/RESULTS.md); a "where" clause read
            # AI each of the three times I tried it (d3, d11, d15). A REVIEW: say the link in words.
            if STUDY_PUNCT.search(without_quotes(n)) and not EVIDENCE_SAID.search(n):
                flag('REVIEW', 'O85 the claim is tied to its study by a colon or a "where" clause (Joel 2026-12-07, his DMSO '
                     'fix: "We know from rat studies that at a concentration of 0.5 to 1.5%, DMSO quickly turned down ..."): '
                     'say the link in words, "We know from ... that", "as shown in ...", "That was shown by ..."', s)
            # O83 (rules R-connect and R-payoff-first; Joel, 2026-11-28: "one classic fail eexample you keep making for some
            # reason is a sentence that begins, "In one trial on.." like out of nowhere"; Joel, 2026-12-06 20:55 UTC, on card
            # W-P73, refusing the card: "look at what you have there. "In a review..." where is that coming from? no
            # introduction? why should i read? i'm done"): a sentence of mine that opens on a study ("In a review of 16
            # children with leukemia whose ...", "In rat brain cells, ...", "When 9 healthy people took ...") makes the reader
            # hold the study before they know what it shows or why it is here. A REVIEW: the sentence before must already
            # say what this study shows for this reader, or the sentence says it first. On a card that asks for his help
            # (suggestion_review.py, type "teach") it is a refusal until the card's "connect_ok" names the tie.
            if STUDY_OPEN.match(without_quotes(n)):
                flag('REVIEW', 'O83 a study opens the sentence (Joel 2026-11-28: "a sentence that begins, \\"In one trial on..\\" '
                     'like out of nowhere"; 2026-12-06: "\\"In a review...\\" where is that coming from? no introduction? why '
                     'should i read?"): say first what it shows for this reader and how it follows from the sentence before, '
                     'then the study, the way he did ("we use \\"System Reformats\\" ... which help new neurons ... grow and '
                     'regenerate. Iboga raised GDNF ... in rats")', s)
            # O67 (E357; Joel, 2026-11-04 18:09 UTC, on the 5-HTP trial: "removed spaces before "mg" and that helped a bit ...
            # don't think i've seen humans put spaces there")
            if re.search(r"(?<![\w.])\d+(?:[.,]\d+)?(?:\s*[\u2013-]\s*\d+(?:[.,]\d+)?)?\s+(?:mg|mcg)\b", s):
                flag('REVIEW', 'O67 a space before "mg" (Joel 2026-11-04: "don\'t think i\'ve seen humans put spaces there"): '
                     '"50mg", the way he writes it', s)
            # O68 (E360; Joel, 2026-11-04 22:14 UTC, on the bad trips guide's CBD paragraph: "don't ever say "In one study..." you
            # need to INTRODUCE so that people understand WHY they are reading this stuff"): a sentence that opens on the study
            # itself ("In a 12-week trial, ...", "In one study of ...", "A 2025 study found ...") before the reader knows what
            # question it answers. His version said what was in question first ("And topical CBD hasn't been well-studied.")
            # and then brought the trial in as the answer ("There was a short 12-week trial done, where ...").
            if re.match(r"\W*(?:In|From)\s+(?:a|an|one|the|this|that|another|two|three|several)\s+(?:[\w,-]+\s+){0,6}?"
                        r"(?:study|studies|trial|trials|review|meta-analysis|analysis|experiment|survey|cohort)\b", n, re.I) or \
                    re.match(r"\W*(?:A|An|One|Another)\s+(?:[\w,-]+\s+){0,5}?(?:study|trial|review|meta-analysis)\s+"
                             r"(?:found|showed|shows|reported|suggests|suggested)\b", n, re.I):
                flag('REVIEW', 'O68 a study opened bare ("In one study ...": Joel 2026-11-04: "you need to INTRODUCE so that people '
                     'understand WHY they are reading this stuff"): first say what is in question for the reader, then bring the '
                     'study in as the answer, the way he did ("And topical CBD hasn\'t been well-studied. There was a short '
                     '12-week trial done, where ...")', s)
            # O44 (Joel, 2026-10-21 17:56, on the hypnosis guide's return steps, where "one honest action" among what you go back to
            # had read AI in every wording of his: "especially "ONE HONEST ACTION" sounds super ai. i never heard a real person say
            # that in my life.").
            if re.search(r"\bone (?:small |simple )?honest (?:action|step|act|move|thing)s?\b", n, re.I):
                flag('FAIL', 'O44 "one honest action" (Joel 2026-10-21 17:56: "sounds super ai. i never heard a real person say that in my '
                     'life"): say the action itself, or leave it to the reader', s)
            # O45 (Joel, 2026-10-23 17:53 UTC, on my 95.6 pick "A doctor or a shelter is outside help, and reparenting doesn't
            # replace it.": "this is the example of just stuff that would never be in something a human wrote, that's what we need to
            # pluck out of the whole guide, all the extra extra ridiculous safety language which gets repeated everywhere"; 21:52 UTC,
            # with all 26 cuts of the sweep: "let's never make those mistakes again pls"; E250 (Inner Child)). The "doesn't replace"
            # shape and the trigger warning fail; the other safety, disclaimer and reassurance lines are candidates, and a reader
            # judges each: it stays only if it changes what the reader does right here, isn't a sometimes-true point said as a rule,
            # and the article doesn't already say it (articles/inner-child-therapy/experiments/t102-safety/SAFETY-CUTS.md).
            O45_MSG = ('O45 %s (Joel 2026-10-23: "all the extra extra ridiculous safety language which gets repeated everywhere"; '
                       '"let\'s never make those mistakes again pls"; E250 (Inner Child)): it stays only if it changes what the reader does '
                       'right here, isn\'t a sometimes-true point said as a rule, and the article doesn\'t already say it')
            if (re.search(r"\b(?:doesn't|does not|don't|do not|won't|will not|can't|cannot)\s+(?:replace|stand in for|substitute for|take the place of)\b", n, re.I)
                    or re.search(r"\b(?:isn't|is not|aren't|are not)\s+an?\s+(?:substitute|replacement)\s+for\b", n, re.I)):
                flag('FAIL', O45_MSG % 'a "doesn\'t replace" safety line (his 95.6 example)', s)
            elif re.search(r"\btrigger(?:ing)? word\b|\bcan be (?:a )?trigger(?:ing)?\b", n, re.I):
                flag('FAIL', O45_MSG % 'a trigger warning', s)
            elif (re.search(r"\bif (?:nobody|no one)(?:'s| is) in danger\b|\bif (?:you're|you are|anyone is|someone is) in (?:real )?danger\b", n, re.I)
                    or re.search(r"\b(?:get|keep|make) (?:yourself |anyone |everyone |them )?safe first\b", n, re.I)
                    or re.search(r"\bcan't tell (?:whether|if) (?:you're|you are|that's you|it's you)\b", n, re.I)
                    or re.search(r"\b(?:professional|outside) (?:help|support)\b|\bmedical warning sign\b|\ba doctor should look at\b|\bget checked\b", n, re.I)
                    or re.search(r"\b(?:see|ask|call|talk to) (?:a |your )?(?:doctor|professional|therapist|specialist)\b", n, re.I)):
                flag('REVIEW', O45_MSG % 'a safety line', s)
            elif (re.fullmatch(r"\s*(?:that's|it's) (?:ok|okay|fine)(?:,? too)?[.!]\s*", n, re.I)
                    or re.search(r"\bit doesn't mean (?:failure|you failed|you're failing)\b", n, re.I)
                    or re.search(r"\bdon't have to believe\b|\(that part is optional\)", n, re.I)):
                flag('REVIEW', O45_MSG % 'a reflexive reassurance or disclaimer', s)
            # O42 (Joel, 2026-10-17 13:11, community section 16's opening, on the published "while somebody else quietly pays the tax
            # bill": "remove "quietly" that's an ai tell at the end"). O12 had flagged it as a REVIEW, and a REVIEW on published wording
            # was never answered, so it stayed; the third time he named the word (2026-10-10: "using quietly all the time like that is
            # a huge AI tell"). In my text it fails, unless it says how a sound or a movement was made ("spoke quietly", "left quietly").
            for mq in re.finditer(r"\bquietly\b", n, re.I):
                before = words(n[:mq.start()])[-3:]
                if not any(re.fullmatch(QUIET_LITERAL, w, re.I) for w in before):
                    flag('FAIL', 'O42 "quietly" as understatement (Joel 2026-10-17 13:11: "remove "quietly" that\'s an ai tell"; 2026-10-10: '
                         '"using quietly all the time like that is a huge AI tell"): take it out, published wording included; it stays '
                         'only for how a sound or a movement was made', s)
                    break
            # O41 (Joel, 2026-10-17 13:11, on section 16's published "Do those three things before you spend serious time or money
            # looking for land": "i felt like "do those three things" also sounded ai bc instruction manual + ai always doing three
            # things"). A count that points back at the text's own advice. A count that names a model's parts ("the 4 parts") is
            # content, and isn't matched.
            if COUNT_BACK.search(n):
                flag('FAIL', 'O41 a count pointing back at the advice ("Do those three things", Joel 2026-10-17 13:11: "instruction manual + '
                     'ai always doing three things"): say the thing itself, as his "Look before you leap."', s)
            # O20 (Joel 2026-10-10 12:22): "I want / I don't want" as the opener of a stance. SKILL.md has the rule; his 2026-10-02 exception for the
            # community article (his own wish to live in one) stands, "but there's just too much of this". A list fits: the opener is a fixed form.
            # "I'd like" (2026-10-11): the branch was "I 'd like", with a space no one types, so it never matched.
            if re.search(r"(^|[.!?]\s+)I(?: (?:don't |do not )?(?:want|wish|would like)|'d like)\b", n):
                flag('REVIEW', 'O20 "I want / I don\'t want" opening a stance (SKILL.md; Joel 2026-10-10: "i want/don\'t want which is in the tells list ... you can use i want sometimes when it makes real sense because i actually do want to find a commune to live in, but there\'s just too much of this"): keep it only where his own wish is the subject, else state the judgment', s)
            # O21 (Joel 2026-10-10 12:22, on "I don't want one super-commune with a nicer logo": "an AI-tell quip"). Stock comparison quips only;
            # whether some other line is a quip is a reader's call, not this list's.
            if re.search(r"\bwith (a |an )?(nicer|better|fancier|shinier|prettier|new) (logo|name|label|branding|font|website|mission statement)\b|\bwith extra steps\b", n, re.I):
                flag('REVIEW', 'O21 a stock comparison quip ("X with a nicer logo", "X with extra steps"; Joel 2026-10-10: "an AI-tell quip"): say what it claims plainly, or cut it if the point is carried elsewhere', s)
            if re.search(r"\b\d+\s*(%|percent)|\b(one|two|three|four|five|ten|twenty|fifty)\s+percent\b|\bo['’]clock\b|\b\d{1,2}(:\d\d)?\s?(am|pm)\b|"
                         r"\bby (lunch|dinner|noon|bedtime|lunchtime)\b|\b(a|one|this|that) (morning|afternoon|evening) of\b", n, re.I):
                flag('REVIEW', 'O13 a made-up number or clock time (Joel 2026-10-07, on "five percent is enough": "AI wants to put concrete '
                     'numbers on stuff all the time, then people are wondering how much is 5%?"; SKILL.md: no invented clock-time details)', s)
            if re.search(r"\b(my first (guess|thought|instinct|reaction)|I'd probably want to|I'd be tempted to|my instinct would be)\b", n, re.I):
                flag('REVIEW', 'E138 the writer\'s own impulse: check the next sentence doesn\'t take it back (Joel 2026-10-07, on "I\'d probably '
                     'want to fix it by saying sweeter and sweeter things, which won\'t work": "this part is contradictory"; his fix gave '
                     'the move to "some people")', s)
            ag = abstract_agents(n)  # None without the parser: then the word list decides
            if (ag if ag is not None else re.search(ABSTRACT_AGENT, n, re.I)):
                flag('REVIEW', 'O6 a candidate, to judge, not a finding: a feeling or idea doing what a person does. A neat, quotable line is the tell ("Grief doesn\'t keep a schedule"); a phrase people say all the time is not (Joel 2026-10-07 23:50: "Modern life trains us" is "so common it\'s almost cliche, it\'s not a witty AI quip"). Judge each with abstract_agents_prompt.py or by his ratings; fix only a quip, giving the action to a person with as few words changed as possible', s)
            if re.search(ENOUGH_PAIR, n, re.I):
                flag('REVIEW', 'O7 polished "X enough to… Y enough to…" pair (Joel 2026-10-02: "devoted enough to practice them and secure enough to disagree" "looks super highly polished")', s)
            if re.search(SMUGGLE_FIG, n, re.I):
                flag('FAIL', 'O8 owner ban: smuggling talk (Joel 2026-10-03: "ai is always saying something like \'not smuggle in\' or something about smuggling in"; 2026-10-07: "should be fully banned"); say the plain reason, as his "My reasons are given in those articles, respectively, since they need more space."', s)
            elif re.search(SMUGGLE, n, re.I):
                flag('REVIEW', 'O8 "smuggle": literal smuggling can stay; the figurative kind is an owner ban (Joel 2026-10-03)', s)
            if i == 0 and POINTER_FAIL.match(n.strip()):
                flag('FAIL', 'O10 an opener that points at nothing (Joel 2026-10-06: "\'Key here\' can\'t be how you open a section. that\'s referring to something. Key where? what?"): start with the claim itself, as his "Most of the writing on communities hasn\'t caught up with psychedelics."', s)
            m9 = NOT_TAIL.match(n.strip())
            if m9 and len(words(m9.group('head'))) >= 4:
                # Rules audit 2026-11-28, card C11 (approved): "there's also the Not X, but Y. pattern with AI, so we shouldn't overuse that either, but sometimes it is the most clear and natural way to phrase it": a "not Y" tail is read by a reader now, not failed.
                flag('REVIEW', 'O9 a "not Y" tail on a finished claim (Joel 2026-10-03: "it always wants to add a \'not Y\' part"; 2026-10-17, E190: "that pollished ai quip pattern where it\'s like "that\'s X, not Y""): say the claim plainly, or say both sides, as his "it gets called harm, even if it was also a learning experience"; keep it where it is the clearest way to say it (C11)', s)
            if NOT_BUT_STILL.search(n):
                flag('REVIEW', 'O18 "not X, but still Y" (Joel 2026-10-07: "there are other X Y rules, like \'Not x, but still y.\'"): say the claim plainly; keep the contrast only when the reader needs the other side said', s)
            elif nxt is not None and NOT_SENT.search(n) and STILL_NEXT.match(nxt.strip()) and mine_s[i + 1]:
                flag('REVIEW', 'O18 "not X. It still Y" across two sentences (Joel 2026-10-07: "there are other X Y rules, like \'Not x, but still y.\'")', s + ' ' + ss[i + 1])
            for r in CONTRAST:
                if re.search(r, n, re.I): flag('REVIEW', 'B2 contrast', s); break
            for r in THESIS:
                if re.search(r, n, re.I if not r.startswith('^') else 0): flag('REVIEW', 'B1 finished principle', s); break
            for r in ANNOUNCE:
                if re.search(r, n): flag('REVIEW', 'B5 announces the paragraph', s); break
            hits = sum(len(re.findall(r, n, re.I)) for r in COACH)
            coach_hits += hits
            if hits: flag('REVIEW', 'E41 coach phrase', s)
            you_hits += len(re.findall(r"\byou(r|'re|'ll|'d|'ve)?\b", n, re.I))
            if re.search(r"\bthe kid\b|\bkids?\b", n, re.I): flag('REVIEW', 'E1 kid', s)
            # O37 (the chat-acronym flag, numbered 2026-10-11): any case, so "lol" is caught; "lol" itself is banned, the rest
            # are a REVIEW where the source doesn't use them.
            acrs = re.findall(ACRONYMS, n, re.I)
            if any(x.lower() == 'lol' for x in acrs):
                flag('FAIL', 'O37 owner ban: "lol" (gate step 9: ""lol" is wry, so it\'s out"; Joel 2026-10-01: "lol is different from hehe, it\'s more wry."); "(hehe)" is fine', s)
            if any(x.lower() != 'lol' and x.upper() not in src_acronyms for x in acrs):
                flag('REVIEW', 'O37 chat acronym the source doesn\'t use: say it in words, unless the author asked for an informal internet style (Joel 2026-10-01: "for articles where the acronyms are used, you\'d use those, but for other articles where they aren\'t used, you wouldn\'t put them in")', s)
            first = (w[0].lower() if w else '')
            if first in IMPER: imps += 1
            if n.count(',') >= 3 or len(re.findall(r'\b(or|and)\b', n)) >= 3:
                flag('REVIEW', 'B4/E15 list or packed sentence', s)
            ps_n = polysyndeton(n)
            if ps_n >= 3:
                flag('FAIL', 'O14 owner ban: an "and ... and ... and" list (Joel 2026-10-07: "that looks like emulate trying to cheat, and it wasn\'t needed. still passes pangram with normal syntax"); use commas and keep the list\'s own "or"', s)
            elif ps_n == 2:
                flag('REVIEW', 'O14 two repeated "and"s or "or"s in one stretch: fine in speech ("bread and butter and jam"), Emulate\'s trick in a list (Joel 2026-10-07)', s)
            if i == len(ss) - 1 and len(ss) >= 3 and SUMMARY_CLOSE.match(n.strip()):
                flag('REVIEW', 'O16 a closing line that sums the paragraph up (Joel 2026-10-07: "it was way overcompleting itself"): propose the cut to him, quoted, with your opinion; don\'t cut it yourself', s)
            if STILL_TAIL.search(n):
                flag('REVIEW', 'O17 "may be X and still Y" (Joel 2026-10-07 15:05: "Another AI tell is \'may be X and still Y\' ... Humans don\'t use that as much"): say both things plainly and keep the modal over both halves', s)
            if i < 2 and re.search(r"\b(did|do|does|doing|done|didn't|don't|tried|try|skip|skipped|finish|finished|start|started)\s+it\b", ' '.join(n.split()[:8]), re.I):
                flag('REVIEW', 'R1 action "it" near a paragraph start: name the thing (Joel 2026-09-30, on "If you did it": "the first it is unclear referent")', s)
            if i > 0 and len(w) <= 6 and len(words(nss[i-1])) >= 12 and re.match(r"(But|That|It|So|And|Which|They)\b", n):
                flag('REVIEW', 'B3 short knock-down', s)
            # ---- 2026-10-11: the tells the linter didn't check (TELLS-COVERAGE-20261011.md, table 1)
            unquoted = without_quotes(n)   # quoted words are someone's speech: AGENTS.md exempts "Quotation or literal discussion"
            if STAGING.search(unquoted):
                flag('REVIEW', 'O22 first-person staging (AGENTS.md: "Treat significance-staging constructions such as `That\'s where X matters to me` ... as AI-shaped in Joel-byline prose"; SKILL.md: "`I care about...`, `I\'d want to see...`, `that tells me...`, and close variants are AI-shaped"): state the consequence or the judgment itself, unless his own wish is the subject', s)
            if RESEARCH_NOTE.search(unquoted) or (checked and RESEARCH_THOUGHT.search(unquoted)):
                flag('REVIEW', 'O23 research notes told as narration (AGENTS.md: "Do not automatically convert research notes such as `I thought X`, `I had heard Y`, `I checked it` ... into article narration"): give the result, unless the checking itself does a job for the reader', s)
            if STOCK_LINE.search(unquoted):
                flag('REVIEW', 'O24 a stock line (the gate\'s 2026-10-10 prediction review: "stock lines like "I see the need to", "It\'s also important to", "One thing to notice about""): say the thing itself', s)
            k_casual = sum(1 for m in EVEN_ACTUALLY.finditer(n) if not (m.group(0).lower() == 'even' and not n[:m.start()].strip(' "\'([')))
            if k_casual:
                casual.append((s, k_casual))
            for sev, rule in emoji_flags(n):
                flag(sev, rule, s)
            q28 = spans_next(ONE_THING.search(pair))
            if q28:
                flag('REVIEW', 'O28 "It\'s one thing to X. It\'s another to Y" (JOEL-FIXES-CATALOGUE: Emulate\'s "one thing ... another thing" "is not quite showing that the truth was Y not X"; "A contrast has to say which side is true."): say what was really going on', q28)
            q32 = spans_next(KIND_OF_WHOLE.search(pair))
            if q32:
                flag('REVIEW', 'O32 "is a kind of X, but it\'s not the whole thing" (JOEL-FIXES-CATALOGUE, Minimal-fix lesson 1: one of the lines in the window Pangram flagged)', q32)
            if STOCK_CASUAL.match(n.strip()):
                flag('REVIEW', 'O33 a stock casual move (gate: "The stock casual moves a model reaches for when told to sound casual ("Nope.", "Aww, buddy.", a goofy exclamation, a punchy closer) came back 100% AI, high, in eight versions")', s)
            if WOULDNT_CALL.search(unquoted):
                flag('REVIEW', 'O34 "I wouldn\'t call that X" (Joel 2026-09-26: "Ai stuff overuses \'i wouldn\'t call that X\'"): say what it is', s)
            if WITH_OR_WITHOUT.search(n):
                flag('REVIEW', 'O35 "with or without X" (Joel 2026-10-02: "with or without X is not quite guidance"): say what X is good for', s)
            if CAN_WITHOUT.search(unquoted):
                flag('FAIL', 'E186 "X can ... without Y" (Joel 2026-10-17 14:01: "here we got that X can without Y ai tell"; his fix asked it: '
                     '"A meal can help, and so can a boundary or a kind sentence, but is that actually targeting the deeper existential question underneath?"): '
                     'say the limit as its own thought, or ask it', s)
            elif WITHOUT_ING.search(unquoted):
                flag('REVIEW', 'E186 "without ...ing" (13% of the single-paragraph screens that read AI, 3% of those that read Human, 2026-10-14 to 10-17): '
                     'say what happens instead, or cut it', s)
            if BUT_ALSO.search(n):
                flag('REVIEW', 'O36 a "but also" pair (the gate\'s 2026-10-10 prediction review: one of the tells a fragile pass carried, with "the boring problem" and the "nicer logo" quip)', s)
            if CAPACITY.search(unquoted) and not FREE_RESOURCE.search(n):
                flag('REVIEW', 'O40 "capacity" (Joel 2026-10-12 17:23: "capacity is an AI tell", "standard efficient therapy-speak"; "capacity is ok when explained as free resource"): say what it is, or tie it to "free resource"', s)
            if REDUNDANT_PREREQ.search(unquoted):
                flag('FAIL', 'O38 a word that repeats its neighbor: a prerequisite is already required (Joel 2026-10-11 18:35: "you can\'t say "required as pre-reqs" that\'s redundant, just say "when things are pre-reqs""): drop the word that repeats', s)
        if len(plists) >= 2 and any(m for m, _ in plists):
            # Rules audit 2026-11-28, card C22 (approved): two lists in a paragraph is a count; REVIEW.
            flag('REVIEW', 'E125 two lists of three in one paragraph (Joel 2026-10-03, on P1 at 66% AI: "P! failed b ecause it has 2 lists of 3"); '
                 'read them: drop the item that overlaps another or is vague, or if every item is needed, split it into sentences the way he did', ' / '.join(x for _, x in plists))
        if ss and len(words(nss[-1])) <= 9 and mine_s[-1]:
            para_final_short += 1; flag('REVIEW', 'B7 short landing at paragraph end', ss[-1])
        if imps >= 2: imper_heavy += 1; flag('REVIEW', 'E23 paragraph of instructions', p[:90] + '...')
        # O70 (Joel, 2026-11-12 14:45 UTC, the same message as O69: "this is different. that's different, this other thing is also
        # different"). My sentences in one paragraph that compare by saying "different" twice: his fix of my "is a different
        # problem from a racing stimulant high, and both are different from serotonin toxicity" was "requires different
        # treatment from a racing stimulant high, as would serotonin toxicity", Mixed to Human (round 35).
        # Measured the same day: "different from" twice in a paragraph, or "both ... different", is in none of his 112 versions
        # nor of the texts he fixed; it was in my oral paragraph (h44), which he fixed.
        # O76 (Joel, 2026-11-19 00:52 UTC, the same tries: "now less certain about it being ai, after not saying DMSO 3x in a
        # row"; lesson bad-trips-2026-11-19a). The same abbreviation (DMSO, MDMA, CBD) in three sentences in a row, one of them
        # mine: "it" where the reader can't lose the thread, or say it once less.
        caps76 = [set(re.findall(r"\b[A-Z][A-Z0-9]{1,}[A-Za-z0-9-]*\b", x)) - {'I', 'OK', 'TV', 'UK', 'US', 'USA'} for x in nss]
        for i76 in range(len(caps76) - 2):
            same76 = caps76[i76] & caps76[i76 + 1] & caps76[i76 + 2]
            if same76 and any(mine_s[i76:i76 + 3]):
                flag('REVIEW', 'O76 "%s" in three sentences in a row (Joel 2026-11-19: "now less certain about it being ai, after not '
                     'saying DMSO 3x in a row"): say "it" where the reader can\'t lose the thread' % sorted(same76)[0],
                     ' / '.join(ss[i76:i76 + 3]))
                break
        # O78 (Joel, 2026-11-23 19:13 UTC, on my step 7 of the serotonin steps: "i also wouldn't start 2 sentences in a row
        # with And (s4+s5)"; lesson bad-trips-2026-11-23d). Two sentences in a row that open on "And", one of them mine: his
        # versions keep the "And" where the tie is ("And tell medics how much you gave.") and tie the other another way.
        for i78 in range(len(nss) - 1):
            if all(re.match(r"\W*And\b", nss[k]) for k in (i78, i78 + 1)) and any(mine_s[i78:i78 + 2]):
                flag('FAIL', 'O78 two sentences in a row open on "And" (Joel 2026-11-23: "i also wouldn\'t start 2 sentences in a '
                     'row with And"): keep the "And" where the tie is and tie the other sentence another way ("Then", "So", '
                     'or what it follows from)', ' / '.join(ss[i78:i78 + 2]))
                break
        if len(para69) >= 2:
            # Rules audit 2026-11-28, card C22 (approved): "No count fails a draft by itself": two frames are a REVIEW.
            flag('REVIEW', 'O69 two correction or contrast frames in one paragraph of mine (none of his 112 versions has two; Joel '
                 '2026-11-12: ""x but not y" and so forth"): keep at most the one that answers a worry the reader really has',
                 ' / '.join(para69))
        mine_text = ' '.join(x for x, m in zip(nss, mine_s) if m)
        n70 = len(re.findall(r"\bdifferent (?:from|than|to)\b|\bdiffers? from\b", mine_text, re.I))
        if n70 >= 2 or re.search(r"\bboth\b[^.?!]{0,40}\bdiffer", mine_text, re.I):
            # Rules audit 2026-11-28, card C22 (approved): a count does not fail a draft by itself.
            flag('REVIEW', 'O70 "different" doing the comparing twice ("this is different. that\'s different, this other thing is also '
                 'different"; Joel 2026-11-12): say what the difference means for the reader once, the way he did ("requires '
                 'different treatment from a racing stimulant high, as would serotonin toxicity")', p[:90] + '...')
        if passives >= 3:
            flag('REVIEW', 'O48 passive voice in %d places (Joel 2026-10-30: "passive voice overuse also high freq AI"): say who does it, as he '
                 'does ("Is the hypnotist using ..." for "Are roles ... being used")' % passives, p[:90] + '...')
        # O27: rough edges in my text, never in his lines or installed ones (JOEL-FIXES-CATALOGUE: "Rough edges he leaves:
        # typos, double spaces, missing periods. These come from typing. They aren't something for me to imitate.")
        spans, seen = sentence_spans(p, ss), set()
        for m in DOUBLE_SPACE.finditer(p):
            pos = len(re.sub(r'\s+', ' ', p[:m.start()]))   # where the gap is in the collapsed paragraph the spans index
            at = tuple(j for j, (a0, b0) in enumerate(spans) if a0 <= pos < b0) or \
                tuple([j for j, (a0, b0) in enumerate(spans) if b0 <= pos][-1:] + [j for j, (a0, b0) in enumerate(spans) if a0 > pos][:1])
            if at and at not in seen and all(mine_s[j] for j in at):
                seen.add(at)
                flag('REVIEW', 'O27 a rough edge in my text: two spaces in a row (JOEL-FIXES-CATALOGUE: "Rough edges he leaves: typos, double spaces, missing periods. ... They aren\'t something for me to imitate.")', ' '.join(ss[j] for j in at))
        if ss and mine_s[-1] and not LIST_LINE.search(p) and not re.match(r'(?:\||>|```)', p) \
                and not re.search(r'https?://\S+$', p.rstrip()) and not END_MARK.search(straight(p.rstrip())):
            flag('REVIEW', 'O27 a rough edge in my text: the paragraph ends with no period (JOEL-FIXES-CATALOGUE: "Rough edges he leaves: typos, double spaces, missing periods. ... They aren\'t something for me to imitate.")', ss[-1])
        # O29: three or more questions in a row (gate step 7: "a few shared AI micro-patterns (question runs, triads, "isn't X,
        # it's Y")"), once per run.
        run = []
        for j in range(len(ss) + 1):
            if j < len(ss) and QUESTION_END.search(nss[j].rstrip()):
                run.append(j)
                continue
            if len(run) >= 3 and any(mine_s[k] for k in run):
                flag('REVIEW', 'O29 a run of three or more questions (gate step 7: "a few shared AI micro-patterns (question runs, triads, "isn\'t X, it\'s Y")"; its prediction review: "questions the text answers itself"): keep the ones a reader would ask', '%d questions: %s' % (len(run), ' '.join(ss[k] for k in run)))
            run = []
        # O30: a phrase said three or more times in one paragraph, his and mine together (gate 2026-10-07 20:21: my "a commitment
        # they make as adults" "gave P22 its fourth "as adults"")
        for phrase, c, at in repeated_phrases(ss, mine_s):
            flag('REVIEW', 'O30 a phrase said three or more times in one paragraph (gate, 2026-10-07: my "a commitment they make as adults" "gave P22 its fourth "as adults""; Joel: "take out second adults that\'s obvious"): keep it only where the repeat does a job', '"%s" %d times: %s' % (phrase, c, ' / '.join(ss[k] for k in at)))
        # O31: two parallel "When…, don't…" lines in a paragraph (JOEL-FIXES-CATALOGUE, Minimal-fix lesson 1)
        wd = [j for j in range(len(ss)) if WHEN_DONT.match(nss[j].strip())]
        if len(wd) >= 2 and any(mine_s[j] for j in wd):
            flag('REVIEW', 'O31 parallel "When…, don\'t…" lines (JOEL-FIXES-CATALOGUE, Minimal-fix lesson 1: the window Pangram flagged held "two parallel "When…, don\'t…" lines"): break the pattern, or keep one', ' / '.join(ss[j] for j in wd))
    # S1 and S2 (2026-10-17): the draft's exclamations against the article's own range (see BANG_WINDOW above)
    bang_max, bang_share = BANG_MAX_DEFAULT, BANG_SHARE_DEFAULT
    if a.style:
        import json as _json
        st = _json.load(open(a.style, encoding='utf-8')).get('exclamations', {})
        bang_max, bang_share = st.get('max_in_window', bang_max), st.get('share', bang_share)
    elif a.installed:
        bang_max, bang_share = bang_range(paragraphs(clean(open(a.installed, encoding='utf-8').read())))
        bang_max = max(bang_max, 1)
    seq = bang_sequence(ps)
    mine_para = [any(not is_known(x) for x in sentences(p)) for p in ps]
    seen_s1 = set()
    for i in range(max(0, len(seq) - BANG_WINDOW + 1)):
        win = seq[i:i + BANG_WINDOW]
        if sum(b for b, _ in win) > bang_max and any(b and mine_para[k] for b, k in win):
            ks = tuple(sorted({k for b, k in win if b}))
            if ks in seen_s1:
                continue
            seen_s1.add(ks)
            # Rules audit 2026-11-28, card C22 (approved): a count against the article's range goes to a reader; REVIEW.
            flag('REVIEW', 'S1 exclamations out of the article\'s range: %d of %d sentences in a row end with "!", where the article '
                 'has at most %d (Joel 2026-10-17 13:11: "you have three sentences ending in exclamation marks in a row that\'s '
                 'pretty nuts, you should check the article style before you do something so far out of range"); end some '
                 'with a period, or make the pause a question, an aside or a plain short sentence'
                 % (sum(b for b, _ in win), BANG_WINDOW, bang_max), ' / '.join(ps[k][:70] for k in ks))
    n_bang = sum(b for b, _ in seq)
    if seq and n_bang >= 3 and n_bang / len(seq) > 2 * bang_share:
        flag('REVIEW', 'S2 exclamations above the article\'s rate: %d of %d sentences end with "!" (%.0f%%), more than twice the '
             'article\'s %.0f%% (Joel 2026-10-17 13:11: "check the article style"): keep the ones that are a real reaction'
             % (n_bang, len(seq), 100 * n_bang / len(seq), 100 * bang_share), '%d exclamations' % n_bang)
    # R2 and A2 (2026-10-17) read the published paragraph each of mine comes from
    if a.source:
        src_ps = [q for q in paragraphs(clean(open(a.source, encoding='utf-8').read())) if len(q.split()) >= 8]
        def source_of(p):
            sims = [cos(content(straight(p)), content(straight(q))) for q in src_ps]
            j = max(range(len(sims)), key=lambda k: sims[k]) if sims else -1
            return src_ps[j] if j >= 0 and sims[j] >= 0.15 else None
        for p in ps:
            q = source_of(p)
            if q is None:
                continue
            ss, qs = sentences(p), [straight(x) for x in sentences(q)]
            for s in ss:
                if is_known(s):
                    continue
                n = straight(s)
                mi = IT_OPEN.match(n)
                if mi and not DUMMY_IT.match(n):
                    for x in qs:
                        md = DEMONSTRATIVE_OPEN.match(x)
                        if md and (cos(content(n), content(x)) >= 0.25 or (s == ss[0] and x == qs[0])):
                            flag('FAIL', 'R2 the published "%s" became "%s" (Joel 2026-10-17 13:11: ""this" is not the same as "it"... you '
                                 'can\'t use those interchangeably all the time"): put the published word back. Published: %s'
                                 % (md.group(1), mi.group(1), x[:90]), s)
                            break
                if EVAL_OPINION.search(n) and not EVAL_IN_SOURCE.search(' '.join(qs)):
                    flag('FAIL', 'A2 an opinion the published paragraph doesn\'t hold (Joel 2026-10-17 13:11, on "I like that.": "why? I '
                         'actually don\'t know that i like that"): a pause can\'t state what the writer likes, approves of or feels; '
                         'take it out or ask him', s)
    else:
        for p in ps:
            for s in sentences(p):
                if not is_known(s) and EVAL_OPINION.search(straight(s)):
                    flag('REVIEW', 'A2 the writer\'s liking or approval (Joel 2026-10-17 13:11, on "I like that.": "I actually don\'t know '
                         'that i like that"): with --source the published paragraph decides; without it, check that he said it', s)
    # O25 (2026-10-11): "even" and "actually", with the draft's count (TELLS-FROM-PANGRAM-DATA-20261007.md, finding 3)
    if casual:
        o25 = ('O25 "even" or "actually", %d in my text (TELLS-FROM-PANGRAM-DATA-20261007.md: they go with the failing paragraphs; '
               '"They\'re words I add to sound casual, and they don\'t help"): keep one only where it says something' % sum(k for _, k in casual))
        for s, _ in casual:
            flag('REVIEW', o25, s)
    # paragraph-level metrics
    plen = [len(words(straight(p))) for p in ps]
    cv_p = (pstdev(plen)/mean(plen)) if len(plen) > 1 and mean(plen) else 1
    cv_s = (pstdev(sent_lens)/mean(sent_lens)) if len(sent_lens) > 1 else 1
    coach_density = 100*coach_hits/max(mine_words, 1)
    you_density = 100*you_hits/max(mine_words, 1)
    landing_rate = para_final_short/max(len(ps), 1)
    from collections import Counter
    oc = Counter(o for o in openers if o)
    rep_openers = {k: v for k, v in oc.items() if v >= 3}
    metrics = dict(words=nw, my_words=mine_words, paragraphs=len(ps), coach_per_100=round(coach_density, 2),
                   you_per_100=round(you_density, 1), landing_rate=round(landing_rate, 2),
                   instruction_paragraphs=imper_heavy, para_len_cv=round(cv_p, 2), sent_len_cv=round(cv_s, 2),
                   repeated_openers=rep_openers)
    # Rules audit 2026-11-28, card C22 (approved): "No count fails a draft by itself". These were the HARD lines, which failed a
    # draft on a count (coach phrases per 100 words, a run of short paragraph endings, two instruction paragraphs, a repeated
    # opener); they are REVIEW flags now, for a reader to look at, and `hard` stays empty.
    hard = []
    if coach_density > 2.0: flag('REVIEW', f'E41 coach register: {coach_density:.1f} coach phrases per 100 of my words (above 2.0)', '')
    if landing_rate >= 0.5 and len(ps) >= 3: flag('REVIEW', f'B7/B13 landings: {para_final_short}/{len(ps)} paragraphs end on a short line', '')
    if imper_heavy >= 2: flag('REVIEW', f'E23 listicle: {imper_heavy} paragraphs are strings of instructions', '')
    # B13 counts the published openers too (docs/HUMANIZATION-GATE.md), but it fails only when one of my paragraphs
    # shares a repeated opener. 2026-10-18 (turn 71): When the Adult Voice Feels Fake as installed opens three
    # paragraphs with "I" (two of them Joel's), so every check of that h1 failed before Pangram whatever was added.
    mine_rep = {k: v for k, v in rep_openers.items() if any(o == k and pm for o, pm in zip(openers, para_mine))}
    if mine_rep: flag('REVIEW', f'B13 repeated paragraph openers: {mine_rep}', '')
    elif rep_openers: flag('REVIEW', 'B13 repeated paragraph openers, all in installed or Joel\'s paragraphs (none of mine shares one): ' + ', '.join('%s (%d)' % kv for kv in rep_openers.items()), '')
    # Review note only since 2026-09-26: second-person density doesn't separate Pangram
    # results. The Guide paragraph passed at 13.4 per 100, and two failing P5 attempts
    # sat at 4.7 and 6.1. Check what the "you" sentences are doing instead (coach register).
    if you_density > 6.0:
        flag('REVIEW', 'E36/E41 heavy second person', f'{you_density:.1f} "you" per 100 of my words')
    # AI marching order: do my paragraphs walk through the source's points in the source's order?
    if a.source:
        src = clean(open(a.source, encoding='utf-8').read())
        spts = [q for q in re.split(r'\n\s*\n|\n- ', src) if len(q.split()) >= 8]
        mapping = []
        for p in ps:
            sims = [cos(content(straight(p)), content(straight(q))) for q in spts]
            j = max(range(len(sims)), key=lambda k: sims[k]) if sims else -1
            mapping.append((j, round(sims[j], 2) if j >= 0 else 0))
        matched = [j for j, s in mapping if s >= 0.15]
        inversions = sum(1 for x in range(len(matched)) for y in range(x+1, len(matched)) if matched[x] > matched[y])
        pairs = len(matched)*(len(matched)-1)/2 or 1
        order = 1 - inversions/pairs
        coverage = len(matched)/max(len(ps), 1)
        metrics['source_map'] = mapping; metrics['source_order_agreement'] = round(order, 2)
        metrics['paragraphs_mapped_to_source'] = round(coverage, 2)
        if coverage >= 0.6 and order >= 0.8 and len(set(matched)) >= 0.6*len(matched):
            # Review note, not a hard fail (Joel, 2026-09-26): following the source's order is fine when the
            # sentences notice things along the way. The tell is nothing noticed (inventory T13) or equal weight (T09).
            flag('REVIEW', 'D9 follows the source order',
                 f"{len(matched)}/{len(ps)} paragraphs follow the source's points in its order (agreement {order:.2f}); "
                 f"fine if each part notices something; check T13 and T09 in the tell ledger")
    fails = [f for f in flags if f[0] == 'FAIL']
    verdict = 'FAIL' if (hard or fails) else ('REVIEW' if flags else 'CLEAR')
    print(f'== tells_lint: {a.draft}')
    if _SPELL is None:
        print('note: O15 (spelling) skipped, pyspellchecker is not installed (pip install pyspellchecker)')
    if not parser():
        print('note: the check for an idea doing what a person does used its short word list, which misses most abstract nouns'
              + (' (TELLS_LINT_PARSE=0)' if os.environ.get('TELLS_LINT_PARSE') == '0' else '') + '; '
              'for the parsed check: pip install spacy nltk; python -m spacy download en_core_web_sm; '
              'python -c "import nltk; nltk.download(\'wordnet\')"')
    print('verdict:', verdict)
    for h in hard: print('  HARD:', h)
    print('metrics:', metrics)
    if not a.quiet:
        from collections import defaultdict
        by = defaultdict(list)
        for sev, rule, s in flags: by[rule].append(s)
        for rule in sorted(by):
            print(f'-- {rule} ({len(by[rule])})')
            for s in by[rule]: print('   *', s[:160])
    sys.exit(2 if verdict == 'FAIL' else 1 if verdict == 'REVIEW' else 0)

if __name__ == '__main__':
    main()
