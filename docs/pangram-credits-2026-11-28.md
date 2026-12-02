# His Pangram Professional credits, 2026-11-28 to about 2026-12-05: what they go to

Joel, 2026-11-28 19:19 UTC: "i just logged into my pangram pro account btw, i didn't realize it has 15000 gui credits and
$200 api credits that i have to use in a week, do you think you can make good use of them for learning?"

## What they buy (Pangram's pages, read 2026-11-28)

- **Dashboard (GUI) credits:** one credit is 100 words, rounded up, and the Professional plan has 15,000 a month
  ([what is an AI detection credit](https://www.pangram.com/knowledge-hub/what-is-an-ai-detection-credit)): 15,000 checks
  of up to 100 words, or 7,500 of up to 200.
- **API credits:** the Professional plan includes $200 a month; text with Pangram 4.1 costs $0.05 per 100 words, and the
  bulk text API is 20% less ([pricing, developers](https://pangram.com/pricing?category=developers)). A paragraph of 101 to
  200 words costs 10 cents, so $200 is about 2,000 paragraph checks. `tools/humanization/pangram_api.py` uses the
  realtime route; the bulk route is asynchronous and would need adding.
- The API is the route that scales: each GUI check is several browser steps, so the GUI credits are used where the
  dashboard can take many texts at once (to be checked), or by him for his own fine-grained pairs.

## What each part teaches, in order (all of it work he asked for)

| # | What | Why it teaches | Rough cost |
|---|---|---|---|
| 1 | Finish the bad trips guide (112 of 222 blocks left after turn 78), each block by itself, then its section | his first priority; every check is a labeled example too | about $30 |
| 2 | Promise 29: every version he replaced, in every lane, that was never checked (6 of 111 of his collected fixes were), checked now | finds the slop that passed (his question of 18:52 UTC) and gives the gray-area samples their categories | about $20 |
| 3 | Minimal pairs on his fixes that made several changes: one change per check | which of his changes moved the reading (R-his-kept-words-teach-pangram); lessons rest on evidence, not on a guess like the first smooth lesson | about $20 |
| 4 | Context tests: the same sentence beside different neighbours, and in its section | when a sentence gets a window of its own (lesson bad-trips-2026-11-28i) | about $10 |
| 5 | Blind tests of the lessons at scale: fresh writers rewrite paragraphs he fixed, from the lessons alone | which lessons produce High; the samples so far were 1 to 3 rewrites | about $20 |
| 6 | The Pangram stand-in's data (promise 23, card C17): paragraphs of his posts and of our drafts, by themselves and in sections, with a held-out set | a model of where Pangram's windows fall, to choose what to fix; tested on checks it hasn't seen | the rest, about $100 |

Every check goes through the ledger with its prediction first, as now. Results and what each part found go in this file
as they come.

## Where it stands

- **2026-11-28, turn 79.** His second key (21:36 UTC: "use the one you have now and then when that runs out you switch to" it) is
  in `pangram_api.py`: on HTTP 402 it moves to the next key by itself. Key 1 ran out during the turn; the runs went on with
  key 2. Part 1: DMSO and Remedies Needing Caution done (Human High 678 and 189 in one window); Shungite, Holy Water reads AI
  as a section though each paragraph reads High alone. Part 2: the sweep of 109 pairs of his fixes is running on his laptop;
  101 pairs back so far, 24 of the versions he replaced read Human High in every window
  ([FINDINGS.md](slop-that-passed/sweep-20261128/FINDINGS.md)).
- **2026-11-29, turn 80.** Part 2 done: all 109 pairs back, 27 replaced versions read Human High in every window, sorted by
  what each lacked ([FINDINGS.md](slop-that-passed/sweep-20261128/FINDINGS.md)). Part 1: Shungite, Holy Water down to one
  paragraph. Key 1 is out of credits; key 2 carries the rest.
- **2026-12-02 (his messages of 14:52 and 15:07 UTC).** About $180 of API credit and 14,000 dashboard credits were left: the plan's parts 3 to 6 waited behind the bad trips guide, and the article lanes use only a few hundred checks each. His answers: no checks of already humanized articles (he gets free whole-article scans), none of Hearthwork's paragraphs (they all read AI High), yes to training data for the stand-in, Codex for the easy work, and a test of his own: rewrite human writing under his rules to see how they may still make it read AI. A lane of its own does this now: [the handoff](../research/pangram-data-20261202/HANDOFF.md). First results: 30 of 30 human paragraphs from before 2021 (ten from research papers) read Human High alone, so no human corpus is collected; and of 20 of them rewritten, every window stayed High in 3 after a plain AI rewrite, 9 after Codex under his rules, and 20 after Fable under his rules; told the text read AI, as a lane writer is, Codex under his rules kept High in 17 and Fable in 20 ([the pilot](../research/pangram-data-20261202/t2-slopify/RESULTS.md)). A test ten times the size runs on his laptop without Claude.
