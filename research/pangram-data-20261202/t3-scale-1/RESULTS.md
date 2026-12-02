# The rewrite test at scale: 200 paragraphs, Codex only (2026-12-02)

Run end to end on his laptop by [run.py](run.py) with no Claude in the loop: Codex collected 200 Stack Exchange answer paragraphs written before 2021 (20 from each of ten sites; [its brief](BRIEF-COLLECT.md), [its report](out/REPORT.md)), then rewrote each three ways in batches of 20, each arm in a fresh run ([plain](briefs/plain.md), [his rules](briefs/rules.md), [his rules, told it read AI](briefs/told.md)). Every original and rewrite was checked by itself through the API: 800 checks, $46.40.

| | every window Human High | Human, some window below High | an AI window | median share of the original's words kept |
|---|---|---|---|---|
| originals | 193 | 7 | 0 | 1.00 |
| Codex, plain brief | 59 | 72 | 69 | 0.40 |
| Codex, his rules | 93 | 38 | 69 | 0.26 |
| Codex, his rules, told it read AI | 88 | 46 | 66 | 0.25 |

By site, every window Human High (originals / plain / rules / rules told it read AI):

| site | originals | plain | rules | told |
|---|---|---|---|---|
| buddhism | 20 | 8 | 8 | 7 |
| parenting | 20 | 6 | 8 | 7 |
| medicalsciences | 19 | 9 | 9 | 9 |
| psychology | 18 | 7 | 3 | 3 |
| interpersonal | 18 | 5 | 13 | 12 |
| philosophy | 20 | 5 | 11 | 10 |
| cooking | 20 | 4 | 10 | 8 |
| workplace | 20 | 4 | 10 | 11 |
| outdoors | 18 | 5 | 10 | 7 |
| pets | 20 | 6 | 11 | 14 |

What it shows: Codex with his rules keeps more paragraphs High than Codex without them (93 against 59 of 200), but loses High on more than half; Opus kept High on 16 of 20 with the plain brief alone and 19 of 20 under his rules ([the pilot](../t2-slopify/RESULTS.md)). So Codex is the wrong writer for testing his rules; it stays on the easy work. Seven of the 200 originals, all written by people before 2021, had a window below High (none read AI).

Each check's windows and link are in `batches/bNN/CHECK.log` (one JSON line per text: originals by id, rewrites as P-, C- and CT- plus the id); the texts are in each batch's `paragraphs.json` and arm folders.
