"""Texts of round x1208k (2026-12-08, after his answers of 23:31 UTC to the x1208j page, ANSWERS-X1208J-20261208-2331.json),
pinned to ARTICLE-BEFORE-X1208K.md (92a3a3e9).

His answers: W-SHIELD-BARE approved (the Part 3 and Electrolytes headings without their bracketed subtitles) and
W-SHIELD-CORT2 approved (try C on his corticosteroid and folks-online sentences). The card said: "If you approve, the
other Parts' headings go the same way (THE JAMMER (Acute Symptom Management), THE TIMELINE (The 8-Week Path)), each
checked in its part." With card 95's approval (title case, outline numbers off, "(Anxiety)"-style tags off), that is
Part 1 and its lettered subheadings A to E (x1208e read AI over the opening of Part 1 and over the D heading: s03, s05),
Part 4 and Part 5. The Scenario A to C headings keep their letters: the text refers to them by letter ("Scenario C")."""
import pathlib
import re
import sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'x1208c'))
sys.path.insert(0, str(HERE.parent / 'x1208j'))
from texts_x1208c import plain  # noqa: E402,F401

A = (HERE / 'ARTICLE-BEFORE-X1208K.md').read_text(encoding='utf-8')

# Cards approved 23:31 UTC.
CARD_HEADINGS = [('## Part 3: The Shield (Flu-Proofing & Voltage Control)', '## Part 3: The Shield'),
                 ('### Electrolytes (Choose Your Path)', '### Electrolytes')]
CARD_ANCHORS = [('/electrolytes-choose-your-path)', '/electrolytes)')]
R1 = 'https://pubmed.ncbi.nlm.nih.gov/31538841/'
R2 = 'https://www.reddit.com/r/POTS/comments/1go5xl1/did_anybody_notice_how_potassium_makes_you/'
R3 = 'https://www.reddit.com/r/Anxietyhelp/comments/1d52hl6/low_potassium_an_issue_for_anyone/'
CORT_HIS = ("Potassium can even ease the mood and behavior problems brought on by corticosteroid drugs. Those drugs act like the "
            "stress hormone cortisol that we've been trying to reduce with this protocol. That was shown by [Pariury, et al, in "
            "2019](%s), in a study of children with leukemia (13 out of 16 showed improvement). This lines up with folks online "
            "saying potassium helped them [feel emotions again](%s) as well as [avoid panic attacks](%s)." % (R1, R2, R3))
CORT_C = ("Potassium can even ease the mood and behavior problems brought on by corticosteroid drugs, which act like the stress "
          "hormone cortisol that we've been trying to reduce with this protocol. That was shown by [Pariury, et al, in "
          "2019](%s), in a study of children with leukemia (13 out of 16 showed improvement). Folks online have noticed "
          "potassium's effect on mood too, saying it helped them [feel emotions again](%s) as well as [avoid panic "
          "attacks](%s)." % (R1, R2, R3))

# The other Parts' headings, the same way.
OTHER_HEADINGS = [('### Part 1: THE SCIENCE (Why We Do This)', '### Part 1: The Science'),
                  ('#### A. The Metabolic Red Line', '#### The Metabolic Red Line'),
                  ('#### B. The "Overheating" CPU: Glutamate Excitotoxicity', '#### The "Overheating" CPU: Glutamate Excitotoxicity'),
                  ('#### C. The "Hardened" Circuit: Dynorphin & DeltaFosB', '#### The "Hardened" Circuit: Dynorphin & DeltaFosB'),
                  ('#### D. The "Lagging" System: Toxicity & Hypometabolism (The Fog)', '#### The "Lagging" System: Toxicity & Hypometabolism'),
                  ('#### E. The "Save Button": Memory Reconsolidation', '#### The "Save Button": Memory Reconsolidation'),
                  ('## Part 4: THE JAMMER (Acute Symptom Management)', '## Part 4: The Jammer'),
                  ('## Part 5: THE TIMELINE (The 8-Week Path)', '## Part 5: The Timeline')]


def slug(h):
    """Substack's anchor for a heading: lower case, "&" as "and", quote marks dropped, each run of other characters one hyphen."""
    t = h.lstrip('#').strip().lower().replace('&', 'and').replace('"', '').replace("'", '')
    return re.sub(r'[^a-z0-9]+', '-', t).strip('-')


