# How the humanized group manual was built after the restoration (2026-12-18 to 2026-12-23)

`manuals/GROUPS-HUMANIZED.md` is `checks/restore/CANDIDATE.md` as of 2026-12-23 00:55 UTC (sha256 b2254bab…); before that d921f71e… (CANDIDATE-WF4.md) from 2026-12-22 17:15 and, from 2026-12-19 22:15, c06a850d… (CANDIDATE-A3.md); from 09:35 to 22:15 it was 3b49557a… (CANDIDATE-FINAL1.md). It was built from `manuals/GROUPS-BEFORE-RESTORE.md` (sha256 00ae593c…, what `work/integrate_groups.py` builds: July with GPT 6.3 Astra's G1–G6 and my reader fixes) by applying Astra's files in `manuals/astra/` with `work/apply_restore.py SHA_PREFIX --base IN --restore FILE --out OUT`, and putting units back with `work/revert_units.py` where a round made a whole read worse. Each state was saved before the next step; each file below is the state at that point.

| State saved | What came before it | sha256 |
|---|---|---|
| CANDIDATE-R1.md | Hearthwork-Restore.md (2fcd66ac): July's claims put back after his answers of 2026-12-18 | a62df213 |
| CANDIDATE-F1.md … F6.md | fix rounds 1–6 (Hearthwork-Restore-Fix1 … Fix6) | 28b491b3 … 35c0e463 |
| CANDIDATE-FB.md, F7.md, FB2.md | forms idea B; fix round 7 | 0704ab01, 5676e991, 81bfcad9 |
| CANDIDATE-B2.md, B3.md, B3R8.md | forms rounds B2, B3; fix round 8 | d78c5cb7, 55846717, 60c73538 |
| CANDIDATE-B4.md | forms round B4 | fdb0fda3 |
| CANDIDATE-B5.md | forms round B5 (9035e154) | 17a4fcc1 |
| CANDIDATE-FW.md | whole-form round 1 (47d6e2ab) | 77aa8537 |
| CANDIDATE-FW-B6.md | forms round B6 (a5d0ded9) | 10217986 |
| CANDIDATE-R6.md | eleven units back to B5 (whole round 1 made the participant and informal agreements read AI as wholes; G624b kept) and G613 back to B5 (B6 brought in a detail from nowhere) | 25da1a2e |
| CANDIDATE-W2B7.md | forms round B7 (d76e7bcf) and whole-form round 2 (e691e805) | 2629d3a2 |
| CANDIDATE-W3B8.md (= B8C.md) | whole-form round 3 (4e214781) and version C of round B8 (33a1b49f); version B (c2902340, CANDIDATE-B8B.md) read AI | a32ae96e |
| CANDIDATE-W4.md | whole-form round 4 (ef7a7947) | d3904a88 |
| CANDIDATE-B9.md | forms round B9 (6313387d) | 1855378e |
| CANDIDATE-B10b.md | G613c back to its B4 wording (B9's read AI alone) | f9d65e7a |
| CANDIDATE-W5.md | whole-form round 5 (a31aba16) | 00dae60f |
| CANDIDATE-FINAL1.md (= GROUPS-HUMANIZED.md until 2026-12-19 21:00) | G608f back to its round-3 wording (round 5's turned the end of the participant agreement AI as a whole) | 3b49557a |
| CANDIDATE-A1.md | his answers of 2026-12-19 on page 7 (Hearthwork-Answers-1219.md, 07d78a95) | 3cca1e6c |
| CANDIDATE-A1C.md | G618 back to its wording and G624's box opened just before the session (Hearthwork-Claude-1219.md, dc50fe47) | 2322a704 |
| CANDIDATE-A2.md | Astra's fix round 1 for the answers (Hearthwork-Answers-1219-Fix1.md, 6dee8d34) | d67266c6 |
| CANDIDATE-A2b.md | G626 no longer repeats G473b's "might as well have left their name in" (Hearthwork-Claude-1219b.md, 3278826f) | 0bda234d |
| CANDIDATE-A3.md (= GROUPS-HUMANIZED.md from 2026-12-19 22:15; the version his whole check read) | G402 back to its wording plus the recording sentence, the captions exception as its own bullet G402a; G444 and G445 back to their A1 wording (fix round 1's read AI alone); the protocol card's G647aa back to its wording, the dropped-call lines in a unit of their own, G647ab (Hearthwork-Claude-1219c.md, f944bf29) | c06a850d |
| CANDIDATE-M1.md | M1: July's claim on ZEGG and Tamera back in G037, with two links (Hearthwork-Claude-1222.md, 5ebb0dd4) | d92a2ecf |
| CANDIDATE-WF1.md | Astra's fix round 1 for the whole check (Hearthwork-Whole-Fix1.md, 2801d312) | 944f1070 |
| CANDIDATE-WF1b.md | G572: Menakem's book "on trauma and race", as July says (Hearthwork-Claude-1222b.md, 0b606397) | 3fd18398 |
| CANDIDATE-WF1c.md | G272 back to its wording before round 1, which read High alone (Hearthwork-Claude-1222c.md, b5c08a4e) | 9c636209 |
| CANDIDATE-WF2.md | Astra's fix round 2 for the whole check (Hearthwork-Whole-Fix2.md, b0fe74d0) | 7160cb1f |
| CANDIDATE-WF2d.md | G564 and G567 back to round 1, G613 back to the wording his whole check read (Hearthwork-Claude-1222d.md, ae31a39f) | 519c6a9d |
| CANDIDATE-WF3.md | Astra's fix round 3: the resource section in the reader's order, G471 cut to a pointer, G613's last sentence (Hearthwork-Whole-Fix3.md, 036f96b5) | 54a4b1ca |
| CANDIDATE-WF4.md (= GROUPS-HUMANIZED.md from 2026-12-22 17:15; the version his check of parts 1 and 3 read) | Astra's fix round 4: the money part and the exercises (Hearthwork-Whole-Fix4.md, eed77a36) | d921f71e |
| CANDIDATE-WF5.md | Astra's fix round 5: G082, G590, G608f, G618b, G618c, G620, G647b (Hearthwork-Whole-Fix5.md, f627adf6) | f9342dcc |
| CANDIDATE-1223.md (= GROUPS-HUMANIZED.md from 2026-12-23 00:55 to 02:57; the version his third check of part 3 read) | G590 back to round 2, G618b cut to July's item with a pointer to G400 to G405, G618c cut (Hearthwork-Claude-1223.md, f36206db) | b2254bab |
| CANDIDATE-WF6.md | Astra's fix round 6: G647b (Hearthwork-Whole-Fix6.md, e94b95fb) | b8fbe265 |
| CANDIDATE-1223b.md | G647c and G648 without the two rules G450 and G451 give in full (Hearthwork-Claude-1223b.md) | bea6315f |
| CANDIDATE-1223c.md | G648 joined into step 7 of G647c (Hearthwork-Claude-1223c.md) | 89d2cdc2 |
| CANDIDATE-1223d.md (= GROUPS-HUMANIZED.md from 2026-12-23 02:57 to 03:20; the version the two final reads read) | step 7 says whose consent it is (Hearthwork-Claude-1223d.md) | f7051880 |
| CANDIDATE-1223e.md | six small fixes after the final reads: G044, G048, G208, G376, G416, G542 (Hearthwork-Claude-1223e.md) | 5f84ac2d |
| CANDIDATE-1223f.md (= GROUPS-HUMANIZED.md from 2026-12-23 03:20 to 04:20; the version page REVIEW-FINAL1 shows) | G352 (Hearthwork-Claude-1223f.md), and the contents list's name for the Guide | 8f81fc92 |
| CANDIDATE-1223g.md (= GROUPS-HUMANIZED.md from 2026-12-23 04:20 to 06:50) | his answers F1 and F3: G101, G135, G402, G608b, G611b (Hearthwork-Joel-1223g.md) | 2269dab2 |
| CANDIDATE.md (= GROUPS-HUMANIZED.md from 2026-12-23 06:50; the text built for innerself.love) | his six approvals D1 to D6 (Hearthwork-Joel-1223h.md, 8b40bde9) | 13eaf3ee |

Every round's checks and results are in `checks/LEDGER.jsonl` and `checks/restore/R-*.json` / `RES-*.json`; the reason for each round is its brief, `manuals/ASTRA-BRIEF-*.md`.
