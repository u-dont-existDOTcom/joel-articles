# Pangram prediction scorecard: neuro de-armoring article

Built by `tools/humanization/pangram_ledger.py build` from `articles/neuro-de-armoring/humanize/pangram-ledger.jsonl` (the ledger, one line per prediction, result and explanation) and the lane's records from before the ledger. A call is right when I said Human and Pangram read the text 100% Human, or I said AI and it didn't. Detector versions are never pooled: Pangram 4.0 and 4.1 read the same text differently. "Always AI" and "always Human" are what saying the same thing every time would have scored.

## By detector version

| version | calls | right | always AI would be | always Human would be | I said Human | Brier (base-rate Brier, calls with a chance) |
|---|---|---|---|---|---|---|
| pangram 4.1, the API (Joel's key, run on his laptop; E218) | 12 | 12 (100%) | 100% | 0% | 0% | 0.019 (base 0.000, 12) |
| pangram 4.1, the API (Joel's key, run on his laptop; E218, E325: at most six paragraphs and 1,200 words) | 39 | 39 (100%) | 100% | 0% | 0% | 0.079 (base 0.000, 39) |
| pangram 4.1, the API (Joel's key, run on his laptop; E218, E325: one paragraph per text, 2026-11-04) | 23 | 20 (87%) | 74% | 26% | 22% | 0.192 (base 0.193, 23) |
| pangram 4.1, the web app (Joel's account and its credits, run by the lane in his Brave through Claude in Chrome; one paragraph per check) | 23 | 19 (83%) | 87% | 13% | 4% | 0.134 (base 0.113, 23) |
| pangram 4.1, the web app (Joel's account and its credits, run by the lane in his Brave through Claude in Chrome; one paragraph per check, or a pair where a paragraph is under the 50-word minimum) | 2 | 2 (100%) | 0% | 100% | 100% | 0.092 (base 0.000, 2) |
| pangram 4.1, the web app: Joel's account, run by the lane in the desktop app's browser pane (E356) | 9 | 8 (89%) | 67% | 33% | 22% | 0.161 (base 0.222, 9) |
| web app, his account | 1 | 0 (0%) | 100% | 0% | 100% | 0.250 (base 0.000, 1) |
| web app, his account, run by the lane in the desktop app's browser pane (E356) | 38 | 34 (89%) | 87% | 13% | 8% | 0.183 (base 0.114, 38) |
| pangram-4.1-substack | 1 | 1 (100%) | 100% | 0% | 0% | 0.000 (base 0.000, 1) |
| Pangram 4.1 (web app) | 21 | 11 (52%) | 48% | 52% | 90% | 0.212 (base 0.249, 21) |
| Pangram 4.1 (web app, his account, in the desktop app's browser pane) | 258 | 189 (73%) | 48% | 52% | 55% | 0.194 (base 0.249, 258) |
| Pangram 4.1 (web app, his account, Claude in Chrome in his browser) | 29 | 22 (76%) | 52% | 48% | 45% | 0.179 (base 0.250, 29) |

## pangram 4.1, the API (Joel's key, run on his laptop; E218)

| window | calls | right | always AI would be | always Human would be | I said Human | Brier (base-rate Brier, calls with a chance) |
|---|---|---|---|---|---|---|
| the latest 50 | 12 | 12 (100%) | 100% | 0% | 0% | 0.019 (base 0.000, 12) |
| the latest 100 | 12 | 12 (100%) | 100% | 0% | 0% | 0.019 (base 0.000, 12) |
| all | 12 | 12 (100%) | 100% | 0% | 0% | 0.019 (base 0.000, 12) |

The boundary mix (what was checked; accuracy differs a lot between a paragraph and a section):

| scope or kind | calls | right | always AI would be | always Human would be | I said Human | Brier (base-rate Brier, calls with a chance) |
|---|---|---|---|---|---|---|
| section | 11 | 11 (100%) | 100% | 0% | 0% | 0.021 (base 0.000, 11) |
| article | 1 | 1 (100%) | 100% | 0% | 0% | 0.000 (base 0.000, 1) |

Calibration:

| my chance of a 100% Human result | calls | mean chance | read Human |
|---|---|---|---|
| 0.0 to 0.2 | 9 | 0.09 | 0% |
| 0.2 to 0.4 | 3 | 0.22 | 0% |

## pangram 4.1, the API (Joel's key, run on his laptop; E218, E325: at most six paragraphs and 1,200 words)

| window | calls | right | always AI would be | always Human would be | I said Human | Brier (base-rate Brier, calls with a chance) |
|---|---|---|---|---|---|---|
| the latest 50 | 39 | 39 (100%) | 100% | 0% | 0% | 0.079 (base 0.000, 39) |
| the latest 100 | 39 | 39 (100%) | 100% | 0% | 0% | 0.079 (base 0.000, 39) |
| all | 39 | 39 (100%) | 100% | 0% | 0% | 0.079 (base 0.000, 39) |

The boundary mix (what was checked; accuracy differs a lot between a paragraph and a section):

| scope or kind | calls | right | always AI would be | always Human would be | I said Human | Brier (base-rate Brier, calls with a chance) |
|---|---|---|---|---|---|---|
| stretch | 34 | 34 (100%) | 100% | 0% | 0% | 0.073 (base 0.000, 34) |
| paragraph | 5 | 5 (100%) | 100% | 0% | 0% | 0.117 (base 0.000, 5) |

Calibration:

| my chance of a 100% Human result | calls | mean chance | read Human |
|---|---|---|---|
| 0.0 to 0.2 | 3 | 0.15 | 0% |
| 0.2 to 0.4 | 34 | 0.27 | 0% |
| 0.4 to 0.6 | 2 | 0.43 | 0% |

## pangram 4.1, the API (Joel's key, run on his laptop; E218, E325: one paragraph per text, 2026-11-04)

| window | calls | right | always AI would be | always Human would be | I said Human | Brier (base-rate Brier, calls with a chance) |
|---|---|---|---|---|---|---|
| the latest 50 | 23 | 20 (87%) | 74% | 26% | 22% | 0.192 (base 0.193, 23) |
| the latest 100 | 23 | 20 (87%) | 74% | 26% | 22% | 0.192 (base 0.193, 23) |
| all | 23 | 20 (87%) | 74% | 26% | 22% | 0.192 (base 0.193, 23) |

The boundary mix (what was checked; accuracy differs a lot between a paragraph and a section):

| scope or kind | calls | right | always AI would be | always Human would be | I said Human | Brier (base-rate Brier, calls with a chance) |
|---|---|---|---|---|---|---|
| paragraph | 23 | 20 (87%) | 74% | 26% | 22% | 0.192 (base 0.193, 23) |

Calibration:

| my chance of a 100% Human result | calls | mean chance | read Human |
|---|---|---|---|
| 0.2 to 0.4 | 9 | 0.32 | 22% |
| 0.4 to 0.6 | 14 | 0.48 | 29% |
| 0.6 to 0.8 | 3 | 0.60 | 67% |

## pangram 4.1, the web app (Joel's account and its credits, run by the lane in his Brave through Claude in Chrome; one paragraph per check)

| window | calls | right | always AI would be | always Human would be | I said Human | Brier (base-rate Brier, calls with a chance) |
|---|---|---|---|---|---|---|
| the latest 50 | 23 | 19 (83%) | 87% | 13% | 4% | 0.134 (base 0.113, 23) |
| the latest 100 | 23 | 19 (83%) | 87% | 13% | 4% | 0.134 (base 0.113, 23) |
| all | 23 | 19 (83%) | 87% | 13% | 4% | 0.134 (base 0.113, 23) |

The boundary mix (what was checked; accuracy differs a lot between a paragraph and a section):

| scope or kind | calls | right | always AI would be | always Human would be | I said Human | Brier (base-rate Brier, calls with a chance) |
|---|---|---|---|---|---|---|
| paragraph | 23 | 19 (83%) | 87% | 13% | 4% | 0.134 (base 0.113, 23) |

Calibration:

| my chance of a 100% Human result | calls | mean chance | read Human |
|---|---|---|---|
| 0.2 to 0.4 | 19 | 0.29 | 5% |
| 0.4 to 0.6 | 4 | 0.49 | 50% |
| 0.6 to 0.8 | 1 | 0.60 | 0% |

## pangram 4.1, the web app (Joel's account and its credits, run by the lane in his Brave through Claude in Chrome; one paragraph per check, or a pair where a paragraph is under the 50-word minimum)

| window | calls | right | always AI would be | always Human would be | I said Human | Brier (base-rate Brier, calls with a chance) |
|---|---|---|---|---|---|---|
| the latest 50 | 2 | 2 (100%) | 0% | 100% | 100% | 0.092 (base 0.000, 2) |
| the latest 100 | 2 | 2 (100%) | 0% | 100% | 100% | 0.092 (base 0.000, 2) |
| all | 2 | 2 (100%) | 0% | 100% | 100% | 0.092 (base 0.000, 2) |

The boundary mix (what was checked; accuracy differs a lot between a paragraph and a section):

| scope or kind | calls | right | always AI would be | always Human would be | I said Human | Brier (base-rate Brier, calls with a chance) |
|---|---|---|---|---|---|---|
| paragraph | 1 | 1 (100%) | 0% | 100% | 100% | 0.062 (base 0.000, 1) |
| pair | 1 | 1 (100%) | 0% | 100% | 100% | 0.122 (base 0.000, 1) |

Calibration:

| my chance of a 100% Human result | calls | mean chance | read Human |
|---|---|---|---|
| 0.6 to 0.8 | 2 | 0.70 | 100% |

## pangram 4.1, the web app: Joel's account, run by the lane in the desktop app's browser pane (E356)

| window | calls | right | always AI would be | always Human would be | I said Human | Brier (base-rate Brier, calls with a chance) |
|---|---|---|---|---|---|---|
| the latest 50 | 9 | 8 (89%) | 67% | 33% | 22% | 0.161 (base 0.222, 9) |
| the latest 100 | 9 | 8 (89%) | 67% | 33% | 22% | 0.161 (base 0.222, 9) |
| all | 9 | 8 (89%) | 67% | 33% | 22% | 0.161 (base 0.222, 9) |

The boundary mix (what was checked; accuracy differs a lot between a paragraph and a section):

| scope or kind | calls | right | always AI would be | always Human would be | I said Human | Brier (base-rate Brier, calls with a chance) |
|---|---|---|---|---|---|---|
| paragraph | 9 | 8 (89%) | 67% | 33% | 22% | 0.161 (base 0.222, 9) |

Calibration:

| my chance of a 100% Human result | calls | mean chance | read Human |
|---|---|---|---|
| 0.2 to 0.4 | 3 | 0.35 | 33% |
| 0.4 to 0.6 | 4 | 0.41 | 0% |
| 0.6 to 0.8 | 1 | 0.75 | 100% |
| 0.8 to 1.0 | 1 | 0.80 | 100% |

## web app, his account

| window | calls | right | always AI would be | always Human would be | I said Human | Brier (base-rate Brier, calls with a chance) |
|---|---|---|---|---|---|---|
| the latest 50 | 1 | 0 (0%) | 100% | 0% | 100% | 0.250 (base 0.000, 1) |
| the latest 100 | 1 | 0 (0%) | 100% | 0% | 100% | 0.250 (base 0.000, 1) |
| all | 1 | 0 (0%) | 100% | 0% | 100% | 0.250 (base 0.000, 1) |

The boundary mix (what was checked; accuracy differs a lot between a paragraph and a section):

| scope or kind | calls | right | always AI would be | always Human would be | I said Human | Brier (base-rate Brier, calls with a chance) |
|---|---|---|---|---|---|---|
| paragraph | 1 | 0 (0%) | 100% | 0% | 100% | 0.250 (base 0.000, 1) |

Calibration:

| my chance of a 100% Human result | calls | mean chance | read Human |
|---|---|---|---|
| 0.4 to 0.6 | 1 | 0.50 | 0% |

## web app, his account, run by the lane in the desktop app's browser pane (E356)

| window | calls | right | always AI would be | always Human would be | I said Human | Brier (base-rate Brier, calls with a chance) |
|---|---|---|---|---|---|---|
| the latest 50 | 38 | 34 (89%) | 87% | 13% | 8% | 0.183 (base 0.114, 38) |
| the latest 100 | 38 | 34 (89%) | 87% | 13% | 8% | 0.183 (base 0.114, 38) |
| all | 38 | 34 (89%) | 87% | 13% | 8% | 0.183 (base 0.114, 38) |

The boundary mix (what was checked; accuracy differs a lot between a paragraph and a section):

| scope or kind | calls | right | always AI would be | always Human would be | I said Human | Brier (base-rate Brier, calls with a chance) |
|---|---|---|---|---|---|---|
| paragraph | 30 | 27 (90%) | 87% | 13% | 10% | 0.181 (base 0.116, 30) |
| pair | 7 | 7 (100%) | 100% | 0% | 0% | 0.161 (base 0.000, 7) |
| stretch | 1 | 0 (0%) | 0% | 100% | 0% | 0.423 (base 0.000, 1) |

Calibration:

| my chance of a 100% Human result | calls | mean chance | read Human |
|---|---|---|---|
| 0.2 to 0.4 | 3 | 0.35 | 33% |
| 0.4 to 0.6 | 33 | 0.42 | 6% |
| 0.8 to 1.0 | 2 | 0.80 | 100% |

## pangram-4.1-substack

| window | calls | right | always AI would be | always Human would be | I said Human | Brier (base-rate Brier, calls with a chance) |
|---|---|---|---|---|---|---|
| the latest 50 | 1 | 1 (100%) | 100% | 0% | 0% | 0.000 (base 0.000, 1) |
| the latest 100 | 1 | 1 (100%) | 100% | 0% | 0% | 0.000 (base 0.000, 1) |
| all | 1 | 1 (100%) | 100% | 0% | 0% | 0.000 (base 0.000, 1) |

The boundary mix (what was checked; accuracy differs a lot between a paragraph and a section):

| scope or kind | calls | right | always AI would be | always Human would be | I said Human | Brier (base-rate Brier, calls with a chance) |
|---|---|---|---|---|---|---|
| article | 1 | 1 (100%) | 100% | 0% | 0% | 0.000 (base 0.000, 1) |

Calibration:

| my chance of a 100% Human result | calls | mean chance | read Human |
|---|---|---|---|
| 0.0 to 0.2 | 1 | 0.01 | 0% |

## Pangram 4.1 (web app)

| window | calls | right | always AI would be | always Human would be | I said Human | Brier (base-rate Brier, calls with a chance) |
|---|---|---|---|---|---|---|
| the latest 50 | 21 | 11 (52%) | 48% | 52% | 90% | 0.212 (base 0.249, 21) |
| the latest 100 | 21 | 11 (52%) | 48% | 52% | 90% | 0.212 (base 0.249, 21) |
| all | 21 | 11 (52%) | 48% | 52% | 90% | 0.212 (base 0.249, 21) |

The boundary mix (what was checked; accuracy differs a lot between a paragraph and a section):

| scope or kind | calls | right | always AI would be | always Human would be | I said Human | Brier (base-rate Brier, calls with a chance) |
|---|---|---|---|---|---|---|
| paragraph | 19 | 11 (58%) | 42% | 58% | 89% | 0.205 (base 0.244, 19) |
| pair | 2 | 0 (0%) | 100% | 0% | 100% | 0.276 (base 0.000, 2) |

Calibration:

| my chance of a 100% Human result | calls | mean chance | read Human |
|---|---|---|---|
| 0.4 to 0.6 | 18 | 0.52 | 44% |
| 0.6 to 0.8 | 3 | 0.60 | 100% |
| 0.8 to 1.0 | 3 | 0.83 | 100% |

## Pangram 4.1 (web app, his account, in the desktop app's browser pane)

| window | calls | right | always AI would be | always Human would be | I said Human | Brier (base-rate Brier, calls with a chance) |
|---|---|---|---|---|---|---|
| the latest 50 | 50 | 25 (50%) | 56% | 44% | 26% | 0.252 (base 0.246, 50) |
| the latest 100 | 100 | 66 (66%) | 69% | 31% | 17% | 0.204 (base 0.214, 100) |
| all | 258 | 189 (73%) | 48% | 52% | 55% | 0.194 (base 0.249, 258) |

The boundary mix (what was checked; accuracy differs a lot between a paragraph and a section):

| scope or kind | calls | right | always AI would be | always Human would be | I said Human | Brier (base-rate Brier, calls with a chance) |
|---|---|---|---|---|---|---|
| paragraph | 196 | 145 (74%) | 53% | 47% | 50% | 0.186 (base 0.249, 196) |
| pair | 51 | 36 (71%) | 33% | 67% | 65% | 0.221 (base 0.222, 51) |
| section | 9 | 8 (89%) | 11% | 89% | 100% | 0.187 (base 0.099, 9) |
| stretch | 2 | 0 (0%) | 100% | 0% | 100% | 0.305 (base 0.000, 2) |

Calibration:

| my chance of a 100% Human result | calls | mean chance | read Human |
|---|---|---|---|
| 0.2 to 0.4 | 50 | 0.32 | 6% |
| 0.4 to 0.6 | 159 | 0.49 | 55% |
| 0.6 to 0.8 | 73 | 0.66 | 79% |
| 0.8 to 1.0 | 6 | 0.81 | 100% |

## Pangram 4.1 (web app, his account, Claude in Chrome in his browser)

| window | calls | right | always AI would be | always Human would be | I said Human | Brier (base-rate Brier, calls with a chance) |
|---|---|---|---|---|---|---|
| the latest 50 | 29 | 22 (76%) | 52% | 48% | 45% | 0.179 (base 0.250, 29) |
| the latest 100 | 29 | 22 (76%) | 52% | 48% | 45% | 0.179 (base 0.250, 29) |
| all | 29 | 22 (76%) | 52% | 48% | 45% | 0.179 (base 0.250, 29) |

The boundary mix (what was checked; accuracy differs a lot between a paragraph and a section):

| scope or kind | calls | right | always AI would be | always Human would be | I said Human | Brier (base-rate Brier, calls with a chance) |
|---|---|---|---|---|---|---|
| paragraph | 22 | 18 (82%) | 45% | 55% | 55% | 0.155 (base 0.248, 22) |
| pair | 7 | 4 (57%) | 71% | 29% | 14% | 0.256 (base 0.204, 7) |

Calibration:

| my chance of a 100% Human result | calls | mean chance | read Human |
|---|---|---|---|
| 0.2 to 0.4 | 11 | 0.27 | 18% |
| 0.4 to 0.6 | 13 | 0.49 | 54% |
| 0.6 to 0.8 | 6 | 0.65 | 100% |
| 0.8 to 1.0 | 1 | 0.80 | 100% |

## Misses since the ledger (99)

| cause | misses |
|---|---|
| not explained yet | 58 |
| shape | 19 |
| register | 4 |
| context | 2 |
| the fix outweighed the tells I named | 2 |
| the panel's fixes worked better than I expected | 1 |
| my changes to try 5's Medium and Low sentences read AI | 1 |
| another family's writer changed the build | 1 |
| ambiguity | 1 |
| my additions made his rough paragraph tidy | 1 |
| the stop sign echoed the first sentence; a declining opening | 1 |
| a crisp stop sign in place of his slack ending | 1 |
| the paragraph split into windows; four changes at once | 1 |
| two small changes weakened his first sentence | 1 |
| his line alone still weakened his opening | 1 |
| a tell I underweighted: a repeat | 1 |
| the attached sentence changes the whole pair's reading | 1 |
| an added clause split the near miss's window | 1 |
| a tell the read named that I kept: the doubt said twice | 1 |

The latest:

| check | lineage, try | said | read | cause |
|---|---|---|---|---|
| [p118](https://www.pangram.com/history/ea463dbd-9e9d-4090-8b8b-660a540b3f62) | neuro-de-armoring/SWEEP-P118, 1 | AI | Human | **not explained yet** |
| [p120-pair](https://www.pangram.com/history/2863e88b-ac67-4c6d-a937-dcae03a902f4) | neuro-de-armoring/SWEEP-PAIR-120-121, 1 | AI | Human | **not explained yet** |
| [p121](https://www.pangram.com/history/2f0800e9-185f-437b-86b6-654460c75511) | neuro-de-armoring/SWEEP-P121, 1 | AI | Human | **not explained yet** |
| [p122](https://www.pangram.com/history/95d43036-994e-4306-ab7c-91d319799355) | neuro-de-armoring/SWEEP-P122, 1 | AI | Human | **not explained yet** |
| [p123-pair](https://www.pangram.com/history/dfcc5335-3ad1-41cc-8483-f851f916c9f4) | neuro-de-armoring/SWEEP-PAIR-123-124, 1 | AI | Human | **not explained yet** |
| [p129-pair](https://www.pangram.com/history/746d6bb8-b9eb-4c04-b7a5-1427f670630b) | neuro-de-armoring/SWEEP-PAIR-129-130, 1 | AI | Human | **not explained yet** |
| [p135-pair](https://www.pangram.com/history/2cd3473d-227c-4c94-aee8-3b789e32f2d1) | neuro-de-armoring/SWEEP-PAIR-135-136, 1 | AI | Human | **not explained yet** |
| [p39a](https://www.pangram.com/history/3f1f488c-50f1-41df-892d-573a78a6ba01) | neuro-de-armoring/B050-a, 1 | Human | AI or mixed | **not explained yet** |
| [p39b](https://www.pangram.com/history/2fb6a59b-7852-42e1-b598-f01951f5a2d6) | neuro-de-armoring/B050-b, 1 | Human | AI or mixed | **not explained yet** |
| [p39c](https://www.pangram.com/history/998df707-e5dc-42a3-b35a-7ad0bff756cd) | neuro-de-armoring/B050-c, 1 | Human | AI or mixed | **not explained yet** |
| [p41f-pair](https://www.pangram.com/history/e415d881-4337-4897-b38e-9be85dd6fdf1) | neuro-de-armoring/PAIR-41-42-f, 1 | Human | AI or mixed | **not explained yet** |
| [p39n](https://www.pangram.com/history/c5944994-164e-4427-b255-9841bdce4371) | neuro-de-armoring/B050-n, 1 | Human | AI or mixed | **not explained yet** |
| [p39o](https://www.pangram.com/history/495b0516-a357-4bb6-8f10-c7650d553ad5) | neuro-de-armoring/B050-o, 1 | Human | AI or mixed | **not explained yet** |
| [p39p](https://www.pangram.com/history/94983d0d-d027-4db7-a318-14b68426bb93) | neuro-de-armoring/B050-p, 1 | Human | AI or mixed | **not explained yet** |
| [p39r](https://www.pangram.com/history/1bb6728e-a441-4ff6-ae4a-7516b2708041) | neuro-de-armoring/B050-r, 1 | Human | AI or mixed | **not explained yet** |

## Lineages still open (tries used of the cap)

| lineage | scope | tries | last read |
|---|---|---|---|
| ND1102-01 | section | 1 of 2 | Mixed |
| ND1102-02 | section | 1 of 2 | Mixed |
| ND1102-03 | section | 1 of 2 | Mixed |
| ND1102-04 | section | 2 of 2 | Mixed |
| ND1102-05 | section | 1 of 2 | AI |
| ND1102-06 | section | 1 of 2 | AI |
| ND1102-07 | section | 1 of 2 | Mixed |
| ND1102-08 | section | 1 of 2 | Mixed |
| ND1102-09 | section | 1 of 2 | Mixed |
| ND1102-10 | section | 1 of 2 | Mixed |
| ND1102-whole | article | 1 of 2 | Mixed |
| ND1103-S02a | stretch | 2 of 2 | Mixed |
| ND1103-S02b | stretch | 2 of 2 | AI |
| ND1103-S01a | stretch | 1 of 2 | Mixed |
| ND1103-S01b | stretch | 1 of 2 | AI |
| ND1103-S03c | stretch | 1 of 2 | AI |
| ND1103-S04a | stretch | 1 of 2 | Mixed |
| ND1103-S04b | stretch | 1 of 2 | Mixed |
| ND1103-S04c | stretch | 1 of 2 | AI |
| ND1103-S05a | stretch | 1 of 2 | AI |
| ND1103-S05b | stretch | 1 of 2 | AI |
| ND1103-S07a | stretch | 1 of 2 | AI |
| ND1103-S07b | stretch | 1 of 2 | AI |
| ND1103-S08a | stretch | 1 of 2 | AI |
| ND1103-S08b | stretch | 1 of 2 | AI |
| ND1103-S08c | stretch | 1 of 2 | AI |
| ND1103-S08d | stretch | 1 of 2 | Mixed |
| ND1103-S09a | stretch | 1 of 2 | AI |
| ND1103-S09b | stretch | 1 of 2 | Mixed |
| ND1103-S09c | stretch | 1 of 2 | Mixed |
| ND1103-S10a | stretch | 1 of 2 | AI |
| ND1103-S10b | stretch | 1 of 2 | Mixed |
| ND1103-S10c | stretch | 1 of 2 | AI |
| ND1103-S03a | stretch | 1 of 2 | AI |
| ND1103-S03b | stretch | 1 of 2 | Mixed |
| ND1103-S06a | stretch | 1 of 2 | AI |
| ND1103-S06b | stretch | 1 of 2 | AI |
| ND1103-X15 | paragraph | 1 of 10 | Mixed |
| ND1103-R2V1 | stretch | 2 of 2 | AI |
| ND1103-R2V2 | stretch | 2 of 2 | AI |
| ND1103-R2V3 | stretch | 2 of 2 | Mixed |
| ND1103-P016 | paragraph | 1 of 10 | AI |
| ND1103-P017 | paragraph | 2 of 10 | AI |
| ND1103-P085 | paragraph | 1 of 10 | AI |
| ND1104-B082 | paragraph | 6 of 10 | Mixed |
| ND1104-B083b | paragraph | 2 of 10 | AI |
| ND1104-B085 | paragraph | 3 of 10 | AI |
| ND1104-B086 | paragraph | 3 of 10 | Mixed |
| ND1104-B088 | paragraph | 3 of 10 | Mixed |
| ND1104-B089 | paragraph | 3 of 10 | AI |
| ND1104-B090 | paragraph | 2 of 10 | AI |
| ND1104-B091 | paragraph | 3 of 10 | AI |
| ND1104-whole | article | 1 of unlimited (Substack) | pending |
| ND1104-B092 | paragraph | 5 of 10 | AI |
| ND1105-B098-100 | paragraph | 3 of 10 | Mixed |
| ND1105-B095-096 | paragraph | 3 of 10 | AI |
| neuro-de-armoring/section-c-dynorphin | paragraph | 1 of 10 | AI |
| ND1106-whole | article | 1 of unlimited (Substack) | Mixed |
| neuro-de-armoring/P025 | paragraph | 4 of 10 | AI |
| neuro-de-armoring/P026 | paragraph | 5 of 10 | Mixed |
| neuro-de-armoring/P027 | paragraph | 1 of 10 | AI |
| neuro-de-armoring/PAIR-027-028 | pair | 5 of 10 | AI |
| neuro-de-armoring/P020 | paragraph | 3 of 10 | AI |
| neuro-de-armoring/PAIR-020-021 | pair | 2 of 10 | AI |
| neuro-de-armoring/B038 | paragraph | 5 of 10 | AI |
| neuro-de-armoring/B043 | paragraph | 7 of 10 | AI |
| neuro-de-armoring/B044 | paragraph | 7 of 10 | AI |
| neuro-de-armoring/B037 | paragraph | 2 of 10 | AI |
| neuro-de-armoring/B039 | paragraph | 6 of 10 | Mixed |
| neuro-de-armoring/PAIR-040-041 | pair | 2 of 10 | AI |
| neuro-de-armoring/B048-his | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/B054-sc54 | paragraph | 3 of 10 | Mixed |
| neuro-de-armoring/W-LMA | paragraph | 5 of 10 | AI |
| neuro-de-armoring/W-AGM | paragraph | 3 of 10 | AI |
| neuro-de-armoring/W-LMA-blind (replay x1124b) | paragraph | 1 of 10 | AI |
| neuro-de-armoring/W-AGM-blind (replay x1124b) | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/W-ISO | paragraph | 3 of 10 | AI |
| neuro-de-armoring/PAIR-ISO-RULE | pair | 2 of 10 | AI |
| neuro-de-armoring/PAIR-COG-PROJ | pair | 4 of 10 | Mixed |
| neuro-de-armoring/W-AGMINTRO | paragraph | 3 of 10 | AI |
| neuro-de-armoring/W-HTPTOP | paragraph | 3 of 10 | AI |
| neuro-de-armoring/W-ISO-blind (x1126a) | paragraph | 1 of 10 | AI |
| neuro-de-armoring/W-AGMINTRO-blind (x1126a) | paragraph | 1 of 10 | AI |
| neuro-de-armoring/W-HTPTOP-blind (x1126a) | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/STRETCH-RULE-AGM | stretch | 2 of 2 | Mixed |
| neuro-de-armoring/W-LMA-73a | paragraph | 4 of 10 | Mixed |
| neuro-de-armoring/W-LMA-73A-blind (replay x1127a) | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/B040 | paragraph | 4 of 10 | Mixed |
| neuro-de-armoring/B041 | paragraph | 4 of 10 | Mixed |
| neuro-de-armoring/B039-wB | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/B039-wC | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/B040-wC | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/B041-wB | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/B043-wB | paragraph | 1 of 10 | AI |
| neuro-de-armoring/B043-wC | paragraph | 1 of 10 | AI |
| neuro-de-armoring/B044-wB | paragraph | 1 of 10 | AI |
| neuro-de-armoring/B044-wC | paragraph | 1 of 10 | AI |
| neuro-de-armoring/B040-m | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/B040-w2A | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/B040-w2C | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/B039-w2A | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/B039-w2B | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/B039-w2C | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/B043-w2A | paragraph | 1 of 10 | AI |
| neuro-de-armoring/B043-w2B | paragraph | 1 of 10 | AI |
| neuro-de-armoring/B043-w2D | paragraph | 1 of 10 | AI |
| neuro-de-armoring/B044-w2A | paragraph | 1 of 10 | AI |
| neuro-de-armoring/B044-w2B | paragraph | 1 of 10 | AI |
| neuro-de-armoring/B044-w2C | paragraph | 1 of 10 | AI |
| neuro-de-armoring/B044-w2D | paragraph | 1 of 10 | AI |
| neuro-de-armoring/B043-diag | paragraph | 1 of 10 | AI |
| neuro-de-armoring/B044-diag | paragraph | 1 of 10 | AI |
| neuro-de-armoring/B044-names1 | paragraph | 1 of 10 | AI |
| neuro-de-armoring/B044-names2 | paragraph | 1 of 10 | AI |
| neuro-de-armoring/B043-names1 | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/B043-names2 | paragraph | 1 of 10 | AI |
| neuro-de-armoring/B039-names1 | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/B044-v | paragraph | 1 of 10 | AI |
| neuro-de-armoring/B043-v | paragraph | 1 of 10 | AI |
| neuro-de-armoring/B039-v | paragraph | 1 of 10 | AI |
| neuro-de-armoring/SWEEP-P035 | paragraph | 1 of 10 | AI |
| neuro-de-armoring/SWEEP-PAIR-047-048 | pair | 1 of 10 | AI |
| neuro-de-armoring/SWEEP-P052 | paragraph | 1 of 10 | AI |
| neuro-de-armoring/SWEEP-P073 | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/SWEEP-P074 | paragraph | 1 of 10 | AI |
| neuro-de-armoring/SWEEP-PAIR-076-077 | pair | 1 of 10 | Mixed |
| neuro-de-armoring/SWEEP-P077 | paragraph | 1 of 10 | AI |
| neuro-de-armoring/SWEEP-PAIR-084-085 | pair | 1 of 10 | AI |
| neuro-de-armoring/SWEEP-PAIR-087-088 | pair | 1 of 10 | AI |
| neuro-de-armoring/SWEEP-PAIR-088-089 | pair | 1 of 10 | AI |
| neuro-de-armoring/SWEEP-P092 | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/SWEEP-PAIR-096-097 | pair | 1 of 10 | AI |
| neuro-de-armoring/SWEEP-P097 | paragraph | 1 of 10 | AI |
| neuro-de-armoring/SWEEP-PAIR-097-098 | pair | 1 of 10 | AI |
| neuro-de-armoring/SWEEP-PAIR-109-110 | pair | 1 of 10 | AI |
| neuro-de-armoring/SWEEP-P117 | paragraph | 1 of 10 | AI |
| neuro-de-armoring/SWEEP-P125 | paragraph | 1 of 10 | AI |
| neuro-de-armoring/SWEEP-PAIR-126-127 | pair | 1 of 10 | AI |
| neuro-de-armoring/SWEEP-PAIR-127-128 | pair | 1 of 10 | AI |
| neuro-de-armoring/SWEEP-P131 | paragraph | 1 of 10 | AI |
| neuro-de-armoring/SWEEP-P133 | paragraph | 1 of 10 | AI |
| neuro-de-armoring/SWEEP-P134 | paragraph | 1 of 10 | AI |
| neuro-de-armoring/B050-a | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/B050-b | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/B050-c | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/PAIR-41-42-f | pair | 1 of 10 | Mixed |
| neuro-de-armoring/B050-n | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/B050-o | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/B050-p | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/B050-r | paragraph | 1 of 10 | Mixed |

