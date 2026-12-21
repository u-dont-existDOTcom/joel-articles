# Paragraph payoff, not simplification

2026-12-21 12:31 UTC. Joel's correction to the formal voting experiment after PR #909.

## Owner correction and exact scopes

Joel: "the before passage didn't pass the curious reader review at all. I read that paragraph entirely and had no idea why i read it" and "you didn't need to simplify it at all." His example preserved precisely the three long original preference-count sentences and added: "Would it make any difference to the result if another member were to suggest voting on B and C first?" He reported Human High ([his detector report](https://www.pangram.com/history/d312497e-ec47-4788-9d19-781417b02fa0?utm_source=pangram_share&utm_medium=copy_link)). His exact standalone text is [owner-correction.txt](paragraph-payoff-20261221/owner-correction.txt). No duplicate paid scan. This is an owner-reported check, not a new independent detector measurement.

The assistant's earlier chat comparison displayed [only the first three sentences](paragraph-payoff-20261221/excerpt.txt). The [actual complete original opening](paragraph-payoff-20261221/complete-original-opening.txt) included a different fourth sentence asking if any proposal would win against both rivals. The previous reviewer received the whole version, not the excerpt presented to Joel. The assistant should not have called the purposeless excerpt reader-passed or represented the displayed text as the full earlier opening. The earlier whole-page measurements in [the overnight experiment](formal-chain-overnight-20261221/RESULTS.md) remain what they were; neither is a controlled paragraph-level detector score for this comparison. Do not infer that a question of any kind is sufficient for detector success. The owner finding establishes that simplifying those three sentences was unnecessary.

## Independent paragraph-boundary regression

Three genuinely fresh no-history model contexts, one text each, identical instructions: read as an interested general reader with no other topic context. Report the explicit thought/problem, reason to read on, why the details are worth giving, and the words that establish this. Distinguish explicit text from guesses. No target result or detector information, no requests to rewrite. Judge reader payoff separately from comprehension.

| Exact version | Reader verdict | Literal evidence |
| --- | --- | --- |
| [Displayed three-sentence excerpt](paragraph-payoff-20261221/excerpt.txt) | Comprehension pass; payoff fail | Reader understood the 11/10/9 distribution and how to calculate ballots, but "the author has not yet established why that matters or what difficulty the committee faces in reaching a decision." |
| [Owner correction](paragraph-payoff-20261221/owner-correction.txt) | Payoff pass | Closing question about voting on B and C first makes the preference counts working evidence for whether order affects result. Reader noted the baseline order and rule after first voting round are not stated in the isolated excerpt; if this exact opening is ever integrated into a full page, confirm the procedure/context. No change to Joel's exact specimen. |
| [Original complete opening](paragraph-payoff-20261221/complete-original-opening.txt) | Payoff pass | Its actual fourth sentence asks whether a proposal could win each head-to-head vote. The figures answer that meaningful question; the reader can calculate the cycle. Broader significance is not yet stated. |

All three readers understood the count setup. Only the two question-bearing versions give the paragraph an explicit problem. This is a small judgment regression, not a statistical validation or proof of the detector's internal mechanism.

## Repair

Use the literal text up to each natural paragraph boundary. What point or problem has this passage actually given the reader? What would make the precise details worth knowing? A correct recitation, a guessed next step, or the reviewer's own explanation of why the information could be useful is not evidence of payoff. Let a short purposeful formal setup reach its specific question or consequence where that works; do not require every paragraph to lead with a question or simplify its detail. Keep the existing early sentence-cue check and exact-source findings, but do not let them stand in for passage-level purpose.

Adapted the existing R-payoff-first rule and the instructions of its existing early_read.py receipt rather than introducing another rigid schema, blanket syntax ban, or independent-review panel requirement. Reader judgment remains essential; a receipt cannot prove the semantics. In this experiment the exact first-paragraph boundary distinction was reproducible in fresh contexts.

## Blind replay and fresh formal transfer

A fresh writer, not shown Joel's correction, received the three original sentences, the general lesson, and a description of the later pairwise voting/agenda explanation. The requested minimal edit retained all three original sentences. Its first added statement was under-specified about the elimination procedure; I flagged that and it clarified the procedure without changing the three sentences. [Its exact final replay](paragraph-payoff-20261221/replay-final.txt) says what occurs instead of forcing a question. The assistant author's exact replay is not Joel's text.

A separate fresh synthetic full passage, [workshop-final.txt](paragraph-payoff-20261221/workshop-final.txt), tests why 1,000 filled orders in both months could have 28 and 82 defects respectively, without a change in either type's defect rate. No Joel opening or target example used as prose. The whole-page reader was a fresh context: P1's explicit question motivated the distinction between types; P2 answered it and created a new puzzle about the aggregate; P3 established the arithmetic explanation; P4 gave the practical reason the aggregate distinction matters for reporting. The reader noted two precision issues (count versus rate; received versus filled). Fixed both on exact final wording, no broad paraphrasing. The final question is about the defect rate of either kind and the cohort consistently refers to filled orders. The arithmetic and all stipulated facts were checked (8/800=2/200=1%, 20/200=80/800=10%; 28 vs 82). The discussion says the observed figures do not show deterioration within either kind; it does not claim the underlying risk was proved identical. No remaining known material reading problem before the requested detector checks.

The detector results are recorded below. The unresolved wholly abstract case remains a distinct problem; a concrete numeric example cannot settle it. Preserve the owner correction and the prior unsuccessful outcomes as separate records. 


| New submission | Prediction | Actual |
| --- | --- | --- |
| Workshop, complete 4-paragraph passage | Human (0.68) | [100% Human, 285 detector words High](https://www.pangram.com/history/569fde0f-fc47-42ff-bd8f-f67c3b48fe4d) |
| Blind minimal replay, one paragraph | Human (0.62) | [100% Human, 99 detector words High](https://www.pangram.com/history/e4804ea7-358e-42d4-b1ab-e7330ac47677) |

Two new 4.1 submissions; both predictions correct. Both final texts were scanned once after the genuine precision repairs, not iterated against detector feedback. The owner report was not rescanned. One new successful full formal topic and one owner-lesson replay; do not count the replay as a second independent full-page topic. Writing/review/API results were completed within seven minutes of the turn beginning, including repository leadership and three reader-regression contexts, not a clean inference-time measurement. No model training initiated. The exact receipt/ledger and raw window summaries are in [the evidence folder](paragraph-payoff-20261221/).
