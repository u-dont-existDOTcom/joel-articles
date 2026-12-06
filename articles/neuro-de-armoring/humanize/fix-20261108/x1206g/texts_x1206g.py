"""Round x1206g: Joel's fix of the potassium science paragraph (2026-12-06 22:58 UTC) taken apart in minimal pairs.
BASE is k1n (816dce68, AI-Assisted 50%), the try he started from; HIS is his version (f5a583af, Human High, one window).
Each of his four sentence changes is applied to BASE alone (forward pairs) and taken out of HIS alone (reverse pairs).
"""
BASE_S = [
    "The Science: On Strategy A, the BHB salts bring their own sodium, which can push your blood pressure up, and eating "
    "more potassium brings it back down (Aburto, et al, 2013).",
    "Potassium seems to help your brain too, since people who ate more of it and less salt in a diet trial ended up in a "
    "slightly better mood and less tired (Torres, et al, 2008).",
    "Thinking and memory tend to be better with more potassium as well, at least among the 4,213 Chinese adults over 50 "
    "whose diets were studied (Na, et al, 2022).",
    "It can even ease the mood and behavior problems brought on by steroid drugs, which act like cortisol, as potassium "
    "supplements did for 13 of 16 children with leukemia (Pariury, et al, 2019).",
    "This lines up with folks online, who say potassium helped them feel emotions again, or tie their panic attacks to "
    "low potassium.",
]
HIS_S = [
    "The Science: When you're following Strategy A, the BHB salts you consume will bring their own sodium, which can push "
    "your blood pressure up, and so it makes sense to balance that additional sodium impact on your pressure by eating "
    "more potassium (Aburto, et al, 2013).",
    "Potassium also helps your brain, as evidenced by one diet trial that showed people who ate more potassium and less "
    "sodium ended up in a slightly better mood and less tired (Torres, et al, 2008).",
    "Thinking and memory tend to be better with more potassium as well, as shown in the Na, et al, 2022 diet trial that "
    "studied 4,213 Chinese adults over 50.",
    "Potassium can even ease the mood and behavior problems brought on by corticosteroid drugs, which act like the stress "
    "hormone cortisol that we've been trying to reduce with this protocol. That was shown by Pariury, et al, in 2019, in "
    "a study of children with leukemia (13 out of 16 showed improvement).",
    BASE_S[4],
]
BASE = ' '.join(BASE_S)
HIS = ' '.join(HIS_S)
NAMES = ['S1 the reason said as the reader\'s situation and inference ("When you\'re following ... and so it makes sense '
         'to balance ...")', 'S2 the hedge out, the evidence said as evidence ("also helps ..., as evidenced by one diet '
         'trial that showed")', 'S3 the study named in the prose ("as shown in the Na, et al, 2022 diet trial that '
         'studied")', 'S4 split: the claim with the bridge spelled out ("the stress hormone cortisol that we\'ve been '
         'trying to reduce with this protocol"), then the evidence as its own sentence ("That was shown by Pariury, et '
         'al, in 2019, in a study of ...")']


def swap(src, other, i):
    out = list(src)
    out[i] = other[i]
    return ' '.join(out)


FWD = {'f%d' % (i + 1): swap(BASE_S, HIS_S, i) for i in range(4)}
REV = {'r%d' % (i + 1): swap(HIS_S, BASE_S, i) for i in range(4)}
# Na 2022 is a cohort study (4,213 Chinese adults aged 50 and up followed from 1997 to 2006, the science record of
# x1206c), not a diet trial: the accurate word, as it would go in the article.
ACC = HIS.replace("as shown in the Na, et al, 2022 diet trial that studied", "as shown in the Na, et al, 2022 study that "
                  "followed")
assert ACC != HIS and all(v != BASE for v in FWD.values()) and all(v != HIS for v in REV.values())


# checks-1206g1: no single change of his lifts k1n (f1 to f4: AI 60%, AI 78%, AI-Assisted 50%, AI-Assisted 50%); taking
# one out of his version: S2 breaks it (r2, AI-Assisted 17%), S1 and S4 leave it Human with Low windows (r1, r4), S3
# barely matters (r3, High and Medium). So the sub-changes inside S1, S2 and S4, each taken out of his version alone:
def rev_part(i, old, new):
    s = list(HIS_S)
    assert s[i].count(old) == 1, (i, old)
    s[i] = s[i].replace(old, new)
    return ' '.join(s)


