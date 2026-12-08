"""Texts of round x1208j (2026-12-08, after his message of 22:37 UTC: "check the Shield part with the two headings without
their subtitles and my new salt line"), pinned to ARTICLE-BEFORE-X1208J.md (92a3a3e9, the article as x1208i left it).

x1208i: the part read AI over its opening with either salt line (3e4ac631 with v5, c9e3e30b with v7), and the same
opening read High when checked without the headings (mpB) or with an outline mark off (mpL, mpM). His card 95 kept the
bracketed subtitles ("(Flu-Proofing & Voltage Control)", "(Choose Your Path)"). This round checks the part with the two
headings without them, a new section lineage (SHIELD-PART-X1208H is spent):
  tShield8: the headings without subtitles, my salt line v7 (SALT7)
  tShield9: the headings without subtitles, my salt line v5 as the article has it (the minimal pair: is it the headings
            alone, or the headings and SALT7 together?)"""
import pathlib
import sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'x1208c'))
sys.path.insert(0, str(HERE.parent / 'x1208i'))
from texts_x1208c import plain  # noqa: E402
import texts_x1208i as prev  # noqa: E402

A = (HERE / 'ARTICLE-BEFORE-X1208J.md').read_text(encoding='utf-8')
assert A == prev.A, 'pinned to the article x1208i checked'

H3_OLD = '## Part 3: The Shield (Flu-Proofing & Voltage Control)'
H3_NEW = '## Part 3: The Shield'
EL_OLD = '### Electrolytes (Choose Your Path)'
EL_NEW = '### Electrolytes'
SALT_OLD = prev.SALT_OLD
SALT7 = prev.SALT7
assert A.count(H3_OLD) == 1 and A.count(EL_OLD) == 1 and A.count(SALT_OLD) == 1


def part(salt=None, bare=True):
    t = A
    if bare:
        t = t.replace(H3_OLD, H3_NEW).replace(EL_OLD, EL_NEW)
    if salt:
        t = t.replace(SALT_OLD, salt)
    ps = t.split('\n\n')
    i = [k for k, p in enumerate(ps) if p.startswith(H3_NEW if bare else H3_OLD)][0]
    j = [k for k, p in enumerate(ps) if p.startswith(prev.PART_END) and k >= i][0]
    return plain('\n\n'.join(ps[i:j + 1]))


TEXTS = {'tShield8': part(SALT7), 'tShield9': part()}

if __name__ == '__main__':
    for k, v in TEXTS.items():
        print(k, len(v.split()), 'words')
        print(v[:400])
        print()


# His two sentences that read Human Medium in both (14 words, corticosteroid; 19 words, folks online), with the sentences
# between them. "That was shown by Pariury" points back past "Those drugs act like ... cortisol", so a reader can take the
# study to have shown that the drugs act like cortisol; and why a reader on this protocol should care about corticosteroid
# drugs comes only in the second sentence. Two tries, his facts and links kept, nothing added about the study:
CORT_OLD = ("Potassium can even ease the mood and behavior problems brought on by corticosteroid drugs. Those drugs act like "
            "the stress hormone cortisol that we've been trying to reduce with this protocol. That was shown by Pariury, et al, "
            "in 2019, in a study of children with leukemia (13 out of 16 showed improvement). This lines up with folks online "
            "saying potassium helped them feel emotions again as well as avoid panic attacks.")
# A: why the reader cares (the drugs act like cortisol) first, the study right after the claim it supports.
CORT_A = ("Corticosteroid drugs act like the stress hormone cortisol that we've been trying to reduce with this protocol, and "
          "potassium can even ease the mood and behavior problems those drugs bring on, as Pariury, et al, found in 2019 in a "
          "study of children with leukemia (13 out of 16 showed improvement). That lines up with what folks online say, that "
          "potassium helped them feel emotions again as well as avoid panic attacks.")
# B: his order, the cortisol link as a clause, the study named in its own sentence, "lines up" before what it lines up.
CORT_B = ("Potassium can even ease the mood and behavior problems brought on by corticosteroid drugs, which act like the "
          "stress hormone cortisol that we've been trying to reduce with this protocol. In Pariury, et al's 2019 study of "
          "children with leukemia, 13 out of 16 showed improvement. What folks online say lines up with that too: potassium "
          "helped them feel emotions again as well as avoid panic attacks.")
assert part().count(CORT_OLD) == 1
TEXTS2 = {'tShield10': part().replace(CORT_OLD, CORT_A), 'tShield11': part().replace(CORT_OLD, CORT_B)}
# Results (checks-1208al): A dccc5fef, AI Low 73 over my merged sentence, and it pulled his Torres line to Low; B efc344fe,
# its first sentence read High inside a 148-word window, but "In Pariury, et al's 2019 study" read Medium and my colon line
# ("lines up with that too:") AI Low. C keeps B's first sentence, his own Pariury sentence (High in e925e52f, and "That" now
# points to the main clause, the cortisol link being a clause of it), and says what folks online noticed without a colon.
CORT_C = ("Potassium can even ease the mood and behavior problems brought on by corticosteroid drugs, which act like the "
          "stress hormone cortisol that we've been trying to reduce with this protocol. That was shown by Pariury, et al, in "
          "2019, in a study of children with leukemia (13 out of 16 showed improvement). Folks online have noticed potassium's "
          "effect on mood too, saying it helped them feel emotions again as well as avoid panic attacks.")
TEXTS3 = {'tShield12': part().replace(CORT_OLD, CORT_C)}
# C (465e9c37): the whole part one Human High window, 896 words. But C puts back the clause he split in his own answer to
# card 97 ("... corticosteroid drugs. Those drugs act like ..."). D keeps his split and changes only the folks-online line,
# so the card changes as little of his fix as the reading allows.
CORT_D = CORT_OLD.replace("This lines up with folks online saying potassium helped them feel emotions again as well as avoid panic attacks.",
                          "Folks online have noticed potassium's effect on mood too, saying it helped them feel emotions again as well as avoid panic attacks.")
TEXTS4 = {'tShield13': part().replace(CORT_OLD, CORT_D)}
