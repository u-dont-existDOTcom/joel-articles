# Edit-search log, bad trips lane (R-edit-search, on trial)

One line per search, as the trial asks: the date, the paragraph, the edits proposed, the reader kept and Pangram checked, found or not, and the edit taken. The search's files are in `edit-search-h95/`.

| Date | Paragraph | Proposed | Kept and checked | Found | Taken |
|---|---|---|---|---|---|
| 2026-12-02 | B95 | 8 | 3 | no | none |
| 2026-12-02 | B165 | 8 | 4 | yes, 4 | none: its best edit read High 26 in the search and **Medium 23 on a second check** ([86190552](https://www.pangram.com/history/86190552-f040-4117-b27b-1dbfe4d73660)); the paragraph sits on the edge, Medium 24 and High 27 as it stands |
| 2026-12-02 | B330b | 8 | 6 | no | none |
| 2026-12-02 | B333 | 8 | 4 | yes, 3 | B333-C2 ("Some people believe they deserve suffering" -> "Some people think they deserve to suffer") |
| 2026-12-02 | B380 | 8 | 4 | yes, 1 | B380-C1 ("There's hunger and ache in it" -> "There's a hunger and an ache to it") |
| 2026-12-02 | B387 | 8 | 5 | no | none |
| 2026-12-02 | B437 | 8 | 3 | no | none |
| 2026-12-02 | R31-ALONE | 8 | 6 | no | none |
| 2026-12-02 | R37-CHEST-LIST | 8 | 6 | no | none |

Checks: 9 controls (each paragraph as it stands) and 41 kept edits, 50 in all, plus 3 second checks of the edits taken. Round 1 only; the six with nothing found go on the usual way next turn.

**For the trial:** a winner read once is not yet a winner. B333 and B380 held on a second check (High 42, High 56); B165's did not (High 26, then Medium 23), and B165 as it stands read Medium 24 and High 27 on two checks. A paragraph at the edge flips between checks, so this lane checks a search's winner a second time before it goes in.

## Outside the trial: paragraphs that read AI (2026-12-02, turn 95)

R-edit-search is scoped to paragraphs that read Human with a window below High. These six read AI as the guide has them, read AI again after a full rewrite each, and B316 read AI a third time with only its sentence order changed. Joel asked why they would go to the credits lane rather than be searched here; there was no reason, so they were searched here (`edit-search-h96/`), with his four moves of tonight named first in the proposer's brief and per-paragraph limits for the two harm paragraphs in both briefs.

| Paragraph | As it stands (control) | Proposed | Kept and checked | Best kept edit's reading |
|---|---|---|---|---|
| B252 | AI High 19 | 8 | 5 | no edit moved it: every kept edit read AI |
| B272 | AI High 45 | 8 | 7 | no edit moved it: every kept edit read AI |
| B289 | AI High 28 | 8 | 1 | no edit moved it: every kept edit read AI |
| B291 | AI Medium 10, AI High 39 | 8 | 5 | no edit moved it: every kept edit read AI |
| B293 | AI High 51 | 8 | 2 | no edit moved it: every kept edit read AI |
| B316 | AI High 41 | 8 | 3 | B316-C8: Human Low 23, Human Medium 20 |

**For the trial:** of 23 kept single edits on six paragraphs that start at AI, **one moved its paragraph off AI**: B316-C8, "state, and acting on it isn't safe." to "state. It isn't safe to act on the urgency." (its own sentence, and "it" named as what it stands for), AI High 41 to Human Low 23 + Human Medium 20. The other 22 stayed AI, nearly all High. So single edits rarely move a paragraph that starts at AI High; when one does, it leaves a near miss, which round 2 then searches the usual way.

**Round 2 on B316** (`edit-search-h96-r2/`), from round 1's partial: 8 proposed, 5 kept, 2 read Human High - "and it might feel like" to "and you might feel like" ([High 43](https://www.pangram.com/history/9644db2f-e745-4985-a86f-0388c86cbf58)) and "can make everything feel" to "can make it all feel" ([High 44](https://www.pangram.com/history/566235de-f7e9-4432-8527-1d453e50e214)). The first held on a second check ([High 43](https://www.pangram.com/history/fc03d206-41d8-4016-b175-f36d105f3276)) and is in. **So for one of six AI paragraphs, two single edits in two rounds got it from AI High to Human High; for the other five, no single edit moved anything.** Checks: 29 in round 1, 6 in round 2, 1 second check.

## Round 1 on the other 22 AI paragraphs (turn 95, `edit-search-h97/`)

176 single edits proposed, 82 kept by the reader, 104 checks (22 controls). His locked words were in `LOCKS.json` and the tool dropped none (Codex left them alone).

**Three moved off AI; nineteen moved under no edit.**

| Paragraph | Control | Best kept edit |
|---|---|---|
| B337 | AI Low 10 | B337-C8: Human Medium 12 |
| B384 | AI Low 36, AI Low 11 | B384-C2: Human Medium 13, Human High 36 |
| R37-CHEST-2 | AI-Assisted Low 26 | R37-CHEST-2-C2: Human Low 24 |

No kept edit moved: B144, B258, B278, B282, B321, B324, B327, B336, B399, B406, B408, B409, B428, B429, B82, B83, B87, B97, R27-PFA2.

**Round 2 near misses** (`edit-search-h97n/`, from round 1's best partials, locks in place): B330b found two that read High and the better one held on a second check, **in** ("only makes the experience heavier", [High 110](https://www.pangram.com/history/b06b1c0b-20cc-497e-9e4f-adeef1c95386)). R31-ALONE found two and one held ([High 41](https://www.pangram.com/history/6dd417d4-d14e-4818-bb75-e51f60427996)) - and was **reverted**: R31-ALONE is his own version, recorded as a `must_contain` string the lock list did not read. B387, B437, B95 and R37-CHEST-LIST found nothing.

**For the trial - the pattern so far across both AI searches (28 paragraphs):** the three that moved in this round were
the only three whose controls read AI at **Low** confidence in every window (B337 AI Low 10, B384 AI Low 36 + Low 11,
R37-CHEST-2 AI-Assisted Low 26). Of the 25 that read AI High in some window, one moved (B316, AI High 41) and 24 did not.
So a single edit can move an AI Low paragraph to Human; an AI High one almost never.

**Round 2 on the three that moved** (`edit-search-h97-r2/`): 24 proposed, 12 kept, 15 checks.
- **B384 in**: round 1 "without demanding their return." → "without demanding that they come back.", round 2 "and exiled parts." → "and exiled parts of you."; [Human High 51 on a second check](https://www.pangram.com/history/bbb233fb-e3cb-4d1c-87bc-d0d2ba46fc4a).
- **R37-CHEST-2 in**: round 1 "Keep in mind that" → "Remember that", round 2 "if the pain fades" → "if you feel the pain fade"; [Human High 26 on a second check](https://www.pangram.com/history/77cc8329-544b-4a0b-8758-8ee4361a883e).
- B337 stayed at Human Medium 12 in round 2 (a ten-word line); not taken.

**Tally for the trial, AI paragraphs, both searches:** 28 searched; 4 started at AI Low and 3 of those reached Human High in two rounds (B384, R37-CHEST-2; B337 stuck at Medium); 24 started at AI High and 1 reached Human High (B316). Checks: about 165 for the 28.

## Round 3 on the near misses, and B136's step 2 (turn 96, `edit-search-h98/`)

64 proposed, 37 kept, 45 checks; locks in `LOCKS.json` (none dropped). Winners each got a second check:

| Paragraph | Taken | Second check | Where it sits |
|---|---|---|---|
| B437 | "first. The resources below come after that." → "first, then go to the resources below." (on top of rounds 1-2) | [Human High 18](https://www.pangram.com/history/d5d7e02a-55bb-4bac-a851-cda1e012d173) | **in** |
| B165 | "acting on" → "that's acting on" (on top of round 1's "whether the nausea is from") | [Human High 28](https://www.pangram.com/history/5b32f932-86dd-4eea-b81a-99d293e8285f) | **in** |
| R37-CHEST-LIST | "Hard movement" → "Strenuous movement" | [Medium 4 + High 55](https://www.pangram.com/history/7569ab0c-439a-45e7-a9a4-b52530bfc979); then "worsening" → "getting worse", [Medium 5 + High 55](https://www.pangram.com/history/486d8078-6763-44a0-a696-ed5e5c1134ab) | not in: the first item, four words, reads Medium alone |
| B136 | step 2 alone read High with "If you can get hold of it," | the whole block: [Medium 58](https://www.pangram.com/history/bbb237e6-7bac-4e84-a8b9-ef629b7b48a2) in the same place, across steps 2 and 3 | not in: the block segments differently from its steps; both steps read High alone |
| B387, B95, B337 | nothing reached High | - | as they are |