SUB = {
    # S1 (a) the reader's situation: "When you're following Strategy A, the BHB salts you consume will bring"
    'r1a': rev_part(0, "When you're following Strategy A, the BHB salts you consume will bring", "On Strategy A, the BHB salts bring"),
    # S1 (b) the inference said: "and so it makes sense to balance that additional sodium impact on your pressure by eating more potassium"
    'r1b': rev_part(0, "and so it makes sense to balance that additional sodium impact on your pressure by eating more potassium",
                    "and eating more potassium brings it back down"),
    # S2 (a) the hedge: "also helps" against "seems to help ... too"
    'r2a': rev_part(1, "Potassium also helps your brain,", "Potassium seems to help your brain too,"),
    # S2 (b) the evidence said as evidence: "as evidenced by one diet trial that showed people who"
    'r2b': rev_part(1, "as evidenced by one diet trial that showed people who ate more potassium and less sodium ended up",
                    "since people who ate more potassium and less sodium in a diet trial ended up"),
    # S2 (c) the nouns: "more potassium and less sodium" against "more of it and less salt"
    'r2c': rev_part(1, "ate more potassium and less sodium", "ate more of it and less salt"),
    # S4 (b) the bridge spelled with the protocol's own aim
    'r4b': rev_part(3, "which act like the stress hormone cortisol that we've been trying to reduce with this protocol.",
                    "which act like cortisol."),
    # S4 (c) the evidence sentence said as evidence, the study named in the prose
    'r4c': rev_part(3, "That was shown by Pariury, et al, in 2019, in a study of children with leukemia (13 out of 16 showed "
                    "improvement).", "Potassium supplements did that for 13 of 16 children with leukemia (Pariury, et al, 2019)."),
}


# checks-1206g2, each part taken out of his version alone: Human High in one window without S1 (a) the reader's
# situation, S2 (a) the hedge, S2 (c) the nouns or S4 (c) the evidence sentence's form; Medium and Low windows without
# S1 (b) the inference said ("and so it makes sense to balance ... by eating more potassium"), S2 (b) the evidence said as
# evidence ("as evidenced by one diet trial that showed") or S4 (b) the bridge to the protocol's aim ("the stress hormone
# cortisol that we've been trying to reduce with this protocol"). The three that carry it, put into k1n together and
# nothing else (the forward test of the finding: k1n's other wording, hedge and nouns stay):
CORE_S = list(BASE_S)
CORE_S[0] = BASE_S[0].replace("and eating more potassium brings it back down",
                              "and so it makes sense to balance that additional sodium impact on your pressure by eating "
                              "more potassium")
CORE_S[1] = BASE_S[1].replace("since people who ate more of it and less salt in a diet trial ended up",
                              "as evidenced by one diet trial that showed people who ate more of it and less salt ended up")
CORE_S[3] = BASE_S[3].replace("which act like cortisol,", "which act like the stress hormone cortisol that we've been trying "
                              "to reduce with this protocol,")
CORE = ' '.join(CORE_S)
assert all(a != b for a, b in zip(CORE_S[:2] + [CORE_S[3]], BASE_S[:2] + [BASE_S[3]]))


# checks-1206g3: the three alone in k1n read AI 57% (61e3bb79): High over S1, Low over S2, AI over S3 to S5. So from
# k1n the other claim-and-study sentences need it too. CORE2: his version with only the parts that didn't matter taken
# out together (S1 (a) the reader's situation, S2 (a) the hedge, S2 (c) the nouns): does what's left carry it?
CORE2 = HIS.replace("When you're following Strategy A, the BHB salts you consume will bring", "On Strategy A, the BHB salts bring"
                    ).replace("Potassium also helps your brain,", "Potassium seems to help your brain too,"
                    ).replace("ate more potassium and less sodium", "ate more of it and less salt")
assert CORE2.count("On Strategy A, the BHB salts bring") == 1 and CORE2.count("of it and less salt") == 1


# checks-1206g4/g5: CORE2 (his version less S1 (a), S2 (a), S2 (c) together) Human High in one window (6b4faf0a), so those
# three are noise; CORE (k1n plus S1 (b), S2 (b), S4 (b) only) AI 57% (61e3bb79). What CORE2 has that CORE lacks is his
# S3 and his whole S4 (the claim ending on the bridge, the evidence its own sentence). Each added to CORE alone:
C3 = ' '.join(CORE_S[:2] + [HIS_S[2]] + CORE_S[3:])
C4 = ' '.join(CORE_S[:3] + [HIS_S[3]] + CORE_S[4:])


