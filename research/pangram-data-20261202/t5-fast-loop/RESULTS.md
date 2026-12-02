# The faster loop for paragraphs that just miss: a trial on past near-misses (2026-12-02)

Joel, 2026-12-02 19:09 UTC: "yes try the faster way".

Each paragraph is the first version, in a lane's ledger, that read Human with some window below High, from a lineage the lane then needed two or more further tries to bring to Human High (18) or never did (6 of the 103 such, at random). Codex and Opus each proposed 8 single edits per paragraph from the same [brief](BRIEF.md), with the edit kinds from [the one-change test](../t4-ablation/README.md) as examples; [build.py](build.py) applied them, dropping any that changed a digit or a link (none did); every candidate and the starting version were checked by themselves in one round through the API.

**Result.** 4 of the 24 starting versions read High today without any edit (Pangram's drift; they are left out of the counts). Of the 20 that still read below High, one round of single edits found a version reading Human with every window High for **13** (Codex's edits: 13; Opus's: 12). Candidates reading High: Codex 56 of 192, Opus 48 of 192.

Whether each passing edit still reads right is in [SENSE.md](SENSE.md).

| id | article | tries the lane needed after this version | this version, rechecked | Codex edits reading High | Opus edits reading High |
|---|---|---|---|---|---|
| N01 | bad-trips | 3 | [Human High 69; Human Low 33; Human Medium 36](https://www.pangram.com/history/79c2ddf9-7ca0-4721-95fa-d0ea644c3e7a) | - | - |
| N02 | bad-trips | 2 | [Human High 30; Human Medium 5; Human High 36](https://www.pangram.com/history/abb5f11b-f0ff-4505-ac59-7947fcedfd77) | C2, C7 | O7 |
| N03 | bad-trips | 2 | [Human High 44; Human Medium 25](https://www.pangram.com/history/6fe2d043-8984-49a5-822c-387c0e3a551d) | C1, C3, C4, C7, C8 | O1, O2, O3 |
| N04 | bad-trips | 2 | [Human High 61; Human Medium 59; Human High 84; Human Low 69](https://www.pangram.com/history/aee83e73-648b-44b6-91c9-332455ad7696) | C7 | O5 |
| N05 | bad-trips | 4 | [Human High 74; Human Medium 18; Human High 32](https://www.pangram.com/history/3210562f-f7aa-48e6-be7e-9c3a2fcee38a) | C2, C4 | O2, O7, O8 |
| N06 | bad-trips | 2 | [Human High 56; Human Low 14](https://www.pangram.com/history/4de9bd75-a0d2-486b-b045-f45e57b7c31a) | C4 | - |
| N07 | bad-trips | 2 | [Human High 32; Human Low 19; Human Low 15; Human Low 50](https://www.pangram.com/history/1cd51acb-1900-439f-9c6b-3f6968a8efa1) | - | - |
| N08 | bad-trips | 3 | [Human High 72; Human Low 15](https://www.pangram.com/history/6beba1ac-85f4-4d06-931e-4e8fb7dd464c) | C6, C7 | O7 |
| N09 | bad-trips | 2 | [Human High 92; Human Medium 13](https://www.pangram.com/history/d2914ab9-79c9-44f4-8070-eb546a20c113) | - | - |
| N10 | bad-trips | 2 | [Human High 131](https://www.pangram.com/history/d8541493-467c-4cf0-ad91-c295c30f06ce) | C1, C2, C3, C4, C5, C6, C7, C8 | O1, O2, O3, O4, O5, O6, O7, O8 |
| N11 | bad-trips | 4 | [Human High 95](https://www.pangram.com/history/7cdf4d9c-e080-4a0d-8893-b6a69c204413) | C1, C3, C4, C5, C6, C7, C8 | O1, O3, O4, O5, O6, O7, O8 |
| N12 | inner-signal | 3 | [Human High 48; Human Medium 23; Human High 26](https://www.pangram.com/history/407ee468-64a7-48ab-ba5b-476681dbd4f8) | C4 | O3 |
| N13 | neuro-de-armoring | 2 | [Human High 41; Human Low 27; Human High 23](https://www.pangram.com/history/8d4768ba-59a9-461e-9601-d0a6bf811370) | C3 | O3, O4 |
| N14 | neuro-de-armoring | 2 | [Human Medium 16; Human High 135; Human Medium 10](https://www.pangram.com/history/45d21993-f02a-478b-9e42-4befc51f5b59) | C2, C3, C4 | O1 |
| N15 | neuro-de-armoring | 2 | [Human High 25; Human Medium 2; Human High 36; Human Medium 22](https://www.pangram.com/history/749419f8-b715-4dfa-aee0-d7b3c024ef6e) | - | - |
| N16 | neuro-de-armoring | 3 | [Human High 50; Human Low 17; Human Medium 21](https://www.pangram.com/history/8e148104-1eec-444b-987d-b2a8afe47e85) | C5, C6 | O3, O4 |
| N17 | somatic-therapies | 2 | [Human High 41; Human Low 34](https://www.pangram.com/history/45e3e5cc-968c-4ab4-b7f0-7db0836f108b) | C4, C7 | O5, O8 |
| N18 | somatic-therapies | 3 | [Human High 33; Human Medium 23](https://www.pangram.com/history/4896dddc-0085-4d1a-b709-07d13b69795f) | C1, C4, C6 | O5, O7 |
| N19 | bad-trips | not reached | [Human High 160; Human Medium 4; Human High 50; Human Medium 5](https://www.pangram.com/history/0d45c283-01b0-48b9-834a-45431b085869) | - | - |
| N20 | neuro-de-armoring | not reached | [Human High 81; Human Medium 3; Human High 27](https://www.pangram.com/history/8d15d541-fcf8-4e3b-9452-725120452db2) | - | - |
| N21 | bad-trips | not reached | [Human High 276](https://www.pangram.com/history/f204b2e5-242b-4be8-9ba8-0aabbc94f321) | C1, C2, C3, C4, C5, C6, C8 | O1, O2, O3, O5, O7, O8 |
| N22 | bad-trips | not reached | [Human High 112](https://www.pangram.com/history/83c4a2eb-3bd0-4f2d-9ead-c5dbb19a6977) | C1, C3, C4, C5, C6, C7, C8 | O1, O2, O3, O4, O5, O8 |
| N23 | neuro-de-armoring | not reached | [Human High 136; Human Medium 8](https://www.pangram.com/history/6148a482-c8da-421f-9897-5e36341df51e) | C1, C5 | O4, O8 |
| N24 | bad-trips | not reached | [Human High 160; Human Medium 4; Human High 79](https://www.pangram.com/history/2b2a7d6d-1145-4879-bc8e-8cf6fcd59beb) | - | - |
