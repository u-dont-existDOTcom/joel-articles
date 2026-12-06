# AI slop that passed Pangram: his edits of text that already read Human

Joel, 2026-11-28 15:19 UTC: "i also want you to keep track of whenever i edit a section because it doesn't get my
points across, try to develop some understanding of which sections might be ai slop even if they pass pangram high conf.
you surely already have many of my edits like this saved but probably you haven't been using them if they didn't
directly help with pangram, you prob just tagged them as "only author could do this" but should have tagged as "pangram
passed ai slop" or whatever else you can figure out more specifically about why i might have edited it."

The rule is R-slop-that-passed in [the rule tree](../../rules/README.md). Each time he edits a passage because it
doesn't get his point across, the passage goes in [entries.json](entries.json): the version he fixed, how it read in
Pangram (each check's link and windows), his version, his words, and what the version lacked, said specifically. That
last part is the editor's reading, marked as such, until he confirms it. An edit is put down to "what only he could
add" only for the fact or story itself; whatever else it fixed is a fault the editor could have seen.

## The record so far

**1. Romance, "Things get tricky fast" (his edit of 2026-11-28).** An earlier, nearly identical wording read Human,
High, in one window, three times: [2026-11-07](https://www.pangram.com/history/dd569cb2-3b4c-4f43-bebe-d9043481e166),
[2026-11-23](https://www.pangram.com/history/ec654e49-002c-49c2-9390-b49bbc0a0af6) and
[2026-11-24](https://www.pangram.com/history/8d300648-e283-4b37-842c-ff05f7caeaf5). The version he rewrote changed a
few sentences after that and wasn't checked itself. He rewrote all of it. What it lacked, in our reading, which he
confirmed (2026-11-28 18:52 UTC: "your reading of romance rewrite is right"):

- **his point**: ask people you trust about a new partner, early, because it gets harder to hear them the longer you
  wait. The section never said it;
- **what the reader does**: it described what couples do ("Couples withdraw from friends ...") where his speaks to
  "you";
- **plain words**: "the romantic dyad", "the only reality in the room";
- **no tidy closers**: "The relationship can close off at exactly the point when both people most need a view from
  outside it.";
- **no hedge that dilutes the point**: "Sometimes withdrawing isn't wrong.";
- **no short robotic lines**: "Friends hear less. Sharp questions start to feel rude.";
- **a pointer that says where**: "I'll come back to that." against his "I'll expand on ... in Don't Make Your Partner
  Your Whole World.";
- and his own story, which is his to add (the first wife, the OKCupid profile).

**1b. Romance, "Robes do nothing." (his edit of 2026-11-28, in the live post).** The sentence read Human, High, inside its section twice ([2026-11-07](https://www.pangram.com/history/8e351ac3-9991-4c6a-a94d-5446e7329aba), [2026-11-23](https://www.pangram.com/history/5491aa0f-687d-45bc-afe0-aa705c2e9ac3)). He made it "Robes are a cool disguise." What it lacked, in the romance lane's reading (entry `romance-robes`): it said what robes don't do, the "X does not Y" line his saved preference calls AI, where his says what they do in the story that follows (hide an abuser), in the exact word and his wry voice.

**1c. Bad trips, "If the Trip Feels Amazing" (his rewrite of 2026-12-06).** My version of the section read [Human, three windows High and two Medium](https://www.pangram.com/history/79ed4656-7b68-4520-9b21-46c09a6fac78). He rewrote all of it: "the whole section actually sounded super lame and generic". What it did, in the lane's reading, which he confirmed the same day (entry `bad-trips-amazing`; "yes exactly ... not just labeling stuff as if it solves everything"): it named the reader's thought from outside ("Psychiatrists call thoughts like these grandiosity") where his gives a test to try on it; it said the earlier rule again where his gives a reason turned on the reader's own aim; it put an instruction before its reason; and it left out two points of his. The rule is R-reason-not-label, and the whole guide was read for the same fault the same turn ([fourteen findings](../../articles/bad-trips/humanize/h91-20261201/RESULTS-H107.md)).

**2. The places where an edit of his was put down to "what only he could add"** (27 in the lessons, the replay results
and the old gate), re-tagged by a fresh reader: [RETAG-20261128.md](RETAG-20261128.md). 11 were faults the editor
could have seen without him, 13 were really his (a fact, a story, a decision, an opinion), and 3 weren't about an edit.
In 7 of the 13 his fact came with a wording fix that the tag hid. The faults that recur:

- empty abstract words where a thing should be named ("meaningful", "prepared correctly", "quality mattered
  enormously", "the power", "capacity");
- a passage that describes and never says the point or what to do, then ends on a closer;
- in cautions, a hedge the evidence doesn't back, the conditions before the consequence, "it's fine to" for an
  instruction, a risk with no reason given;
- emphasis added to sound human ("or you just stop caring"), taken for his voice.

**3. A gray area he named (2026-11-28 18:52 UTC).** "when i look at the inner child therapy guide i see a lot of stuff
that looks like ai wrote it still, like it lacks character, it's in there to tick some boxes, handle edge cases, etc
as a formality almost, which i don't like but i also don't necessarily know what to do about it". A kind of its own:
**box-ticking**, a passage there to cover a case or a caveat as a formality, with nothing of the writer in it, which
can read Human High. Passages of this kind go in the record as they are found, with the article and why each reads
that way. His plan: "we can practice working on making generic prose sound more human without adding actual lived
experiences at some point after you have collected enough samples (or i guess categorized the ones you have)".

**How the edits he made before this record are found.** He asked (2026-11-28 18:52 UTC) whether the many sections he
replaced after they read Human High can still be found. They can, wherever both versions are in Git: his versions on
the marking pages (each answer holds the text he replaced), the masters he edited, and his published posts against
the last version a lane gave him; for each, the Pangram records say whether the version he replaced had read Human
High in every window. That search is promise 29 in the bad trips lane's
[PROMISES.md](../../articles/bad-trips/PROMISES.md), after the bad trips guide.

**4. The sweep of his collected fixes (2026-11-28 and 29; [FINDINGS.md](sweep-20261128/FINDINGS.md)).** Every pair of the 109
collected on 2026-11-12 (the version he replaced and his version) checked through the API, the replaced versions
predicted blind first by fresh Fable readers (85 of 109 headlines right). **27 of the 109 versions he replaced already
read Human High in every window**; his own versions read so in 72. A fresh reader sorted the 27 by what each lacked
(its reading, his to confirm): only 2 were mainly his own fact or story; the most common faults were abstract or empty
words where a thing should be named (12), his point missing (8), wrong or misleading content (8) and compressed
sentences (7); box-ticking came up in 4.

**5. Could the editor have done them itself? (2026-11-29, [replay-20261129](replay-20261129/RESULTS.md)).** A blind reader
couldn't tell which of the 27 needed him (it missed both the sorter's). Blind writers working from the lessons kept
16 of 25 Human High, but a judge found only 1 fixed what his version fixes and 4 partly: what they missed was mostly
his names, examples, cuts and precise findings, so a visible fault often has a fix only he knows.

**What the record can't show yet.** Of the 111 fixes of his collected on 2026-11-12
(`articles/bad-trips/humanize/h46-20261112/his-fixes/PAIRS.json`), only 6 had their version checked in Pangram as it
stood before his fix, and none of those had read Human High: the lanes checked text they meant to change, not text that
already passed. [find_passed.py](find_passed.py) does that count. A first try matched checks by the first 200
characters and took three checks of his own versions for the versions he fixed; the reader caught it, and it now
matches the whole text. So from now on, when he edits a passage, the lane looks up how that version read before
recording it.
