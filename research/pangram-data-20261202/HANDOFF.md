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
  - At the turn's end, 2 of its 10 batches were checked (40 paragraphs from Buddhism and parenting answers): all 40 originals Human High again; every window stayed High in 14 of 40 plain rewrites, 16 of 40 under his rules and 14 of 40 under his rules told it read AI, with an AI window in 13, 16 and 16. So the pilot's 17 of 20 for the told arm doesn't hold so far: wait for all ten batches before reading anything into the arms.

## Next

1. When `scale-1/DONE` is on the laptop: bring the batches' rewrites and check logs into `t3-scale-1/`, build the table as for the pilot, and have a Codex reader sort the changes where windows dropped. Check a sample of the told-it-read-AI rewrites for meaning against their originals (R-check-rewrite-once): they kept only a fifth of the words.
2. What the pilot suggests for his rules, to test at scale before any lesson: a gloss (R-gloss) or a payoff sentence (R-payoff-first) added where the text didn't need one is what read AI; the rules held up when the writer was also working to pass Pangram.
3. The stand-in (promise 23): the pilot's 130 checks and the scale's 800 are its first training data beside the repository's recorded checks; train, test on checks it hasn't seen, report how well it predicts.
4. The dashboard's 14,000 credits: the CSV upload (a tag column and a text column) for the next round, tested with 20 rows first.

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
| Codex, GPT-6.2 Sol, medium (run.py) | the scaled test: collect 200 paragraphs, three rewrite arms, API checks | collection: 200 paragraphs, 20 authors a site (its report); the rest when DONE | running |
