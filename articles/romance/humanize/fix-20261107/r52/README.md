# r52: his whole-post check of the five moves, and the moves in his post

His message of 2026-11-29 02:58 UTC: the two result pages of his Pangram extension on the temporary drafts made at
2026-11-28 19:36 UTC (phase 2 of his contents picks with the five moves he approved; `experiments/toc-20261128/apply/`).

## His check ([RESULTS-whole-moves.json](RESULTS-whole-moves.json), every window, read from the result pages' props)

- [Draft A](https://www.pangram.com/feed/1345a101-5a2f-467b-92a6-ead065e450a2) (start to "Exclusive or Poly?", 11,443
  words): Human Written, document confidence High; 7 windows, every one Human High.
- [Draft B](https://www.pangram.com/feed/1c5c2fdc-5dde-456c-8869-c9b5d721ae61) ("The Relationship as Crucible" to the
  end, 10,704 words): Human Written, High; 19 windows, 12 Human High and 7 Human Medium. The Medium ones are 2 to 22
  words at the edges of Pangram's segments, each with an AI likelihood of its own (1e-12 to 1e-15 against 1e-20 beside
  it): a sentence split off. None is in a paragraph the moves changed.

## Each split-off sentence's paragraph by itself (lesson romance-2026-11-27b)

Through his API key (key 2; key 1 had no credits left), predictions first in the ledger (#349 to #356),
[TEXTS-R52.json](TEXTS-R52.json):

| Paragraph | Medium window(s) | By itself |
|---|---|---|
| "But in some sense, being the one who's supposed to be more childish" (Invite Roles, Don't Demand) | B 3 | Human High, one window ([result](https://www.pangram.com/history/53946041-703a-4886-8331-a8c2db6c1a89)) |
| "Many people ask this question of honesty" (What Will Honesty Do?) | B 7, B 9 | Human High ([result](https://www.pangram.com/history/0582c4fb-620b-4711-8d36-495dda7ddac8)) |
| "Before having or adopting children", with the paragraph before it (33 words alone) | B 11 | Human High ([result](https://www.pangram.com/history/6adfd461-94c5-415b-9d26-ca5d32dda76e)) |
| "Once you're out, you can see things" (After Leaving) | B 13 | Human High ([result](https://www.pangram.com/history/af93110a-f724-4b9b-911f-16764d5230b6)) |
| "Spiritual practice during an ending is critical" (After Leaving) | B 15 | Human High ([result](https://www.pangram.com/history/e96d57e3-20c6-4ef2-b3c8-d6cb06edb1dc)) |
| "It took me many decades to figure out" (Tough Love) | B 17 | Human High, but its last sentence Human **Medium** alone (18 words) ([result](https://www.pangram.com/history/798aa981-6afc-414b-98ee-9e7a98539968)) |

Five were window edges. The sixth read weak by itself: "Then it treats the predictable failure as privately
caused as well, like mold that grows out of nowhere." His way 8, the short line joined to the long sentence it finishes
(lesson bad-trips-2026-11-28j), no word changed:

> It tells them that sealed room should provide all the fresh air you'd get from a lover, family, community,
> therapist, and so on, then treats the predictable failure as privately caused as well, like mold that grows out of
> nowhere.

The paragraph by itself: one window, Human High ([result](https://www.pangram.com/history/31f4342d-e998-4fcc-97f0-22b393f0a72f)).
"Tough Love" whole with it in (617 words): one window, Human High ([result](https://www.pangram.com/history/6be14862-7857-4e7d-adb8-d02ce881e49f)).

## In his post (2026-11-29 03:07 UTC, no email)

`experiments/toc-20261128/apply/apply_contents.js`, `phase2({dispatch: true})` on the post's editor with `PLAN.json`
(phase 2, the five moves, the "this conversation" link to "The Flaws Conversation" from the flow read, and the join
above): it checked the outline against the approved one first. Title and social title "Updated Nov 29, 2026"
(R-update-date); Update through `tools/humanization/substack_update.js` (its one box, "Schedule time to publish",
unticked; `email_sent_at` still 2026-05-09).

Read back as a reader ([LIVE-BODY-20261129-moves.html](../../../experiments/toc-20261128/apply/LIVE-BODY-20261129-moves.html)):
73 headings in the approved order, all 12 section links land, 10 dividers, no curly quote; the opening's new sentence,
the turtle line and the join are in, the dropped line is gone. Against the post before: five paragraphs changed (the
opening, the three link-word sentences, the mold paragraph), one new (the turtle line), one gone (the psychedelics
part's line).
`SECTION-LINKS.json` rebuilt from it; `ARCHITECTURE.md` follows the new order.

The game: the five cards that show their "Article source" line were checked against the new headings; the one renamed
heading ("Psychedelics & Other Tools" to "Psychedelics for Couples") is named by no card, so nothing new for the game
(conflict-06's old names were already noted for the next card version).

The two temporary drafts (A 223926381, B 223926513) were deleted on 2026-11-29 at 12:58 UTC on his yes ("yes delete"):
each checked first as unpublished with its temporary title, each then answers 404; the live post untouched.
