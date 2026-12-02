# Pangram credits lane: data and experiments (handoff, started 2026-12-02)

**What this lane is for.** Joel's Pangram Professional credits run out about 2026-12-05 (14,000 dashboard credits and $180 of API credit left on 2026-12-02). The article lanes use only a few hundred checks each, so this lane spends the rest on checks that teach: training data for a Pangram stand-in, and tests of his humanization rules. The plan and its history: [docs/pangram-credits-2026-11-28.md](../../docs/pangram-credits-2026-11-28.md).

**His decisions (2026-12-02, 14:52 and 15:07 UTC), word for word:**
- "i get free whole article scans anyway and you don't need to check community, hyppnosis or other already humanized articles"
- "yes i want to get training data for pangram"
- "yes use codex for the stuff it can do, avoid using my claude credits for easy work, that should be a uda rule" (done: universal-dev-architecture pull request 512, `patterns/delegate-easy-work-to-cheaper-models.md`, auto-merge on)
- "i don't have a collection of other people's pre-ai writing. but i'm also not sure how useful that will be, i have never seen pangram flag human writing, except for some very polished research papers. you could check like 10 example paragraphs in a suspect genre to see if it's worth collecting more."
- "what i was thinking that might help is taking human writing and then rewriting it with my humanization rules to see how it might still be slopifying human writing"
- "actually no you don't need to check the hearthwork paragraphs, that doesn't make sense, we already know they all score ai high"

## Where it stands

- **2026-12-02, turn 1.**
  - [Human writing from before 2021](t1-human-baseline/RESULTS.md): 10 research paragraphs (five CC BY papers, 2014 to 2019) and 20 Stack Exchange answer paragraphs, each checked alone: **30 of 30 Human, every window High.** No human corpus is collected for the stand-in.
  - [Rewriting human writing](t2-slopify/RESULTS.md), the pilot of his idea, 20 of those paragraphs: a plain AI rewrite (Codex) kept every window High in 3 of 20 (10 with an AI window); Codex under his rules in 9 of 20 (5 with an AI window); Fable under his rules in 20 of 20, keeping more of the original's words (median 0.69, against 0.30 for Codex under his rules).
  - Running at the end of the turn: a Codex reader sorting what each rewrite changed where Pangram stopped reading it as human (`t2-slopify/BRIEF-READER.md`), and the same rules arms told the paragraph "read as AI-generated", as a lane writer is told (`t2-slopify/BRIEF-RULES-TOLD-AI.md`).
  - Spent: 90 API checks, about $5.75.

## Next

1. The reader's sorting and the told-it-reads-AI arms: check them, write what they show into `t2-slopify/RESULTS.md`.
2. If the rules arms lose High under pressure, scale the test (100 to 200 paragraphs, Codex writing, Fable on a subset) and send its checks through the dashboard's CSV upload (test 20 rows first, then read the results back by tag): the pairs are the stand-in's training data.
3. The stand-in itself (promise 23): train on the repository's recorded checks plus these pairs, test on checks it hasn't seen.

## Where things are

- Laptop working folder: `/home/joel/ai-work/pangram-credits-20261202` (Codex outputs, run logs); API checks run there with `pangram_api.py` and the key list at `/home/joel/ai-work/claude-dangerous-lane/pangram-key-files.txt` (the keys stay on the laptop).
- Mailbox: `state/mailbox/claude-pangram-credits-20261202.json`.

## Delegations (UDA `patterns/delegate-easy-work-to-cheaper-models.md`, rule 7)

| delegate | piece | check | outcome |
|---|---|---|---|
| Codex, GPT-6.2 Sol, medium | collect the Hearthwork post, its guides, 10 research and 20 forum paragraphs with licences ([brief](t1-human-baseline/CODEX-BRIEF.md)) | counts, licences and hashes against its report; texts read | done; both tiiny.site guides were 404 (the live post now links the innerself.love manuals); the Hearthwork part was then dropped at his word |
| Codex, GPT-6.2 Sol, medium | rewrite arms (plain; his rules) | 20 rewrites each, read | done; the rules arm also searched the web to check facts, which the rules ask for |
| Fable agent | rules arm | 20 rewrites, read | done |
| Codex, GPT-6.2 Sol, medium | read what changed where windows dropped | quotes checked against the texts | running |
