# The two reads before publishing, both Hearthwork manuals, 2026-12-23

Read on the manuals as they stood at 02:57 UTC (`GROUPS-READ-COPY.md`, `PAIRS-READ-COPY.md`: the manuals without block ids and section addresses).

## Word for sense

Eight fresh Sonnet readers, five parts of the group manual and three of the pairs, three planted errors in each. **Recall 24 of 24; every block read** (`sense_read.py score`: exit 0 for both). The non-word net found 52 and 37 words not in a dictionary, all names, addresses, abbreviations or real terms.

| Where | Finding | Outcome |
|---|---|---|
| G044 | "feel a little at a time of something that might otherwise" is garbled | fixed: "feel a little at a time what might otherwise" ([High 115](https://www.pangram.com/history/bb7c497a-d942-4a1c-87a7-3c905de5bfc0)) |
| G323, G325 | "joined circle" for "joint circle" | kept: July's term, from Restorative Circles |
| G376 | "You don't have to give up the possibility of a love affair to put a clean end to the counseling partnership first" says it backwards | fixed: "..., but put a clean end to the counseling partnership first" ([High 62](https://www.pangram.com/history/03e2e476-dfd7-47f3-b4b6-f895fe8244bf)) |
| G448 | emergency services "only if that's what they agreed to", and step 6 | kept: his R7 answer, and Q1 on page 8 ("agree with you") |
| P075 | "feels a lot longer" with nothing after it | kept: longer than a minute, as people say it |
| P215 | "a lot of people", then "the parent you inherited" | kept: the italic words are the name of the thing |
| P243 | brahmavihārā, singular for four | kept: brahmavihārā is the Pali plural |
| P498 | touch "doesn't give you that same prediction" | fixed: "doesn't tell you the same thing" ([High 64](https://www.pangram.com/history/9c227a76-7db2-401d-a259-7bb9fa5ad447)) |
| P428, P566 | feelings that "have gotten directed at you" | kept: plain American English, and the transference it names follows |

## Contradictions

Two fresh Opus readers, one for each manual: 28 items in the pairs manual, 61 in the group manual. Every quote is on its line, and every item has an outcome (`contra-pairs/FATES.json`, `contra-groups/FATES.json`; `contradictions.py check` passes): 22 the text explains, 55 about two different things, 7 settled, and 5 items that come to three questions for him (`../review/REVIEW-FINAL1.md`).

What was fixed, each with its own check in Pangram (`../../checks/whole-manuals/RES-whole-16.json`, `RES-whole-17.json`), all High:

- **Crying a whole turn** (P114, P512, G048). July says "cry without saying why"; the rewriting had made it a whole turn of crying, against the manual's own warning that forty minutes of sobbing can retraumatize. July's claim is back.
- **AI and your own part of a session** (P465). The group chat's rule forbade what the pair's agreement allows; it now has the group manual's sentence.
- **"Bring it to the group tomorrow"** (G208, G416, G542). The group may not meet the next day; "tomorrow" is out.
- **Choosing partners in Session 10** (G352). The class has home pairs by Session 5 or 6; the participants now settle who they're going on with.
- **The contents lists.** Five entries still had July's names for their sections.
