# The last somatic addition, live (2026-11-28, turn of 09:44 UTC)

His answer on card A1-TEACH-2 (09:44 UTC, [../answers/ANSWERS-C1127B-A1-20261128-0944.json](../answers/ANSWERS-C1127B-A1-20261128-0944.json)):
Revise, with his version of the whole section, and his check of it,
[Human Written, one High window over all 328 words](https://www.pangram.com/history/f8c3bc68-d6eb-4694-ba54-2671741ab8c6)
(read back from his history: its text has the same SHA-256 as his version;
[../pangram/HIS-CHECKS-C1127B.json](../pangram/HIS-CHECKS-C1127B.json)). His notes: "AEDP was too vague (stays with
you)", "\"what that's like\" was too vague", "\"all three\" vague referent, and not the best connecting intro".

## What went in

| Post | What | Where | Its check |
|---|---|---|---|
| The somatic guide (post 201523223) | "Can't Stay With a Feeling?" (A1, his version: h2 and five paragraphs, the three therapy names linked as on the card) | the end of Layer 3, after Brainspotting's further-reading line, before "Layer 4: Unstick the Memories You Can Actually Point To" | [Human High, one window (his)](https://www.pangram.com/history/f8c3bc68-d6eb-4694-ba54-2671741ab8c6) |

How: [../scripts/make_draft31.py](../scripts/make_draft31.py) (his version, the links put back; the links change no word he
checked) → [make_plan_a1.py](make_plan_a1.py) → [PLAN-A1.json](PLAN-A1.json); then [../apply-c1127/insert.js](../apply-c1127/insert.js)
in the post's editor, in the desktop app's browser pane: one transaction, the six blocks parsed with the editor's own
schema, put in before the anchor heading (found once, by level and text, with the further-reading line before it
checked), every block's text checked against the plan before dispatch; the three links external (new tab). Then Update
with `tools/humanization/substack_update.js`: the dialog had one box, "Schedule time to publish", unticked (a dry run
first). No email went: `email_sent_at` is empty.

The date, as his rule says: the title's "(Nov 27, 2026)" is now "(Nov 28, 2026)"; the post has no date in its social title.

Before it went: the word-for-sense read ([../sense-c1128/](../sense-c1128/out/SCORE.json)): one fresh Fable reader on A1
and the four texts that went live yesterday (954 words, three planted errors, all three found, every block read). Two
other findings, both in his words already live, go to him on cards (the turn's report): "Instead of EMDR's mechanical
approach." stands as a sentence of its own in "Imagery Rescripting"; and in "Pain That Won't Quit?" "I'd start with the
second, and otherwise with the first" comes right after "comparing EAET with PRT", so "the second" can be read as PRT.
Its third, the h1 of "Pain That Won't Quit?", is his on purpose (a branch at the level of the Layers).

## The live post after the update

Fetched through his laptop ([LIVE-SOMATIC-POST-20261128.json](LIVE-SOMATIC-POST-20261128.json); as Markdown,
[LIVE-SOMATIC-20261128.md](LIVE-SOMATIC-20261128.md)): updated on Substack 09:49:52 UTC; the section in, in order
(Brainspotting, Can't Stay With a Feeling?, Layer 4), word for word draft 31 with its links; nothing else in the body
changed since yesterday's fetch. 37 sections (`articles/somatic-therapies/LIVE-SECTIONS.json`); `tools/humanization/depends.py
check`: 0 changed (18 points). His "over age 60" is on the guide's keep-as-is list (`articles/somatic-therapies/KEEP-AS-IS.json`,
his answer of 09:44 UTC).

`articles/BUILT-ON.json`: the Self-Hypnosis guide is built on both guides; he asked to carry the five changes into it
("yes i want to carry changes into self hypnhosis guide also once we're done"), recorded under each edge.

## The two slips, fixed (turn of 19:24 UTC)

His answers on the sense cards ([../answers/ANSWERS-SENSE-20261128-1924.json](../answers/ANSWERS-SENSE-20261128-1924.json),
exported 19:24 UTC): SR-A2 and SR-A3 **approved**, no comments. Both had been checked first, the paragraph as it would read
([SR-A2, Human High, 86 words](https://www.pangram.com/history/0a180b99-cd81-482a-9511-43076442c3d4);
[SR-A3, Human High, 70 words](https://www.pangram.com/history/e44b7799-c051-49fb-9bcd-0a511ac91399);
[../pangram/RESULTS-add1128-1.json](../pangram/RESULTS-add1128-1.json)).

| Card | Where | Before | After |
|---|---|---|---|
| SR-A2 | "Imagery Rescripting", paragraph 1 | "Instead of EMDR's mechanical approach. The Imagery Rescripting therapist is there with you ..." | "Instead of EMDR's mechanical approach, the Imagery Rescripting therapist is there with you ..." |
| SR-A3 | "Pain That Won't Quit?", paragraph 5 | "I'd start with the second, and otherwise with the first." | "I'd start with EAET, and otherwise with PRT." |

How: two text replacements in the post's editor (each found once, the paragraph's text checked against the card before
dispatch), the title's date already "(Nov 28, 2026)", Update with the guarded update (a dry run first; the one box,
"Schedule time to publish", unticked). No email went.

The live post after it, fetched through his laptop ([LIVE-SOMATIC-POST-20261128b.json](LIVE-SOMATIC-POST-20261128b.json);
as Markdown, [LIVE-SOMATIC-20261128b.md](LIVE-SOMATIC-20261128b.md), by [live_md.py](live_md.py) with the suffix "b"):
updated on Substack 19:30:17 UTC, `email_sent_at` empty; the body differs from the morning's fetch by exactly these two
changes, each the approved paragraph word for word. 37 sections (`articles/somatic-therapies/LIVE-SECTIONS.json`);
`tools/humanization/depends.py check`: 0 changed. `articles/BUILT-ON.json`: nothing to carry into the Self-Hypnosis guide
(its pointers quote neither sentence).
