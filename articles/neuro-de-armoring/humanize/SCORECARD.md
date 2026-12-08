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
| Pangram 4.1 (web app, his account, in the desktop app's browser pane) | 844 | 595 (70%) | 54% | 46% | 46% | 0.213 (base 0.248, 844) |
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
| the latest 50 | 50 | 30 (60%) | 40% | 60% | 96% | 0.253 (base 0.240, 50) |
| the latest 100 | 100 | 66 (66%) | 51% | 49% | 75% | 0.225 (base 0.250, 100) |
| all | 844 | 595 (70%) | 54% | 46% | 46% | 0.213 (base 0.248, 844) |

The boundary mix (what was checked; accuracy differs a lot between a paragraph and a section):

| scope or kind | calls | right | always AI would be | always Human would be | I said Human | Brier (base-rate Brier, calls with a chance) |
|---|---|---|---|---|---|---|
| paragraph | 576 | 403 (70%) | 53% | 47% | 44% | 0.215 (base 0.249, 576) |
| pair | 134 | 92 (69%) | 51% | 49% | 52% | 0.220 (base 0.250, 134) |
| section | 49 | 37 (76%) | 49% | 51% | 67% | 0.209 (base 0.250, 49) |
| stretch | 85 | 63 (74%) | 66% | 34% | 41% | 0.192 (base 0.225, 85) |

Calibration:

| my chance of a 100% Human result | calls | mean chance | read Human |
|---|---|---|---|
| 0.0 to 0.2 | 1 | 0.15 | 0% |
| 0.2 to 0.4 | 214 | 0.31 | 26% |
| 0.4 to 0.6 | 565 | 0.48 | 48% |
| 0.6 to 0.8 | 127 | 0.64 | 80% |
| 0.8 to 1.0 | 14 | 0.83 | 100% |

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

## Misses since the ledger (279)

| cause | misses |
|---|---|
| not explained yet | 223 |
| shape | 31 |
| register | 7 |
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
| [mSulfB](https://www.pangram.com/history/3efdf57c-85e9-42c6-88a0-b1bca1ab0068) | neuro-de-armoring/SHIELD-SULF-X1208B, 2 | Human | AI or mixed | **not explained yet** |
| [mSource3](https://www.pangram.com/history/90622d9e-2270-4cc0-9183-8e881e0a2b51) | neuro-de-armoring/SHIELD-SOURCE-X1208B, 3 | Human | AI or mixed | **not explained yet** |
| [mSalt](https://www.pangram.com/history/b7930afd-02ac-429b-81cd-001fe0e13731) | neuro-de-armoring/SHIELD-SALT-X1208B, 1 | AI | Human | **not explained yet** |
| [mAft3](https://www.pangram.com/history/fae58459-7cda-42df-b36d-5e925c27955f) | neuro-de-armoring/AFTERMATH-X1208B, 3 | Human | AI or mixed | **not explained yet** |
| [kDS1](https://www.pangram.com/history/d93d1a3c-7510-437f-bc8f-2c978139d3e5) | neuro-de-armoring/DSERINE-ADV-X1208D, 1 | Human | AI or mixed | shape |
| [kST2](https://www.pangram.com/history/7f2060db-54a4-46a8-991d-1df23aa4bff0) | neuro-de-armoring/W37-STATE-X1208D, 2 | Human | AI or mixed | **not explained yet** |
| [kDS3a](https://www.pangram.com/history/6ccd702f-f8bb-421f-bf6a-9f5d4cdf7f0c) | neuro-de-armoring/DSERINE-ADV-X1208D, 2 | Human | AI or mixed | shape |
| [kDP1](https://www.pangram.com/history/95b7ccd7-a60c-41a6-b991-217d270de076) | neuro-de-armoring/DSERINE-SECTION-X1208D, 3 | Human | AI or mixed | **not explained yet** |
| [s01](https://www.pangram.com/history/6be241c0-e98d-463c-a212-299e15fd17b0) | neuro-de-armoring/SWEEP-X1208E-01, 1 | Human | AI or mixed | **not explained yet** |
| [s02](https://www.pangram.com/history/98ad7296-4e5a-4bad-87d6-c06a0eeec60e) | neuro-de-armoring/SWEEP-X1208E-02, 1 | Human | AI or mixed | **not explained yet** |
| [s03](https://www.pangram.com/history/86125c23-fc47-450e-91da-736c7d441afe) | neuro-de-armoring/SWEEP-X1208E-03, 1 | Human | AI or mixed | **not explained yet** |
| [s05](https://www.pangram.com/history/0f90e2e0-b503-464c-9852-516104e507eb) | neuro-de-armoring/SWEEP-X1208E-05, 1 | Human | AI or mixed | **not explained yet** |
| [s06](https://www.pangram.com/history/b0d2b5a4-94b7-40a4-9790-05c40f8f8a25) | neuro-de-armoring/SWEEP-X1208E-06, 1 | Human | AI or mixed | **not explained yet** |
| [s10](https://www.pangram.com/history/b8a34e6e-f104-4901-8694-03a27a6d4a20) | neuro-de-armoring/SWEEP-X1208E-10, 1 | Human | AI or mixed | **not explained yet** |
| [tFunc](https://www.pangram.com/history/fe4f0017-3e4c-43e2-8aa2-33eaabc4e500) | neuro-de-armoring/SHIELD-FUNC-X1208F, 1 | Human | AI or mixed | **not explained yet** |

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
| neuro-de-armoring/PAIR-34-35-his | pair | 1 of 10 | AI |
| neuro-de-armoring/REPLAY-P30-A | paragraph | 1 of 10 | AI |
| neuro-de-armoring/REPLAY-P30-B | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/REPLAY-P35-A | paragraph | 1 of 10 | AI |
| neuro-de-armoring/REPLAY-P35-B | paragraph | 1 of 10 | AI |
| neuro-de-armoring/PAIR-34-35-b | pair | 1 of 10 | Mixed |
| neuro-de-armoring/B050-w3a | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/B050-w3b | paragraph | 1 of 10 | AI |
| neuro-de-armoring/B050-w3c | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/PAIR-34-35-m1 | pair | 1 of 10 | AI |
| neuro-de-armoring/PAIR-34-35-m2 | pair | 1 of 10 | AI |
| neuro-de-armoring/PAIR-34-35-m3 | pair | 1 of 10 | Mixed |
| neuro-de-armoring/SEC-E-PROB-A | pair | 1 of 10 | Mixed |
| neuro-de-armoring/SEC-E-TET-A | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/SEC-E-STEPS-A | section | 1 of 2 | AI |
| neuro-de-armoring/SEC-E-STEPS-B | section | 1 of 2 | AI |
| neuro-de-armoring/SEC-E-STEPS-S1 | section | 1 of 2 | Mixed |
| neuro-de-armoring/SEC-E-STEPS-S2 | section | 1 of 2 | AI |
| neuro-de-armoring/SEC-E-STEPS-S3b | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/SEC-E-STEPS-S3c | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/SEC-E-STEPS-S3d | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/SEC-E-STEPS-S3e | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/REPLAY2-P30-A | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/REPLAY2-P30-B | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/REPLAY2-P35-A | paragraph | 1 of 10 | AI |
| neuro-de-armoring/REPLAY2-P35-B | paragraph | 1 of 10 | AI |
| neuro-de-armoring/REPLAY2-P39-A | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/REPLAY2-P39-B | paragraph | 1 of 10 | AI |
| neuro-de-armoring/SEC-E-STEPS-S3-E5 | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/SWEEP2-PAIR-047-048 | pair | 1 of 10 | AI |
| neuro-de-armoring/SWEEP2-P048 | paragraph | 1 of 10 | AI |
| neuro-de-armoring/SWEEP2-PAIR-049-050 | pair | 1 of 10 | AI |
| neuro-de-armoring/SWEEP2-P051 | paragraph | 1 of 10 | AI |
| neuro-de-armoring/SWEEP2-PAIR-052-053 | pair | 1 of 10 | AI |
| neuro-de-armoring/SWEEP2-PAIR-053-054 | pair | 1 of 10 | AI |
| neuro-de-armoring/SWEEP2-PAIR-054-055 | pair | 1 of 10 | AI |
| neuro-de-armoring/SWEEP2-PAIR-057-058 | pair | 1 of 10 | AI |
| neuro-de-armoring/SWEEP2-PAIR-072-073 | pair | 1 of 10 | AI |
| neuro-de-armoring/SWEEP2-PAIR-074-075 | pair | 1 of 10 | Mixed |
| neuro-de-armoring/SWEEP2-PAIR-081-082 | pair | 1 of 10 | AI |
| neuro-de-armoring/SWEEP2-PAIR-089-090 | pair | 1 of 10 | Mixed |
| neuro-de-armoring/SWEEP2-PAIR-104-105 | pair | 1 of 10 | AI |
| neuro-de-armoring/SWEEP2-PAIR-105-106 | pair | 1 of 10 | AI |
| neuro-de-armoring/SWEEP2-PAIR-109-110 | pair | 1 of 10 | Mixed |
| neuro-de-armoring/SWEEP2-PAIR-113-114 | pair | 1 of 10 | Mixed |
| neuro-de-armoring/SWEEP2-PAIR-130-131 | pair | 1 of 10 | AI |
| neuro-de-armoring/SWEEP2-PAIR-138-139 | pair | 1 of 10 | AI |
| neuro-de-armoring/SWEEP2-P139 | paragraph | 1 of 10 | AI |
| neuro-de-armoring/REPLAY3-P30-A | paragraph | 1 of 10 | AI |
| neuro-de-armoring/REPLAY3-P30-B | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/REPLAY3-P35-A | paragraph | 1 of 10 | AI |
| neuro-de-armoring/REPLAY3-P35-B | paragraph | 1 of 10 | AI |
| neuro-de-armoring/REPLAY3-P39-A | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/REPLAY3-P39-B | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/SWEEP2-TRIPLE-056-058 | pair | 1 of 10 | AI |
| neuro-de-armoring/SWEEP2-GROUP-076-079 | pair | 1 of 10 | Mixed |
| neuro-de-armoring/SWEEP2-GROUP-101-104 | pair | 1 of 10 | AI |
| neuro-de-armoring/SWEEP2-GROUP-111-113 | pair | 1 of 10 | AI |
| neuro-de-armoring/SWEEP2-GROUP-133-137 | pair | 1 of 10 | Mixed |
| neuro-de-armoring/PS-WHO-A | paragraph | 1 of 10 | AI |
| neuro-de-armoring/PS-FOOD-A | paragraph | 1 of 10 | AI |
| neuro-de-armoring/PS-CATCH-A | paragraph | 1 of 10 | AI |
| neuro-de-armoring/PS-EITHER-A | paragraph | 1 of 10 | AI |
| neuro-de-armoring/PS-RULE-A | paragraph | 1 of 10 | AI |
| neuro-de-armoring/PS-AGM-A | paragraph | 1 of 10 | AI |
| neuro-de-armoring/PS-DOSEFOOD-A | paragraph | 1 of 10 | AI |
| neuro-de-armoring/PS-FLATWIRED-A | paragraph | 1 of 10 | AI |
| neuro-de-armoring/PS-TOOLS-A | paragraph | 1 of 10 | AI |
| neuro-de-armoring/PS-WHO-B | paragraph | 1 of 10 | AI |
| neuro-de-armoring/PS-CATCH-B | paragraph | 1 of 10 | AI |
| neuro-de-armoring/PS-EITHER-B | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/PS-RULE-B | paragraph | 1 of 10 | AI |
| neuro-de-armoring/PS-AGM-B | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/PS-DOSEFOOD-B | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/PS-FLATWIRED-B | paragraph | 1 of 10 | AI |
| neuro-de-armoring/PS-TOOLS-B | paragraph | 1 of 10 | AI |
| neuro-de-armoring/P69-ES-C5 | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/P69-ES-C6 | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/P71 | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/P71-ES-C2 | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/P71-ES-C3 | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/P71-ES-C4 | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/P71-ES-C6 | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/PS-WHO | paragraph | 2 of 10 | Mixed |
| neuro-de-armoring/PS-AGM | paragraph | 2 of 10 | AI |
| neuro-de-armoring/PS-CATCH | paragraph | 2 of 10 | Mixed |
| neuro-de-armoring/PS-EITHER | paragraph | 2 of 10 | AI |
| neuro-de-armoring/PS-TOOLS | paragraph | 2 of 10 | AI |
| neuro-de-armoring/PS-DOSEFOOD | stretch | 2 of 2 | Mixed |
| neuro-de-armoring/PS-INTRO-A2 | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/P61-ES2-R1 | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/P61-ES2-R2 | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/P69-ES2-SPLIT2 | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/P71-ES2-V2 | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/PS-WHO-E | paragraph | 1 of 10 | AI |
| neuro-de-armoring/PS-CATCH-E | paragraph | 1 of 10 | AI |
| neuro-de-armoring/PS-WHO-F | paragraph | 1 of 10 | AI |
| neuro-de-armoring/PS-CATCH-F | paragraph | 1 of 10 | AI |
| neuro-de-armoring/PS-EITHER-F | stretch | 1 of 2 | AI |
| neuro-de-armoring/PS-TOOLS-F | stretch | 1 of 2 | AI |
| neuro-de-armoring/PS-AGM-F | paragraph | 1 of 10 | AI |
| neuro-de-armoring/PS-DOSEFOOD-G | stretch | 1 of 2 | Mixed |
| neuro-de-armoring/PS-WHO-GA | stretch | 1 of 2 | AI |
| neuro-de-armoring/PS-WHO-GB | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/PS-CATCH-GA | stretch | 1 of 2 | AI |
| neuro-de-armoring/PS-CATCH-GB | stretch | 1 of 2 | AI |
| neuro-de-armoring/PS-EITHER-GA | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/PS-EITHER-GB | paragraph | 1 of 10 | AI |
| neuro-de-armoring/PS-RULE-GB | paragraph | 1 of 10 | AI |
| neuro-de-armoring/PS-TOOLS-GA | paragraph | 1 of 10 | AI |
| neuro-de-armoring/PS-TOOLS-GB | stretch | 1 of 2 | AI |
| neuro-de-armoring/PS-AGM-GA | paragraph | 1 of 10 | AI |
| neuro-de-armoring/PS-AGM-GB | paragraph | 1 of 10 | AI |
| neuro-de-armoring/P59-HA2 | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/P59-HB1 | paragraph | 1 of 10 | AI |
| neuro-de-armoring/P75-HA1 | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/P75-HA2 | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/P75-HB1 | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/P75-HB2 | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/PS-EITHER-GA-E2 | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/P75-SPLIT2-1 | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/P75-SPLIT2-3 | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/P72-HB-2 | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/P72-HB-4 | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/PS-EITHER-GA-E7 | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/PS-WHO-CUT | paragraph | 1 of 10 | AI |
| neuro-de-armoring/PS-CATCH-CUT | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/PS-TOOLS-CUT | paragraph | 1 of 10 | AI |
| neuro-de-armoring/REPLAY4-P61-A | paragraph | 1 of 10 | AI |
| neuro-de-armoring/REPLAY4-P61-B | paragraph | 1 of 10 | AI |
| neuro-de-armoring/REPLAY4-P69-A | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/REPLAY4-P69-B | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/P54-P55-AFTER-HIS-P51-V1 | paragraph | 1 of 10 | AI |
| neuro-de-armoring/P51-P54-PAIR-V1 | stretch | 1 of 2 | Mixed |
| neuro-de-armoring/P54-P55-AFTER-HIS-P51-V2 | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/P54-P55-AFTER-HIS-P51-V3 | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/P51-P54-PAIR-V3 | stretch | 1 of 2 | Mixed |
| neuro-de-armoring/P54-P55-AFTER-HIS-P51-V4B | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/P54-P55-AFTER-HIS-P51-V4C | paragraph | 1 of 10 | AI |
| neuro-de-armoring/P54-P55-AFTER-HIS-P51-V5A | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/P54-P55-AFTER-HIS-P51-V6A | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/P54-P55-AFTER-HIS-P51-V7A | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/P54-P55-AFTER-HIS-P51-V7B | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/P54-P55-AFTER-HIS-P51-V7C | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/P54-P55-AFTER-HIS-P51-V8A | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/P54-P55-AFTER-HIS-P51-V8B | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/P54-P55-AFTER-HIS-P51-V8C | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/P54-P55-AFTER-HIS-P51-V8D | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/P54-P55-AFTER-HIS-P51-V8E | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/P54-P55-AFTER-HIS-P51-V8F | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/REPLAY5-P48 | paragraph | 1 of 10 | AI |
| neuro-de-armoring/REPLAY5-P51 | paragraph | 1 of 10 | AI |
| neuro-de-armoring/REPLAY5-P51-BOTH | stretch | 1 of 2 | AI |
| neuro-de-armoring/CATCH-AFTER-Q75-V1 | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/P54-AFTER-Q75-V1 | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/CATCH-P54-AFTER-Q75-V1 | stretch | 1 of 2 | Mixed |
| neuro-de-armoring/PAIR-DOSEPC-FOOD-X1206A | stretch | 1 of 2 | Mixed |
| neuro-de-armoring/PS-TOOLS-X1206B | paragraph | 1 of 10 | AI |
| neuro-de-armoring/CATCH-X1206C | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/PAIR-DOSEPC2-FOOD-X1206A | stretch | 1 of 2 | Mixed |
| neuro-de-armoring/POTASSIUM-STRETCH-X1206A | stretch | 1 of 2 | Mixed |
| neuro-de-armoring/POTASSIUM-SCI1-X1206A | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/POTASSIUM-DOCTOR-TARGET-SOURCE-X1206A | stretch | 1 of 2 | AI |
| neuro-de-armoring/PAIR-DOSEPC3-FOOD5-X1206A | stretch | 1 of 2 | Mixed |
| neuro-de-armoring/PAIR-DOSEPC2-FOOD5-X1206A | stretch | 1 of 2 | Mixed |
| neuro-de-armoring/SEC-PS-X1206A | section | 2 of 2 | Mixed |
| neuro-de-armoring/POTASSIUM-SCI1-X1206B | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/POTASSIUM-DOCTOR-TARGET-SOURCE-X1206B | stretch | 1 of 2 | Mixed |
| neuro-de-armoring/POTASSIUM-1X-X1206A | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/POTASSIUM-1Y-X1206A | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/POTASSIUM-1Z-X1206A | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/POTASSIUM-2X-X1206A | stretch | 1 of 2 | Mixed |
| neuro-de-armoring/POTASSIUM-2Y-X1206A | stretch | 1 of 2 | AI |
| neuro-de-armoring/POTASSIUM-2Z-X1206A | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/CATCH-X1206H | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/POTASSIUM-STRETCH-X1206C | stretch | 1 of 2 | Mixed |
| neuro-de-armoring/POTASSIUM-SCI1-X1206G | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/POTASSIUM-TARGET-X1206C | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/POTASSIUM-TARGET-SOURCE-X1206C | pair | 1 of 10 | AI |
| neuro-de-armoring/POTASSIUM-SCI1-X1206H | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/POTASSIUM-TARGET-SOURCE-X1206D | pair | 1 of 10 | AI |
| neuro-de-armoring/SULFORAPHANE-FN-X1206D | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/SULFORAPHANE-NAC-STRETCH-X1206D | stretch | 2 of 2 | Mixed |
| neuro-de-armoring/SULFORAPHANE-FN-X1206E | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/POTASSIUM-STRETCH-X1206E | stretch | 2 of 2 | Mixed |
| neuro-de-armoring/POTASSIUM-SCI-X1206E | paragraph | 5 of 10 | Mixed |
| neuro-de-armoring/POTASSIUM-SCI-Q-X1206E | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/POTASSIUM-SOURCE-B-X1206E | pair | 1 of 10 | Mixed |
| neuro-de-armoring/SULFORAPHANE-FN-Q-X1206F | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/POTASSIUM-SCI-W1-X1206E | paragraph | 3 of 10 | Mixed |
| neuro-de-armoring/POTASSIUM-SCI-W2-X1206E | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/POTASSIUM-SCI-W1B-X1206E | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/POTASSIUM-MP-F1-X1206G | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/POTASSIUM-MP-F2-X1206G | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/POTASSIUM-MP-R2-X1206G | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/POTASSIUM-MP-F3-X1206G | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/POTASSIUM-MP-F4-X1206G | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/POTASSIUM-MP-R4-X1206G | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/POTASSIUM-MP-CORE-X1206G | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/POTASSIUM-REPLAY1-X1206G | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/POTASSIUM-REPLAY2-X1206G | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/POTASSIUM-REPLAY3-X1206G | paragraph | 1 of 10 | AI |
| neuro-de-armoring/POTASSIUM-REPLAY4-X1206G | paragraph | 1 of 10 | AI |
| neuro-de-armoring/POTASSIUM-MENU-X1207A | stretch | 1 of 2 | AI |
| neuro-de-armoring/POTASSIUM-MENU-SRC-X1207A | stretch | 1 of 2 | AI |
| neuro-de-armoring/POTASSIUM-MENU-P-X1207A | pair | 3 of 10 | AI |
| neuro-de-armoring/AGMATINE-A-X1207B | paragraph | 5 of 10 | AI |
| neuro-de-armoring/AGMATINE-B-X1207B | paragraph | 1 of 10 | AI |
| neuro-de-armoring/SHIELD-SECTION-X1207C | section | 1 of 2 | Mixed |
| neuro-de-armoring/DMSO-P86-RAT-X1207C | paragraph | 9 of 10 | Mixed |
| neuro-de-armoring/DMSO-P86-1967-X1207C | paragraph | 8 of 10 | Mixed |
| neuro-de-armoring/DMSO-REPLAY-REP1-X1207D | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/DMSO-REPLAY-REP2-X1207D | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/DMSO-REPLAY-REP3-X1207D | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/DMSO-REPLAY-REP4-X1207D | paragraph | 1 of 10 | Mixed |
| neuro-de-armoring/SHIELD-NAC-X1207E | pair | 1 of 10 | Mixed |
| neuro-de-armoring/SCENARIO-A-X1207E | section | 2 of 2 | AI |
| neuro-de-armoring/SCENARIO-A-TOP-X1207E | pair | 1 of 10 | AI |
| neuro-de-armoring/SCENARIO-A-S12-X1207E | pair | 1 of 10 | AI |
| neuro-de-armoring/SCENARIO-A-S23-X1207E | pair | 1 of 10 | Mixed |
| neuro-de-armoring/SA-REPLAY-1-X1207F | section | 1 of 2 | AI |
| neuro-de-armoring/SA-REPLAY-2-X1207F | section | 1 of 2 | AI |
| neuro-de-armoring/AG-REPLAY-1-X1207F | paragraph | 1 of 10 | AI |
| neuro-de-armoring/AG-REPLAY-2-X1207F | paragraph | 1 of 10 | AI |
| neuro-de-armoring/AG-REPLAY-3-X1207F | paragraph | 1 of 10 | AI |
| neuro-de-armoring/TIMELINE-W12-X1207G | stretch | 2 of 2 | AI |
| neuro-de-armoring/TIMELINE-W37-X1207G | stretch | 1 of 2 | Mixed |
| neuro-de-armoring/TIMELINE-W37-TOP-X1207G | stretch | 2 of 2 | AI |
| neuro-de-armoring/TIMELINE-W37-PS-X1207G | pair | 5 of 10 | Mixed |
| neuro-de-armoring/TIMELINE-W37-UMP5HTP-X1207G | pair | 3 of 10 | AI |
| neuro-de-armoring/TIMELINE-W12-ADDON-X1207G | stretch | 2 of 2 | Mixed |
| neuro-de-armoring/REPLAY-W12-X1207H-V1 | stretch | 1 of 2 | AI |
| neuro-de-armoring/REPLAY-W12-X1207H-V2 | stretch | 1 of 2 | AI |
| neuro-de-armoring/REPLAY-W37-X1207H-V1 | stretch | 1 of 2 | AI |
| neuro-de-armoring/REPLAY-W37-X1207H-V2 | stretch | 1 of 2 | Mixed |
| neuro-de-armoring/REPLAY-SC-X1207H-V1 | section | 1 of 2 | AI |
| neuro-de-armoring/REPLAY-SC-X1207H-V2 | section | 1 of 2 | AI |
| neuro-de-armoring/TIMELINE-W12-ASSTOOD-X1207H | stretch | 1 of 2 | AI |
| neuro-de-armoring/REPLAY4-W12-X1208B-V1 | stretch | 1 of 2 | AI |
| neuro-de-armoring/REPLAY4-W12-X1208B-V2 | stretch | 1 of 2 | AI |
| neuro-de-armoring/REPLAY4-W37-X1208B-V1 | stretch | 1 of 2 | AI |
| neuro-de-armoring/REPLAY4-W37-X1208B-V2 | stretch | 1 of 2 | AI |
| neuro-de-armoring/REPLAY4-SC-X1208B-V1 | section | 1 of 2 | AI |
| neuro-de-armoring/REPLAY4-SC-X1208B-V2 | section | 1 of 2 | AI |
| neuro-de-armoring/SHIELD-NAC-X1208B | pair | 2 of 10 | AI |
| neuro-de-armoring/SHIELD-ELEC-X1208B | stretch | 2 of 2 | Mixed |
| neuro-de-armoring/SHIELD-SOURCE-X1208B | pair | 3 of 10 | Mixed |
| neuro-de-armoring/JAMMER-INSTR-X1208B | stretch | 1 of 2 | Mixed |
| neuro-de-armoring/AFTERMATH-X1208B | pair | 3 of 10 | Mixed |
| neuro-de-armoring/DSERINE-ADV-X1208D | paragraph | 2 of 10 | Mixed |
| neuro-de-armoring/SWEEP-X1208E-01 | section | 1 of 2 | Mixed |
| neuro-de-armoring/SWEEP-X1208E-02 | section | 1 of 2 | Mixed |
| neuro-de-armoring/SWEEP-X1208E-03 | section | 1 of 2 | Mixed |
| neuro-de-armoring/SWEEP-X1208E-05 | section | 1 of 2 | Mixed |
| neuro-de-armoring/SWEEP-X1208E-06 | section | 1 of 2 | Mixed |
| neuro-de-armoring/SWEEP-X1208E-10 | section | 1 of 2 | Mixed |
| neuro-de-armoring/SHIELD-PART-X1208F | section | 1 of 2 | Mixed |
| neuro-de-armoring/SHIELD-FUNC-X1208F | paragraph | 1 of 10 | Mixed |