for a, b in CARD_HEADINGS + OTHER_HEADINGS:
    assert A.count(a + '\n') == 1, a
assert slug('#### A. The Metabolic Red Line') == 'a-the-metabolic-red-line'
assert slug('#### C. The "Hardened" Circuit: Dynorphin & DeltaFosB') == 'c-the-hardened-circuit-dynorphin-and-deltafosb'
assert slug('### Part 1: THE SCIENCE (Why We Do This)') == 'part-1-the-science-why-we-do-this'
OTHER_ANCHORS = [('/%s)' % slug(a), '/%s)' % slug(b)) for a, b in OTHER_HEADINGS]


def with_cards(t=A):
    for a, b in CARD_HEADINGS:
        t = t.replace(a + '\n', b + '\n')
    for a, b in CARD_ANCHORS:
        t = t.replace(a, b)
    assert t.count(CORT_HIS) == 1
    return t.replace(CORT_HIS, CORT_C)


def with_heads(t):
    for a, b in OTHER_HEADINGS:
        t = t.replace(a + '\n', b + '\n')
    for a, b in OTHER_ANCHORS:
        t = t.replace(a, b)
    return t


def article_after():
    return with_heads(with_cards())


def chunk(t, start, end):
    """From the block that starts with START to the block before the one that starts with END, as plain text."""
    ps = t.split('\n\n')
    i = [k for k, p in enumerate(ps) if p.startswith(start)][0]
    j = [k for k, p in enumerate(ps) if p.startswith(end) and k > i][0]
    return plain('\n\n'.join(ps[i:j]))


# The parts each heading change is checked in (about 850 words or less, cut at headings and at x1208e's part starts).
PARTS = {
    'hP1': ('## Psychology is the Software', 'The Problem: Glutamate is'),  # x1208e s03: Part 1's opening, A and the B heading
    'hP1D': ('#### C. The "Hardened"', 'The Fix: If your brain'),  # C and D (x1208e s05 read AI over the D heading)
    'hP1E': ('The Fix: If your brain', '## Part 2:'),              # E (x1208e s06)
    'hP4': ('## Part 4:', '### Scenario C:'),                     # Part 4's heading, Scenarios A and B
    'hP5': ('## Part 5:', '## The Aftermath'),                    # Part 5
}


def part_texts():
    """Each part as it reads with the headings changed (after) and as it stands with the cards in (before)."""
    before, after = with_cards(), article_after()
    new = {a.lstrip('#').strip(): b.lstrip('#').strip() for a, b in OTHER_HEADINGS}
    out = {}
    for k, (s, e) in PARTS.items():
        s_after = s
        for a, b in OTHER_HEADINGS:
            if a.startswith(s):
                s_after = b
        out[k] = (chunk(before, s, e), chunk(after, s_after, e))
    return out


if __name__ == '__main__':
    for k, (b, a) in part_texts().items():
        print(k, len(b.split()), len(a.split()), repr(a[:100]))


# Three references in the text named the outline letters the headings no longer have ("A to E below", "section E",
# "section C"); each now names what its link goes to. Links unchanged.
REF_FIXES = [('([A to E below](https://ibogaqueen.substack.com/i/181671197/part-1-the-science))',
              '([Part 1 below](https://ibogaqueen.substack.com/i/181671197/part-1-the-science))'),
             ('(see [section E](https://ibogaqueen.substack.com/i/181671197/the-save-button-memory-reconsolidation))',
              '(see [the "Save Button" section](https://ibogaqueen.substack.com/i/181671197/the-save-button-memory-reconsolidation))'),
             ('(see [section C](https://ibogaqueen.substack.com/i/181671197/the-hardened-circuit-dynorphin-and-deltafosb))',
              '(see [the "Hardened" Circuit section](https://ibogaqueen.substack.com/i/181671197/the-hardened-circuit-dynorphin-and-deltafosb))')]


def with_refs(t):
    for a, b in REF_FIXES:
        assert t.count(a) == 1, a
        t = t.replace(a, b)
    return t


def ref_paragraphs(t):
    """The three paragraphs, before and after, as Markdown."""
    ps = t.split('\n\n')
    return [([p for p in ps if a in p][0], [p for p in ps if a in p][0].replace(a, b)) for a, b in REF_FIXES]
