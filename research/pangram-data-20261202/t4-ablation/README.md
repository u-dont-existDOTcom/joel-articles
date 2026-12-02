# Which edits flipped Pangram? One change at a time (started 2026-12-02)

Joel, 2026-12-02 17:39 UTC: "hm ok i guess i'm not sure how to use the credits then in a way that would improve the system".

**Why.** His own read of the project: the model often re-anchors wrongly on the lessons it's given, and what helps is real rewrites. A lesson today is a guess about why a fix worked. The lane ledgers hold 51 cases where a paragraph went from below Human High to Human High in one try ([pairs.json](pairs.json): bad trips 35, neuro de-armoring 12, and a few from gut, somatic, romance and hypnosis), and the two versions share a median 92% of their words. So each fix is a handful of small edits, and Pangram can say which of them mattered.

**How.** [make_variants.py](make_variants.py) groups each pair's word differences into change units (127 units in 49 pairs; one pair had 16 units and was left out, and in one the two versions have the same words, so only the rechecks of its two versions are run). For each unit, the failing version with only that change made (`F+n`) and the passing version with only that change undone (`P-n`), each checked by itself; both original versions are checked again (`F0`, `P0`), since a reading can drift between days. 352 checks, about $24, through the API on his laptop.

**What it will say.** A change that turns the failing version High by itself was enough; a change whose undoing loses High was needed. Sorted by kind, these are the lesson candidates with evidence behind them. The pair whose versions have the same words, and any `F0` or `P0` that reads differently now, measure how much a single check can be trusted.
