[his answers, the cases | docs/lessons/2026-12-03-0008-neuro.md]
([APPLIED-X1202D.json](../../articles/neuro-de-armoring/humanize/fix-20261108/x1201a/APPLIED-X1202D.json)).

- **W-P59, his UMP "Who this is for", split in two.** He approved it, and said: "i was quite confused about whether
  your version was all human high. re-read this with all these links. it should tell me "the suggestion is Human high"
  because that's what pangram says about it to me". The card's "Pangram on the suggestion" line listed nine checks of
  eight versions.
- **W-P61, his Scott UMP paragraph.** His version reads Human High in one window
  ([his check](https://www.pangram.com/history/b2bafcc8-996d-4cf8-9886-ff01ebd4e577)), 93 words cut to 63. His words:
  "again very confusing, you're supposed to say, "Here's my best try: ... " instead you give me a whole bunch of
  versions and i don't know what to click." and "ok your version was bloated and 3rd sentence was in the wrong place".
  He put the tolerance drop beside the cravings ("his ketamine/LSD cravings and general psychedelic tolerances fell
  hard"), and cut "You can't prove from this whether UMP rebuilt his D3 receptors overnight" and the long sentence
  after it to one: "This case suggests that in the right person, UMP can help rebuild synaptic membranes and recover
  dopamine receptors."
- **W-P69, his serotonin syndrome paragraph.** His version reads Human High in one window
  ([his check](https://www.pangram.com/history/546336d0-e8eb-4d55-8a86-01c078905268)), 216 words cut to 88. His words:
  "your version was so bad, way bloated and failing clarity and point-first flow as usual". He opens on what to do and
  gives the reason after it ("Avoid mixing 5-HTP with anything else that raises serotonin, like antidepressants or
  MAOIs, as this can cause serotonin syndrome"), cuts the case report and the ayahuasca and iboga detail the article
  gives elsewhere, and says the iboga waits in one sentence that rises ("Wait a day after a low dose of iboga, or a few
  days for a medium dose, or even weeks after a huge visionary dose"). Three of the four links his plain version drops
  went back on the words that carry their claims (gate E380); the case report went with its story. The warnings he cut
  (no 5-HTP while microdosing iboga, nor with harmalas) are still in the article's safety section and its plan.

[neuro-2026-12-03a, b and the error | docs/lessons/2026-12-03-0008-neuro.md]
## The lessons

- **neuro-2026-12-03a. A card's "Pangram on the suggestion" is the card's own suggestion, its reading said first in
  plain words.** "Human High, one window", then its link; for a split, one reading for each half. My other tries are at
  most a sentence of "why", never a list of links, and a teaching card says "my best try" once. R-stuck-paragraph
  ("with what was tried" now means a sentence, not every version); `suggestion_review.py` refuses more than two links in
  that line on pages built from today.
- **neuro-2026-12-03b. When single edits leave a window below High round after round, read for what the reader can
  lose: an edit search can't cut.** Three or four rounds of single edits on P61 and P69 (their sense read first, then
  Pangram) never got them to High; his fixes were cuts of about a third and a half, the point first inside each
  sentence, and facts of one kind put in one clause. R-edit-search and R-cut-repeats, with his two fixes as examples.
- **My error: the edit search ran on his own words.** R-edit-search leaves his words out; I ran it on P61, P66, P69 and
  P71, which are his card versions. Its results went to him on cards, and nothing went in without him (P66, which did,
  came out the same turn), but the rule left them out, and on P61 and P69 its single edits were the wrong tool anyway
  (lesson b).


[R-stuck-paragraph | rules/TREE.md]
#### R-stuck-paragraph | Fix what can be fixed before asking, then ask in his words
- **Rule:** A paragraph with AI tells the editor can see is fixed, not shown to him. When no next fix is left and no other strategy is worth a try (R-keep-strategy), one or two paragraphs he could teach the most from go to him, each as the best faithful version with what was tried, in his sentence: "I can't find any more AI tells here, and I see some human tells, like these... can you help show me the tells I'm missing?", naming the human tells found or saying plainly that none were. The card shows one best try, and its "Pangram on the suggestion" line is that try's reading alone, said first in plain words ("Human High, one window") with its link; what else was tried is a sentence, never a list of every version.
- **Why:** Joel, saved preference: "why can't you fix them? why did you even show me these if you see AI tells in them? what is it you need help with?" and "for each thing you need help with, you always need to tell me" Joel, 2026-12-03, on a card whose reading line listed nine checks: "it should tell me "the suggestion is Human high" because that's what pangram says about it to me", and on another: "you're supposed to say, "Here's my best try: ... " instead you give me a whole bunch of versions and i don't know what to click"
- **Checked by:** judgment; `suggestion_review.py` refuses more than two links in "Pangram on the suggestion" on pages built from 2026-12-03.
- **Stages:** humanize, show
- **Links:** builds on R-keep-strategy; builds on R-budget; goes with R-never-cut-important; goes with R-human-tell
- **Replaces:** audit cards C05, C15, C20; AGENTS.md "Ask him as soon as the first method is spent"; gate E373; lesson bad-trips-2026-11-07c; his saved preferences (second half), 10
- **Status:** active
- **Record:** 2026-11-28, audit card C05, approved. "Changes approach when tries fail the same way" is gone, after the rules check found it against his note on C01 (R-keep-strategy). 2026-12-03, lesson neuro-2026-12-03a: one best try, its reading said first.

[R-edit-search | rules/TREE.md]
#### R-edit-search | On trial: a near miss gets an edit search first, many single edits read for sense, then checked at once
- **Rule:** On trial in the bad trips and neuro de-armoring lanes: when a paragraph reads Human with some window below High, the first try is an edit search. Codex proposes about eight single edits (one place each, a word to about eight words, of the kinds that turned such paragraphs High), the editor may add its own, a fresh reader judges whether each keeps the meaning and reads right, only the edits the reader keeps are checked in Pangram, each by itself and all in one round, and the editor takes one that reads Human High. When none does, the next try starts from the near miss (R-start-from-near-miss). A paragraph that reads AI, and his own words, are outside it. An edit search can't cut: when rounds of single edits leave a window below High, the paragraph is read for what the reader can lose (R-cut-repeats) before another round. Each search is recorded (paragraph, edits proposed, kept and checked, found or not) so that the trial can be compared with the usual way before it becomes the default in every lane. `tools/humanization/edit_search.py` runs it.
- **Why:** Joel, 2026-12-02: "yes try the faster way", answering whether the two articles he is on should check several single edits at once instead of one rewrite per try; and, on the order: "isn't it pointless to test pangram before the sense check tho?" Replayed on 20 past near misses, one round found an edit reading Human High that a reader kept for 11, among them 10 that the lanes had needed 2 to 4 more tries to fix (research/pangram-data-20261202/t5-fast-loop).
- **Also:** the author's locked words in a paragraph (an applied owner edit's `must_contain_exact` and `must_contain` strings, a keep-as-is quote) go in the search's `LOCKS.json`, and the tool drops any edit that changes them before the reader sees it. Bad trips, 2026-12-02: a reader kept an edit that rewrote "the other on your solar plexus just under your chest", his wording on the keep-as-is list, because nothing told the search it was his; it was caught only when it was about to start round 2. And a winner gets a second check before it goes in (B165's read High 26, then Medium 23).
- **Checked by:** tools/humanization/edit_search.py (digits, links and the locked words by code; the sense by a fresh reader, before any check).
- **Stages:** humanize, check
- **Links:** comes before R-start-from-near-miss; builds on R-reads-well-first
- **Replaces:** nothing.
- **Status:** active (on trial in two lanes)
- **Record:** 2026-12-02, lessons pangram-credits-2026-12-02a and b; a fresh reader's flag (made the default before the live trial) answered by scoping it to the trial he approved; his question on the order answered by putting the sense check first. 2026-12-03, lesson neuro-2026-12-03b: four rounds of single edits on two of his paragraphs never reached High; his own fixes cut a third and a half.

[R-cut-repeats | rules/TREE.md]
#### R-cut-repeats | Cut a repeat, a second explanation or filler when the article reads better without it
- **Rule:** A repeat, a second explanation of something already explained, or filler that a model drafted is cut when the article reads better without it, whatever Pangram says, and anything only that copy said moves to the place that stays. An example, a term's explanation or a reason that adds understanding stays, and so does a qualifier the claim needs. A sentence that seems to restate or reassure is read for what it does before it is called a repeat. A cut is made only when no important meaning is lost; a sentence that implies something the reader should do is completed, not cut. A Pangram result is never the reason for a cut; the one exception he allowed is a title like "Dr." dropped as a hack, last (R-hacks-last).
- **Why:** Joel, 2026-11-06: "make the cuts regardless of pangram if it makes the guide read better, that was what we were supposed to do already prior" Joel (old gate, no date recorded): "overcompletion is when you already have it explained and then you explain it again." and "as much as possible we should be deduplicating because i feel the article is really too redundant" Joel, 2026-10-17: "you can only cut if it isn't losing important meaning or there's no good way to merge" Joel, 2026-12-02, on my 60-word agmatine conflict warning beside his 45-word one: "youurs was way bloated"
- **Example:** his warning is as long as the reader needs to act: "Serine can't help learning happen during an exposure therapy or EMDR session if you are also taking agmatine, since they work in opposite ways on the NMDA receptor. For exact timing between them, see the Glutamate Shield section." Mine (60 words) gave the reason as each substance's mechanism, named more kinds of session, added "so it's better kept for calming storms", and put the timing rule in brackets.
- **Example:** his serotonin syndrome paragraph, 216 words to 88 (2026-12-03): he opened on what to do with the reason after it ("Avoid mixing 5-HTP with anything else that raises serotonin, like antidepressants or MAOIs, as this can cause serotonin syndrome"), cut a case report and detail the article gives elsewhere, and said the iboga waits in one rising sentence; his Scott paragraph, 93 to 63, put the tolerance drop in the cravings' clause and cut a hedge sentence and a long restatement to "This case suggests that in the right person, UMP can help rebuild synaptic membranes and recover dopamine receptors." His words: "your version was so bad, way bloated and failing clarity and point-first flow as usual".
- **Checked by:** judgment.
- **Stages:** sense, humanize
- **Links:** goes with R-cuts-shown; goes with R-never-cut-important; goes with R-link-not-repeat
- **Replaces:** audit cards C06, C29; gates E209, E210, E257, E260, E328, E378; lessons bad-trips-2026-11-06a, bad-trips-2026-11-11 (every other place goes), neuro-2026-12-02d (his short warning); "each sentence they can lose goes" in AGENTS.md; "Cut a sentence that restates, sums up or reassures" in the old gate; "Cut the hedge or the filler sentence" in EMULATE-FALLBACK.md; the two "My pick" lines in CLARITY-READ.md; his saved preferences
- **Status:** active
- **Record:** 2026-11-28, audit cards C06 and C29, approved; the repeat rule and the overcompletion rule made one, as his note on C07 asks ("in general merge any rules that could be merged").
