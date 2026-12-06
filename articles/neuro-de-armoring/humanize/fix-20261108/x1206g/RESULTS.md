# How his potassium fix works (round x1206g, 2026-12-06, from 22:58 UTC)

His ask: "i fixed it, i want you to "delve" deeply into the way it changed and make this a strong regression case because
i keep fixing this kind of thing over and over" ([his message and text](HIS-FIX-20261206-2258.md)).

**Mine** (k1n, the try he started from), AI-Assisted 50% ([816dce68](https://www.pangram.com/history/816dce68-dd37-40b8-ae94-85fc197ccad6)).
**His**, Human High in one window, 187 words ([f5a583af](https://www.pangram.com/history/f5a583af-be56-4267-8016-5d24a5eb6231)).

## What he changed, sentence by sentence

| | Mine | His |
|---|---|---|
| S1 | On Strategy A, the BHB salts bring their own sodium, which can push your blood pressure up, **and eating more potassium brings it back down** (Aburto, et al, 2013). | **When you're following** Strategy A, the BHB salts **you consume will bring** their own sodium, which can push your blood pressure up, **and so it makes sense to balance that additional sodium impact on your pressure by eating more potassium** (Aburto, et al, 2013). |
| S2 | Potassium **seems to help** your brain **too, since** people who ate more **of it** and less **salt in a diet trial** ended up ... (Torres, et al, 2008). | Potassium **also helps** your brain, **as evidenced by one diet trial that showed** people who ate more **potassium** and less **sodium** ended up ... (Torres, et al, 2008). |
| S3 | Thinking and memory tend to be better with more potassium as well, **at least among** the 4,213 Chinese adults over 50 **whose diets were studied (Na, et al, 2022)**. | ... as well, **as shown in the Na, et al, 2022 diet trial that studied** 4,213 Chinese adults over 50. |
| S4 | **It** can even ease the mood and behavior problems brought on by **steroid** drugs, **which act like cortisol, as potassium supplements did for 13 of 16 children with leukemia (Pariury, et al, 2019)**. | **Potassium** can even ease the mood and behavior problems brought on by **corticosteroid** drugs, which act like **the stress hormone cortisol that we've been trying to reduce with this protocol. That was shown by Pariury, et al, in 2019, in a study of children with leukemia (13 out of 16 showed improvement).** |
| S5 | This lines up with folks online, ... | the same |

He made the paragraph longer (150 to 184 words), not shorter: every relation my version left to a connective or an
appositive is said in words.

## What carries it: minimal pairs

f = mine with one change of his; r = his with one change (or one part of a change) taken out; core = mine with only the
three parts that carry it; core2 = his with the three that don't all taken out; c3, c4 = core plus one more sentence of his.

| | Text | Pangram | Check |
|---|---|---|---|
| f1 | k1n plus only his S1 | AI Detected 60% | [7ec4e295](https://www.pangram.com/history/7ec4e295-e7f7-432a-a2bb-bdf23e34ede4) |
| f2 | k1n plus only his S2 | AI Detected 78% | [dfadcdd0](https://www.pangram.com/history/dfadcdd0-25cd-41ad-bcc8-09d3dfd9609d) |
| f3 | k1n plus only his S3 | AI Assisted 50% | [39a89bf2](https://www.pangram.com/history/39a89bf2-a2a6-4e46-a98b-b0362188746d) |
| f4 | k1n plus only his S4 | AI Assisted 50% | [123f9878](https://www.pangram.com/history/123f9878-b885-4ae0-b7bc-3e29fde6de01) |
| r1 | his less S1 (mine back) | Human Written  | [ba65267b](https://www.pangram.com/history/ba65267b-8370-4761-9bce-737cc3339806) |
| r2 | his less S2 | AI Assisted 17% | [caf3c23b](https://www.pangram.com/history/caf3c23b-e9fa-461c-a156-26da30fc66d5) |
| r3 | his less S3 | Human Written  | [652d0048](https://www.pangram.com/history/652d0048-b1c7-44b6-ba0d-4458ccb424f4) |
| r4 | his less S4 | Human Written  | [328c77cc](https://www.pangram.com/history/328c77cc-50a6-468d-916d-afb76f3d7128) |
| r1a | his less S1 (a) the reader's situation ("When you're following ... you consume will bring") | Human Written  | [52266f29](https://www.pangram.com/history/52266f29-1318-4b38-8604-613e9f472d9f) |
| r1b | his less S1 (b) the inference ("and so it makes sense to balance ... by eating more potassium") | Human Written  | [ad8bd322](https://www.pangram.com/history/ad8bd322-524e-4a47-a0c6-3ed0ca15279f) |
| r2a | his less S2 (a) the hedge ("also helps" for "seems to help ... too") | Human Written  | [88cfba9c](https://www.pangram.com/history/88cfba9c-9693-44cf-99d3-aa9d6a94863c) |
| r2b | his less S2 (b) the evidence relation ("as evidenced by one diet trial that showed") | Human Written  | [532b0ef3](https://www.pangram.com/history/532b0ef3-2923-4049-a02e-e46a3af6f0a4) |
| r2c | his less S2 (c) the nouns ("more potassium and less sodium" for "more of it and less salt") | Human Written  | [093727bd](https://www.pangram.com/history/093727bd-635c-4d04-a905-430ecceb7a5b) |
| r4b | his less S4 (b) the bridge ("the stress hormone cortisol that we've been trying to reduce with this protocol") | Human Written  | [b001145e](https://www.pangram.com/history/b001145e-869e-4a5d-8d82-d72acc40b0c3) |
| r4c | his less S4 (c) the evidence sentence's form ("That was shown by Pariury, et al, in 2019, in a study of ...") | Human Written  | [e294eab3](https://www.pangram.com/history/e294eab3-6495-4d71-bc62-38327dff92fa) |
| core | k1n plus S1 (b), S2 (b), S4 (b) only | AI Detected 57% | [61e3bb79](https://www.pangram.com/history/61e3bb79-7821-44da-afb5-8cac567df29b) |
| core2 | his less S1 (a), S2 (a), S2 (c) together | Human Written  | [6b4faf0a](https://www.pangram.com/history/6b4faf0a-8f62-4708-a483-b9ad6d98fd5d) |
| c3 | CORE plus his S3 | Human Written  | [571fec12](https://www.pangram.com/history/571fec12-80ba-4ec4-8831-d525751ba87e) |
| c4 | CORE plus his S4 | Human Written  | [b11ea14c](https://www.pangram.com/history/b11ea14c-1742-46ce-b4d6-e27e68736f35) |

What that shows:

1. **No one change lifts mine** (f1 to f4). The AI read belongs to the paragraph: every claim-and-study sentence had the same
   compressed shape, and fixing one left the others.
2. **What carries it is said relations**: the inference to what the reader does (S1 b), each study said as the evidence
   (S2 b; S3; S4's evidence sentence) and the tie to what the article is working on (S4 b). Taking any one out of his
   costs confidence; S2 is the one that breaks it (r2, AI-Assisted 17%).
3. **The rest is noise**: the reader's-situation phrasing, the hedge, the nouns and the evidence sentence's form; all three
   taken out together still reads Human High in one window (core2).
4. **Most isn't enough**: the three carrying parts alone in mine read AI 57% (core); one more claim-and-study sentence his
   way finishes it (c3, c4).
5. **His words carry part of it.** My polish of one of his sentences turned his paragraph AI 56% (acc3); his words kept,
   with one accuracy change, stayed Human High (acc4).

## The regression test: can a fresh writer get there from the lessons?

Fable, given his 16 fixed pairs and the lesson in words, and none of this paragraph's fix:

| | Lesson | Blind | Pangram | Check |
|---|---|---|---|---|
| rep1 | lesson v1: say every relation in words (inference, study as evidence, tie to the article's aim) | yes | AI Detected 76% | [2b554add](https://www.pangram.com/history/2b554add-c645-4a1e-b4f0-35afde1af60a) |
| rep2 | lesson v1 | yes | AI Detected 95% | [8922b3bd](https://www.pangram.com/history/8922b3bd-fa60-4d40-b2f1-ae24d2fd66f0) |
| rep3 | lesson v2: the study as the named object of an evidence verb; no sentences about why; a fifth longer at most | no: "as shown in the", "in a study of", "it makes sense to", "so it makes sense", "that was shown by" | AI Generated 100% | [b97faeda](https://www.pangram.com/history/b97faeda-b533-42a4-9195-ab8ceccc3bcb) |
| rep4 | lesson v2 | no: "as shown in the", "in a study of", "it makes sense to", "so it makes sense", "that was shown by" | AI Generated 100% | [21676b9e](https://www.pangram.com/history/21676b9e-9413-4629-82c2-36ad3007a688) |

**0 of 4.** With the first wording of the lesson the writer said every relation but padded with lines about why the
section matters (276 and 254 words). With the second, whose templates carried five runs of his words, it made the same
moves in polished words and read AI 100% both times. So the case stays **open** in
[regression_cases.json](https://github.com/u-dont-existDOTcom/joel-articles/blob/main/tools/humanization/regression_cases.json):
it closes when a blind rewrite from the lessons reads Human High. Run any new lesson against it first:
`python3 tools/humanization/regression_cases.py brief neuro-potassium-evidence-20261206 --lessons FILE --out BRIEF.txt`
(it refuses a brief that gives his answer away), a fresh writer, then Pangram.

## For the article

His paragraph goes in with one word made accurate: Na 2022 is a cohort followed from 1997 to 2006, not a trial, so
"diet trial that studied" became "diet study that followed" (acc4, Human High in one window,
[b92c7496](https://www.pangram.com/history/b92c7496-c9f7-4e91-8cf8-60f2d49350e8); "study of" without his "diet" read
Medium over the last sentence, d498d483). With it: my shortfall paragraph, its opening made clear after the compare read
("few of us are getting that much", k2h, Human High, [8d54fe51](https://www.pangram.com/history/8d54fe51-cdbc-4506-ac38-68c318451d2b)),
the target and the source. The stretch read Human except an AI Low window over the menu and strategy lines, which
weren't touched ([66454e45](https://www.pangram.com/history/66454e45-d910-4bba-829a-fe5574d7fa19)); those are next.

## What changed in the repository

- `tools/humanization/regression_cases.json` and `regression_cases.py` (list, blind brief with a leak check, lint
  expectations), with `tests/test_regression_cases.py`.
- `tells_lint.py` O84 (registry W139): a study tucked behind "since", "as ... did for" or "at least among" with its
  citation trailing; 3 on mine, 0 on his.
- `his_fixes_brief.md` way 47, this fix; rule R-connect, its new "Also"; lesson neuro-2026-12-06g.
