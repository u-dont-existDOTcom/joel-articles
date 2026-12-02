# Pangram credits lane: data and experiments (handoff, started 2026-12-02)

**What this lane is for.** Joel's Pangram Professional credits run out about 2026-12-05 (14,000 dashboard credits and $180 of API credit left on 2026-12-02). The article lanes use only a few hundred checks each, so this lane spends the rest on checks that teach: training data for a Pangram stand-in, and tests of his humanization rules. The plan and its history: [docs/pangram-credits-2026-11-28.md](../../docs/pangram-credits-2026-11-28.md).

**His decisions (2026-12-02, 14:52 and 15:07 UTC), word for word:**
- "i get free whole article scans anyway and you don't need to check community, hyppnosis or other already humanized articles"
- "yes i want to get training data for pangram"
- "yes use codex for the stuff it can do, avoid using my claude credits for easy work, that should be a uda rule" (done: universal-dev-architecture pull request 512, merged, `patterns/delegate-easy-work-to-cheaper-models.md`)
- "i don't have a collection of other people's pre-ai writing. but i'm also not sure how useful that will be, i have never seen pangram flag human writing, except for some very polished research papers. you could check like 10 example paragraphs in a suspect genre to see if it's worth collecting more."
- "what i was thinking that might help is taking human writing and then rewriting it with my humanization rules to see how it might still be slopifying human writing"
- "actually no you don't need to check the hearthwork paragraphs, that doesn't make sense, we already know they all score ai high"

## Where it stands

- **2026-12-02, turn 1.**
  - [Human writing from before 2021](t1-human-baseline/RESULTS.md): 10 research paragraphs (five CC BY papers, 2014 to 2019) and 20 Stack Exchange answer paragraphs, each checked alone: **30 of 30 Human, every window High.** No human corpus is collected for the stand-in.
  - [Rewriting human writing](t2-slopify/RESULTS.md), the pilot of his idea, 20 of those paragraphs: a plain AI rewrite (Codex) kept every window High in 3 of 20 (10 with an AI window); Codex under his rules in 9 of 20 (5 with an AI window); Fable under his rules in 20 of 20, keeping more of the original's words (median 0.69, against 0.30 for Codex under his rules).
  - The same two rules arms told each paragraph "read as AI-generated", as a lane writer is told: Codex kept every window High in 17 of 20 (keeping only 0.20 of the words), Fable in 20 of 20 (0.78).
  - A Codex reader sorted what changed where windows dropped ([its report](t2-slopify/reader/READER.md)): the plain rewrites lost High mostly by smoothing (39 changes) and losing the writer's voice (19); Codex under his rules, not told the text read AI, mostly by smoothing (15), added glosses (8) and added framing sentences (5), for example "If you're asking whether there's a link between Jesus and Buddhism, it helps to start with Jesus."
  - Spent: 130 API checks, about $8.15.
  - Started at the end of the turn, on his laptop with no Claude in the loop: [the scaled test](t3-scale-1/run.py), 200 more pre-2021 paragraphs from ten Stack Exchange sites, each rewritten by Codex three ways (plain, his rules, his rules told it read AI) in batches of 20, every original and rewrite checked alone through the API (about 800 checks, about $50). It writes `DONE` when finished; running it again resumes.
- **2026-12-02, turn 2 (his message of 16:01 UTC: "does it make sense to use codex tho if it isn't working as well for following the humanizing rules? what about opus").**
  - Opus on the same 20 paragraphs ([the pilot, now seven arms](t2-slopify/RESULTS.md)): under his rules, told each paragraph read AI, every window stayed High in 19 of 20 (one Medium window, no AI); with the plain brief, 16 of 20 (four with a Medium or Low window, no AI). Fable under his rules: 20 of 20 both ways. Codex: 3 plain, 9 rules, 17 rules told.
  - The larger test (Codex only), 6 of 10 batches checked: originals 115 of 120 Human High (5 had a window below High); every window stayed High in 40 of 120 plain rewrites, 52 under his rules and 48 under his rules told it read AI.
  - So Codex's rewrites mostly measure Codex: with his rules it barely beats its own plain rewrite, while Opus keeps High in 16 of 20 even without the rules. The rules arms should be written by Opus, the lanes' writer; Codex stays on the easy work (collecting, scripts, the checks).
  - Cost of the Opus arms in his Claude allowance: about 146,000 tokens for 20 paragraphs under the rules (the brief is about 16,000 words) and about 91,000 with the plain brief.
  - Spent so far on Pangram: 170 checks in the pilot and baseline (about $10.60), plus the larger test's.

