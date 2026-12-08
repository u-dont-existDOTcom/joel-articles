"""Texts of round x1208h (2026-12-08, after his answers of 21:52 UTC to cards 95-97: the headings approved, the dose
sentence approved, the Science paragraph rewritten by him), pinned to ARTICLE-BEFORE-X1208H.md (08c6707c)."""
import pathlib
import sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'x1208c'))
sys.path.insert(0, str(HERE.parent / 'x1208g'))
from texts_x1208c import plain  # noqa: E402,F401
import texts_x1208g as G  # noqa: E402

A = (HERE / 'ARTICLE-BEFORE-X1208H.md').read_text(encoding='utf-8')
PARAS = A.split('\n\n')


def para(start):
    (p,) = [x for x in PARAS if x.startswith(start)]
    return p


# Card W-SHIELD-HEADS, approved 21:38 UTC: the numbers and "(Anxiety):" off, "THE SHIELD" in title case.
HEADINGS = [('## Part 3: THE SHIELD (Flu-Proofing & Voltage Control)', '## Part 3: The Shield (Flu-Proofing & Voltage Control)'),
            ('### 1. Electrolytes (Choose Your Path)', '### Electrolytes (Choose Your Path)'),
            ('### 2. The Glutamate Shield (Anxiety):', '### The Glutamate Shield'),
            ('### 3. The "Nuclear Option" (Ethnobotanical)', '### The "Nuclear Option" (Ethnobotanical)')]
# Their anchors, as Substack makes them (lower case, each run of other characters one hyphen), in the five links to them.
ANCHORS = [('/1-electrolytes-choose-your-path)', '/electrolytes-choose-your-path)'),
           ('(#2-the-glutamate-shield-anxiety)', '(#the-glutamate-shield)'),
           ('/2-the-glutamate-shield-anxiety)', '/the-glutamate-shield)'),
           ('/3-the-nuclear-option-ethnobotanical)', '/the-nuclear-option-ethnobotanical)')]

# Card W-SHIELD-DOSE, approved 21:52 UTC: my wording of his dose sentence.
AGM_OLD = para('Agmatine Sulfate (Optional Trial)')
AGM_NEW = AGM_OLD.replace(G.DOSE_OLD, G.DOSE2)

# Card W-SHIELD-CORT, answered 21:52 UTC with his own version of the Science paragraph (his check a34577f2, Human High 186):
# his first sentence on its own, then the rest with the corticosteroid sentence split, the folks-online sentence in his
# words, and Na 2022 moved to the end. Links put back on the same words; the r/Anxietyhelp thread (people tying panic
# attacks to low potassium) now sits on his "avoid panic attacks".
SCI_OLD = para('The Science: When you')
SCI1 = ("The Science: When you're following Strategy A, the BHB salts you consume will bring their own sodium, which can push "
        "your blood pressure up, and so it makes sense to balance that additional sodium impact on your pressure by eating "
        "more potassium ([Aburto, et al, 2013](https://pubmed.ncbi.nlm.nih.gov/23558164/)).")
SCI2 = ("Potassium also helps your brain, as evidenced by one diet trial that showed people who ate more potassium and less "
        "sodium ended up in a slightly better mood and less tired ([Torres, et al, 2008](https://pubmed.ncbi.nlm.nih.gov/18466657/)). "
        "Potassium can even ease the mood and behavior problems brought on by corticosteroid drugs. Those drugs act like the "
        "stress hormone cortisol that we've been trying to reduce with this protocol. That was shown by "
        "[Pariury, et al, in 2019](https://pubmed.ncbi.nlm.nih.gov/31538841/), in a study of children with leukemia (13 out of 16 "
        "showed improvement). This lines up with folks online saying potassium helped them "
        "[feel emotions again](https://www.reddit.com/r/POTS/comments/1go5xl1/did_anybody_notice_how_potassium_makes_you/) as "
        "well as [avoid panic attacks](https://www.reddit.com/r/Anxietyhelp/comments/1d52hl6/low_potassium_an_issue_for_anyone/). "
        "Thinking and memory tend to be better with more potassium as well, as shown in the "
        "[Na, et al, 2022](https://doaj.org/article/335f413ec4a5414d8abb24b26101837e) diet study that followed 4,213 Chinese "
        "adults over age 50.")
HIS_CHECKED = ("The Science: When you're following Strategy A, the BHB salts you consume will bring their own sodium, which can "
               "push your blood pressure up, and so it makes sense to balance that additional sodium impact on your pressure by "
               "eating more potassium (Aburto, et al, 2013). \n\n")  # the start of what he checked (a34577f2)

PART_START = '## Part 3: The Shield'
PART_END = 'Agmatine Sulfate (Optional Trial)'


def article_after():
    t = A
    for a, b in HEADINGS:
        assert t.count(a) == 1, a
        t = t.replace(a, b)
    for a, b in ANCHORS:
        assert t.count(a) >= 1, a
        t = t.replace(a, b)
    for a, b in ((AGM_OLD, AGM_NEW), (SCI_OLD, SCI1 + '\n\n' + SCI2)):
        assert t.count(a) == 1, a[:40]
        t = t.replace(a, b)
    return t


def part(t):
    ps = t.split('\n\n')
    i = [k for k, p in enumerate(ps) if p.startswith(PART_START)][0]
    j = [k for k, p in enumerate(ps) if p.startswith(PART_END) and k >= i][0]
    return plain('\n\n'.join(ps[i:j + 1]))
