# Round x1206a (2026-12-06, from 00:00 UTC): the PS dose line, the three-tools section, the catch, and the potassium stretch

Resumed from the handoff's next step ("the PS tools and agmatine, the dose line, P75 and Part 3, each version through the
taught reader before Pangram and before a card"). Every version below was written or judged by a fresh Fable reader taught
with his 16 fixed pairs in full (`HIS-16-PAIRS.txt`, the pairs of `gate-test-1205/BRIEF-P54.txt`; lesson
neuro-2026-12-05a), after the claims were checked again (R-science-first).

## Science checked first

- **Dose line**: holds. [Hellhammer 2004](https://edoc.unibas.ch/8375) gave 400, 600 or 800 mg of a soy PS complex for
  three weeks; only 400 mg blunted the ACTH and cortisol response. [Hellhammer 2014](https://pmc.ncbi.nlm.nih.gov/articles/PMC4237891/)
  gave 200 or 400 mg (with as much PA) for six weeks; 400 mg normalized the response in chronically stressed men, 200 mg
  did nothing. The line now links both.
- **The catch's last clause** said the higher doses "didn't work in the trial"; its trial (2014) tested only 200 and
  400 mg. Now "in the 2004 study".
- **The three-tools section**: its "PS can push low-cortisol people into flatness" contradicts his catch (no group's
  cortisol went too low); its agmatine warning repeats the Agmatine Warning at the top and the Shield's "Poor fit" line;
  its PS line repeats the section above. The one point a reader acts on, not buying phosphatidylcholine (PC) for PS,
  moved into the dose paragraph.
- **Potassium**: "most of us eat less than the recommended amount: only about 3 in 10 Americans reach it" is the 2019
  Adequate Intake (2,600 mg women, 3,400 mg men); the target line's 4,700 mg is the US label Daily Value (the
  recommendation before 2019), so a reader takes 4,700 mg for the amount 3 in 10 reach. The 99 mg cap on supplements is
  the FDA's (21 CFR 201.306, potassium chloride pills of 100 mg or more). Every version from round c on says what 4,700 mg is.

## In (apply_x1206a.py)

| change | check that let it in |
|---|---|
| Dose: the taught writer's version A (why 400 mg, the two studies linked) with PC note 2, and what the tested "PS complex" was (after read-1206a F1.6) | [Human High, one window](https://www.pangram.com/history/b71621d0-dd3d-41f8-b5ee-a6300f987ddc) |
| The section "Agmatine vs PS vs Phosphatidylcholine" cut (before and after in APPLIED-X1206A.json) | no new text |
| Food: how much mackerel gives the dose (about 100g) right after its figure, "the stress studies tested capsules, not fish", tuna's mercury caution with tuna (after read-1206a F1.7) | [Human High, one window](https://www.pangram.com/history/fdf49f61-3558-4108-abc7-e39cca766c24) |
| Catch: "didn't work in the 2004 study" | [Human High, one window](https://www.pangram.com/history/c3c20f84-803f-4438-a01d-55c2b4bcf4aa) |

## Comparison reads beside the post

read-1206a (the section as it stood after round f: 12 findings; 2 mine, both fixed in round h; 10 on his own words or the card he took, one of them, F1.1, the contradiction now question 76), read-1206b (dose, food and the catch with "the 2004 study": 4 findings, 3 fixed in round h, 1 kept at severity 1), read-1206c (the final dose and food).

## Not done

- **The PS section as a whole** reads AI over the catch and the food's last sentence, though every paragraph reads High
  by itself (try 1 [095b3081](https://www.pangram.com/history/095b3081-1199-4615-9817-aacc27eddf03), try 2 with the catch's
  repeat cut [e36203b2](https://www.pangram.com/history/e36203b2-8217-4a03-ad8f-a6422a9dfbb2)). Lesson
  bad-trips-2026-12-05d says the same: High alone doesn't hold in the section. Next: write food and catch as one piece
  (versions of the pair, checked whole and each alone), the catch's "Still, ..." sentence first (AI High in both).
- **Potassium**: the shortfall paragraph reads Human High by itself
  ([3652f552](https://www.pangram.com/history/3652f552-c1c4-4eda-9edd-5ffa26967de9)); the evidence paragraph read AI in all
  five versions (the taught writer's A, the taught reader's 1a, and three from a writer shown every failed try), and the
  target/doctor/source lines in all five. None is in: the stretch goes in whole, once its pieces read High. Next: cut the
  evidence paragraph by a third the way his P61 and P69 fixes did (it keeps every study), or a teaching card for it.

## Every check

| batch | key | text | windows | result |
|---|---|---|---|---|
| checks-1206a | c1 | Catch with 'the earlier study' | Human High 58; Human Low 44 | [0855a12d](https://www.pangram.com/history/0855a12d-86be-44f6-afaf-242e78e734e9) |
| checks-1206a | tb1 | Tools section as one closing paragraph, taught writer B | AI Low 20; AI Medium 30; AI High 32 | [2dd2c3ab](https://www.pangram.com/history/2dd2c3ab-4105-43a0-a25b-d8f22ba4e937) |
| checks-1206a | dpf1 | Dose line A with PC note, then food paragraph | Human High 11; Human Medium 27; Human High 27; Human Low 25; Human Low 28; Human Low 26; Human Medium 17; AI High 37; AI Low 12 | [fb995668](https://www.pangram.com/history/fb995668-8df6-466f-9495-474d898d0ef7) |
| checks-1206a | dpc1 | Dose line A with the PC note (tools section cut) | Human High 11; Human Medium 3; Human High 51; Human Low 25; Human Medium 28 | [38882a3e](https://www.pangram.com/history/38882a3e-da81-4877-be7a-470f06e15775) |
| checks-1206a | d1 | Dose line, taught writer A | Human High 65 | [f7cd0646](https://www.pangram.com/history/f7cd0646-4ae0-4322-af17-82f9b75b6eb9) |
| checks-1206b | c3 | Catch with 'the studies' | Human High 58; Human Low 43 | [bc7213c1](https://www.pangram.com/history/bc7213c1-aed6-40c5-8fcc-a4e655ac39ba) |
| checks-1206b | c2 | Catch with 'the 2004 study' | Human High 102 | [c3c20f84](https://www.pangram.com/history/c3c20f84-803f-4438-a01d-55c2b4bcf4aa) |
| checks-1206b | pc3 | Dose line A with PC note 3 (PC as subject) | Human High 103 | [d92a3893](https://www.pangram.com/history/d92a3893-1ebf-42bf-b07c-8c634eb1b26f) |
| checks-1206b | pc2 | Dose line A with PC note 2 (point first: which bottle) | Human High 106 | [86913eaf](https://www.pangram.com/history/86913eaf-3618-4d40-8819-41d980c00456) |
| checks-1206b | pf2 | Dose line A, then the food paragraph as it stands | Human High 11; Human Medium 3; Human High 94; Human Low 37; Human Medium 12 | [6bdf32b4](https://www.pangram.com/history/6bdf32b4-e18c-42e8-93d4-a36faa418c86) |
| checks-1206c | k3 | Doctor step, target and source (A) | AI High 37; AI Low 36; AI Medium 13; AI High 37 | [b920096b](https://www.pangram.com/history/b920096b-cf75-4e68-9941-38597b8af862) |
| checks-1206c | k2 | Potassium science, the shortfall and paleo (A) | Human Medium 8; Human High 132 | [791411dd](https://www.pangram.com/history/791411dd-4ed7-47c3-8bcc-8c7ce6698584) |
| checks-1206c | k1 | Potassium science, the evidence (A) | AI Low 20; AI Medium 49; AI Low 28; AI Medium 42 | [ef2ae5d8](https://www.pangram.com/history/ef2ae5d8-5937-4ab4-b028-a1c750546539) |
| checks-1206c | kA | Potassium stretch, taught writer A | Human Medium 14; Human Low 10; AI Medium 21; AI Low 49; AI High 131; AI Medium 28; AI Low 27; Human Low 24; AI Medium 37; Human Medium 36; AI Low 13; AI High 37; Human Low 11; Human Medium 8; Human Low 10; Human Low 6; AI Low 30 | [7e0c09fe](https://www.pangram.com/history/7e0c09fe-2511-4247-9b37-1098497c1067) |
| checks-1206c | pf4 | Dose line with PC note 2, then food as it stands | Human High 11; Human Medium 3; Human High 51; Human Medium 22; Human High 19; Human Medium 26; Human High 17; Human Low 37; Human Low 12 | [aa798d70](https://www.pangram.com/history/aa798d70-6a16-458f-9e8f-c6d907261424) |
| checks-1206c | pf3 | Dose line with PC note 2, then food with tuna moved | Human High 11; Human Medium 3; Human High 51; Human Medium 22; Human High 57; Human Medium 19; Human Low 37 | [0a3dfe87](https://www.pangram.com/history/0a3dfe87-d3ab-4119-83b5-0b8382178b58) |
| checks-1206d | k2b | Potassium shortfall with its opener joined | Human High 140 | [3652f552](https://www.pangram.com/history/3652f552-c1c4-4eda-9edd-5ffa26967de9) |
| checks-1206d | pf6 | Dose with PC note 3, then food 5 | Human High 11; Human Medium 27; Human High 27; Human Low 22; Human Medium 54; AI Low 19; AI High 37 | [6c069bf5](https://www.pangram.com/history/6c069bf5-5d0f-40f0-9b6c-90897e84e66c) |
| checks-1206d | pf5 | Dose with PC note 2, then food 5 | Human High 11; Human Medium 3; Human High 51; Human Medium 22; Human High 19; Human Medium 26; Human High 12; Human Low 19; AI Low 37 | [3d5d4354](https://www.pangram.com/history/3d5d4354-fce6-4d56-baf2-4743571765e5) |
| checks-1206d | f5 | Food paragraph 5 by itself | Human High 94 | [e0aabfe3](https://www.pangram.com/history/e0aabfe3-e3d4-48f7-8191-4baef05acbf8) |
| checks-1206e | k3b | Target, doctor step and source, taught reader 2a | Human Medium 46; Human Low 44; AI Medium 31; AI High 27 | [cba7f39f](https://www.pangram.com/history/cba7f39f-bfec-4e21-a41f-771c522e7837) |
| checks-1206e | k1c | Potassium evidence, taught reader 1a with my two edits | AI Low 24; AI Medium 69; AI Low 26; AI Low 29; AI High 16 | [7841b23f](https://www.pangram.com/history/7841b23f-7e66-4f9c-8fa0-c1f2f024df38) |
| checks-1206e | ps1 | The PS section as it would stand (dose with PC note 2, catch c2, tools section cut) | Human High 206; Human Low 3; Human High 135; Human Low 37; Human Low 12; AI Low 11; AI Low 9; AI Low 38; AI High 44; AI Low 26; Human Low 25; Human High 81 | [095b3081](https://www.pangram.com/history/095b3081-1199-4615-9817-aacc27eddf03) |
| checks-1206f | f7 | Food paragraph 7 by itself | Human High 86 | [6aa9d3a0](https://www.pangram.com/history/6aa9d3a0-ca95-4401-9f3f-4f267e7e60eb) |
| checks-1206f | c4 | Catch with its repeated last clause cut | Human High 58; Human Medium 33 | [f93e6c9e](https://www.pangram.com/history/f93e6c9e-d4b5-46b6-8c4c-28a6a75f4563) |
| checks-1206g | k2z | Potassium piece 2z (writer shown every failed try) | Human Low 14; AI Medium 27; AI High 89 | [2594ccfd](https://www.pangram.com/history/2594ccfd-43ca-4007-984f-707273b1fdac) |
| checks-1206g | k2y | Potassium piece 2y (writer shown every failed try) | AI Low 4; AI High 46; AI Medium 13; AI High 64 | [4fe9c893](https://www.pangram.com/history/4fe9c893-270c-49cb-8803-cddca2381f67) |
| checks-1206g | k2x | Potassium piece 2x (writer shown every failed try) | AI Low 17; AI Low 29; AI High 41; AI Medium 9; AI High 40; AI Low 3 | [8418ca25](https://www.pangram.com/history/8418ca25-980d-49d1-9097-e8ac44f9cc05) |
| checks-1206g | k1z | Potassium piece 1z (writer shown every failed try) | AI High 20; AI Medium 10; AI Medium 51; AI Low 21; AI High 43 | [0a9e9de1](https://www.pangram.com/history/0a9e9de1-7347-474d-bb6d-c0dc290ddaf8) |
| checks-1206g | k1y | Potassium piece 1y (writer shown every failed try) | AI Low 21; AI Medium 18; AI Medium 56; AI High 58 | [fcf2585b](https://www.pangram.com/history/fcf2585b-5d3e-4f87-9015-dd5ff689d05f) |
| checks-1206g | k1x | Potassium piece 1x (writer shown every failed try) | AI Low 13; AI Medium 13; AI High 12; AI Low 24; AI Medium 26; AI Low 26; AI High 50 | [5aa74dfb](https://www.pangram.com/history/5aa74dfb-2342-49a9-8e11-f89a54bd1195) |
| checks-1206g | ps2 | The PS section with the catch cut and food 7 | Human Medium 35; Human High 171; Human Medium 3; Human High 130; Human Medium 19; AI Low 29; AI Low 11; AI Low 9; Human Low 38; AI High 33; AI Low 26; Human Low 25; Human High 68; Human Medium 13 | [e36203b2](https://www.pangram.com/history/e36203b2-8217-4a03-ad8f-a6422a9dfbb2) |