- **2026-12-02, turn 3 (his message of 17:39 UTC: "hm ok i guess i'm not sure how to use the credits then in a way that would improve the system").**
  - [The larger Codex test](t3-scale-1/RESULTS.md) finished: originals 193 of 200 Human High; every window stayed High in 59 plain rewrites, 93 under his rules and 88 under his rules told it read AI. Cost $46.40.
  - Started: [which edits flipped Pangram](t4-ablation/README.md), the 51 one-try fixes in the lane ledgers taken apart one change at a time, 352 checks (about $24), running on his laptop at the end of the turn (`ablate/` in the laptop folder; it writes `CHECK.exit` when done).
  - [Which edits flipped Pangram](t4-ablation/README.md) finished ($23.60): 46 of 49 pairs read as before when rechecked; of 127 change units in the stable pairs, 51 were enough alone to make the failing version High, 55 were needed, 31 both. A fix often turns on one small edit ("did not" → "didn't", "is. That" → "is, because that").
  - The Opus scale-up asked about in turn 2 is dropped in my recommendation: the pilot answers its question, and his Claude allowance is better spent on the articles.

- **2026-12-02, turn 4 (his message of 19:09 UTC: "yes try the faster way").**
  - [The trial on past near misses](t5-fast-loop/README.md) ($34.85): of 20 near misses still below High, one round of single edits found one that read Human High and that a reader kept for 11, among them 10 of the 16 the lanes had needed 2 to 4 more tries to fix. Codex's edits did as well as Opus's.
  - Made rule R-edit-search, on trial in the bad trips and neuro de-armoring lanes (lesson pangram-credits-2026-12-02a, `tools/humanization/edit_search.py`, `tests/test_edit_search.py`). A fresh reader with the rules check flagged the first draft for making it the default everywhere; it is scoped to the trial he approved, with each search recorded in the lane's `edit-search-log.md`.
  - API spent so far: about $116 of $180.
- **2026-12-02, turn 5 (his message of 20:33 UTC: "isn't it pointless to test pangram before the sense check tho?").** Yes for the lanes: R-edit-search and `edit_search.py` now have the reader judge every proposed edit first and check only the kept ones in Pangram (`sense` before `build`, which refuses without the reader's verdicts); lesson pangram-credits-2026-12-02b, checked by a fresh reader (two flags, both taken).

## Next

1. Watch the trial: when the bad trips and neuro de-armoring lanes have run edit searches, read their `edit-search-log.md` files and compare checks spent and fixes found with their usual tries; then propose making R-edit-search the default in every lane, or not.
2. Sort the one-change test's units that mattered by kind (a Codex reader), and write each kind as a lesson candidate with its evidence.
3. The stand-in (promise 23): the 170 pilot checks, the 800 of the larger test, the 352 of the one-change test and the 408 of the trial are its first training data beside the repository's recorded checks.
4. The dashboard's 14,000 credits: the edit searches' checks can go through its CSV upload (a tag column and a text column) once a 20-row test shows the results can be read back.

## Where things are

- Laptop working folder: `/home/joel/ai-work/pangram-credits-20261202` (Codex outputs, run logs); API checks run there with `pangram_api.py` and the key list at `/home/joel/ai-work/claude-dangerous-lane/pangram-key-files.txt` (the keys stay on the laptop).
- Mailbox: `state/mailbox/claude-pangram-credits-20261202.json`.

## Delegations (UDA `patterns/delegate-easy-work-to-cheaper-models.md`, rule 7)

| delegate | piece | check | outcome |
|---|---|---|---|
| Codex, GPT-6.2 Sol, medium | collect the Hearthwork post, its guides, 10 research and 20 forum paragraphs with licences ([brief](t1-human-baseline/CODEX-BRIEF.md)) | counts, licences and hashes against its report; texts read | done; both tiiny.site guides were 404 (the live post now links the innerself.love manuals); the Hearthwork part was then dropped at his word |
| Codex, GPT-6.2 Sol, medium | rewrite arms (plain; his rules) | 20 rewrites each, read | done; the rules arm also searched the web to check facts, which the rules ask for |
| Fable agent | rules arm | 20 rewrites, read | done |
| Codex, GPT-6.2 Sol, medium | read what changed where windows dropped | all 127 quoted rewrite passages found word for word | done |
| Fable agent | told-it-read-AI rules arm | 20 rewrites | done |
| Codex, GPT-6.2 Sol, medium | told-it-read-AI rules arm | 20 rewrites | done |
| Opus agents | the plain and rules-told-AI arms on the pilot's 20 | 20 rewrites each, read | done (91k and 146k tokens) |
| Codex, GPT-6.2 Sol, medium (run.py) | the scaled test: collect 200 paragraphs, three rewrite arms, API checks | collection: 200 paragraphs, 20 authors a site (its report); the rest when DONE | running |