# checks-1206g6: CORE plus his S3 Human High 155, Medium 22 (571fec12); CORE plus his S4 High, Medium, High, Medium
# (b11ea14c). Either one more claim-and-study sentence said his way finishes it.
# For the article: ACC (Na 2022 called the cohort it is, "study that followed") read High 164 with Medium 22 over the
# last sentence (e0247323), which is mine (k1l's), not his. One change each:
ACC2 = HIS.replace("as shown in the Na, et al, 2022 diet trial that studied", "as shown in the Na, et al, 2022 study of")
ACC3 = ACC.replace("This lines up with folks online, who say potassium helped them feel emotions again, or tie their panic "
                   "attacks to low potassium.", "That lines up with what folks say online, where some say potassium helped "
                   "them feel emotions again, and others tie their panic attacks to low potassium.")
assert ACC2 != HIS and ACC3 != ACC


# checks-1206g7: ACC2 ("study of") High 163, Medium 22 over the last sentence again (d498d483); ACC3, that sentence
# reworded by me, AI 56% (daf454c7): my polish of one sentence turned the paragraph. Closer to his word, still accurate:
ACC4 = HIS.replace("as shown in the Na, et al, 2022 diet trial that studied", "as shown in the Na, et al, 2022 diet study that "
                   "followed")
ACC5 = HIS.replace("as shown in the Na, et al, 2022 diet trial that studied", "as shown in the Na, et al, 2022 diet study of")


# checks-1206g8: ACC4 ("diet study that followed") and ACC5 ("diet study of") Human High in one window (b92c7496,
# f2ad38d7). ACC4 goes in: his "diet" kept, "study" for "trial", "followed" for a cohort followed 1997 to 2006.
# The paragraph as it goes in the article, his words with the article's links:
import sys as _s, pathlib as _p
_s.path.insert(0, str(_p.Path(__file__).resolve().parent.parent / 'x1206e'))
import texts_x1206e as E  # noqa: E402
P1 = ("The Science: When you're following Strategy A, the BHB salts you consume will bring their own sodium, which can "
      "push your blood pressure up, and so it makes sense to balance that additional sodium impact on your pressure by "
      "eating more potassium ([Aburto, et al, 2013](https://pubmed.ncbi.nlm.nih.gov/23558164/)). Potassium also helps "
      "your brain, as evidenced by one diet trial that showed people who ate more potassium and less sodium ended up in "
      "a slightly better mood and less tired ([Torres, et al, 2008](https://pubmed.ncbi.nlm.nih.gov/18466657/)). "
      "Thinking and memory tend to be better with more potassium as well, as shown in the [Na, et al, 2022](https://doaj."
      "org/article/335f413ec4a5414d8abb24b26101837e) diet study that followed 4,213 Chinese adults over 50. Potassium "
      "can even ease the mood and behavior problems brought on by corticosteroid drugs, which act like the stress hormone "
      "cortisol that we've been trying to reduce with this protocol. That was shown by [Pariury, et al, in 2019](https://"
      "pubmed.ncbi.nlm.nih.gov/31538841/), in a study of children with leukemia (13 out of 16 showed improvement). This "
      "lines up with folks online, who say potassium helped them [feel emotions again](https://www.reddit.com/r/POTS/"
      "comments/1go5xl1/did_anybody_notice_how_potassium_makes_you/), or tie their [panic attacks to low potassium]("
      "https://www.reddit.com/r/Anxietyhelp/comments/1d52hl6/low_potassium_an_issue_for_anyone/).")
assert E.plain(P1) == ACC4, 'the linked paragraph must read exactly as the checked text'
STRETCH = '\n\n'.join([E.HEAD, P1, E.P2C, E.P3, E.P4S1, E.MENU])


# The compare read of the stretch (read-1206i): F1.6, "few of us do" right after "We don't know yet" reads first as "few
# of us know", and "extra" has no noun; F1.8, "Food Only" became "Food", so the reader has to infer it. Fixed in mine:
P2D = E.P2C.replace("We don't know yet if extra helps when you already get enough, but few of us do--only",
                    "We don't know yet if extra potassium helps when you already get enough, but few of us are getting that "
                    "much--only")
P4D = E.P4S1.replace("The Source: Food. Without a prescription,", "The Source: Food only. Without a prescription,")
assert P2D != E.P2C and P4D != E.P4S1
