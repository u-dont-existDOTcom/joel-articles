# Turn 99 (his message of 2026-12-05 02:17 local): his B291 and B293, and his rules applied to every paragraph still AI

His message and what each of his changes fixed: [HIS-MESSAGE-20261205-0217.md](HIS-MESSAGE-20261205-0217.md). The rule: R-doer in the tree; the audit: [clause_audit_brief.md](../../../../tools/humanization/clause_audit_brief.md); the lesson: [2026-12-05-0217-bad-trips.md](../../../../docs/lessons/2026-12-05-0217-bad-trips.md).

The Pangram API key on his laptop ran out of credits this turn (HTTP 402), so every check below went through the web app in the built-in browser, with his account's credits. The web app needs 50 words, so a rewrite under 50 words was checked with a neighbour, named below.

## His two, in

| Block | Pangram |
|---|---|
| B291 (his, 84 words) | Human 0%, one window ([15a8c40e](https://www.pangram.com/history/15a8c40e-9f15-48d0-921f-0246384f9caa)) |
| B293 (his, 46 words) | Human 0%, one window ([29f98727](https://www.pangram.com/history/29f98727-75d4-4f28-8e87-0bbaa0acce80)) |

## The blind test (lesson romance-2026-11-22h)

A fresh Fable writer, given the section as it stood before his fix and the clause audit with every example from B291 and B293 swapped out ([its brief](blind-h99/BRIEF-CLAUSE-AUDIT-BLIND.md), [its tables and rewrites](blind-h99/WRITER.md)):

| Block | Result | Where it falls short of his |
|---|---|---|
| B291 | **Human High 135** ([6d5061ec](https://www.pangram.com/history/6d5061ec-ffad-405d-87d9-88d4391e217b)) | 128 words to his 84; it adds "after you've tried lines like these" and reads "philosophy" as "what God wants", which the section supports but he didn't need |
| B293 | AI Low 16, Medium 26, High 50 ([22913f7a](https://www.pangram.com/history/22913f7a-006f-48d5-bc7d-5624a8a39245)) | it split the packed sentence but kept the redundancy he named: "medical or mental-health help from people who know how to de-escalate" beside "crisis-trained responders or EMS"; the audit's item 5 was in its brief and it missed it |

1 of 2 Human High. The neuro lane's blind test of lessons stated as rules was 0 of 20; this is the first blind rewrite in either lane to read Human High from the lessons alone.

## Round 1: the clause audit, applied by me to the 24 paragraphs of model text still below High

Every paragraph rewritten from the audit (doer, object, link, no repeat, no packed sentence), his locked words untouched (`make_h99.py`, texts `TEST-*ca.txt`).

| Result | Blocks |
|---|---|
| Human High | B95 (with the naloxone paragraph, [7baf5885](https://www.pangram.com/history/7baf5885-fed9-4772-97d5-c6b1fbb8aa59)), B97 (with its heading, [03f7dec0](https://www.pangram.com/history/03f7dec0-52f7-4f65-bb55-6c79e2361a32)), B336 (with the Bypassing sentence, [171e8b63](https://www.pangram.com/history/171e8b63-621a-423e-aea8-f564189a65d4)) |
| Human, a window below High | B82 (High 62 / Medium 20 / Low 33 with the Zendo paragraph), B282 (Medium 17 / High 32 / Medium 6), R27-PFA2 (High 38 / Low 33), B387 (High 23 / Medium 33 / Low 27), B324 (High 23 / Medium 8 / Low 4 / Low 21) |
| Still AI | B83, B87, B144, B258, B272, B278, B289, B321, B327, B337, B399, B406, B408, B409, B428, B429 |

3 of 24 Human High; 5 more moved from AI to Human with a window below High.

## Round 2: a fresh writer for each paragraph round 1 left AI

Four Fable writers, four paragraphs each, the full audit with his B291 and B293 as its examples, told to write each sentence from the audit table rather than edit the old one in place ([briefs and tables](writers-h99/)):

| Result | Blocks |
|---|---|
| Human High | B321 ([3298cc9f](https://www.pangram.com/history/3298cc9f-a5a4-4701-b8dd-383a50cf96f5)), B337 (with my B336, [033f2d6e](https://www.pangram.com/history/033f2d6e-e536-484c-ad13-ef12cfbb88a2)), B409 ([790e075a](https://www.pangram.com/history/790e075a-81dc-47ec-8442-48798110e389)) |
| Human, a window below High | B87 (Medium 19 / High 20 / Medium 28) |
| Still AI | B83, B144, B258, B272, B278, B289, B327, B399, B406, B408, B428, B429 |

3 of 16 Human High.

## My second tries on round 1's near misses: all worse or no better

B82 (AI Medium 32 on the sentence I changed), R27-PFA2 (AI), B282 (unchanged, Medium 25 / High 26 / Medium 7), B387 (Medium 23 / Low 37 / Low 29), B324 (Low 38). What I added to sound casual ("definitely don't", "that little one", "blissed out", "don't just sit there silently") read AI.

## Second checks of the winners, with other neighbours from their sections

| Block | Second check | Fate |
|---|---|---|
| B95 | Human High 85 with the heading and paragraph after it ([10cacc1b](https://www.pangram.com/history/10cacc1b-ef7e-40fe-8233-1d6a54039b27)) | **in** |
| B336 | Human High 90 with the two paragraphs before it ([0e4043db](https://www.pangram.com/history/0e4043db-ee70-44e5-8bc1-ae933c428cc3)) | **in** |
| B97 | its list read **AI High 53** inside the section's 583 words ([527d1c24](https://www.pangram.com/history/527d1c24-ecc0-4696-88e1-fc2890c8bff3)) | not in |
| B321 | Human High 121 with the paragraph before it ([956e1e3c](https://www.pangram.com/history/956e1e3c-42fc-4407-af67-07f80dfc56c0)) | **in** |
| B337 | Human High 137 with the heading and paragraph after it ([13e115e9](https://www.pangram.com/history/13e115e9-9f77-46fc-b6d9-9d0c195512d0)) | **in** |
| B409 | Human Medium 8 (its new first sentence, "What you saw may matter deeply to you.") and High 85, with the heading and paragraph after it ([e39e8a03](https://www.pangram.com/history/e39e8a03-aff5-4004-875c-c8b162d3ee45)) | not in |

So four of mine went in this turn (B95, B336, B321, B337, put in by `apply_h99b.py`), with his B291 and B293.

## What the numbers say

- His three rules are necessary and not enough by themselves. Applied by me, they moved 3 of 24 to High and 5 more to Human; my own rewrites kept each paragraph's skeleton (the same sentences in the same order, the same items, many of the same words), which is the explanation recorded for the misses.
- The one rewrite that read High from scratch (the blind B291) was written sentence by sentence from the audit table and tied to the scene of its section. Fresh writers given that instruction moved 3 of 16 more.
- So the paragraphs left are not fixed by any rule I have written down yet. What the 12 that stayed AI through both rounds share is the next thing to find; his own fix of one of them would show it fastest.
