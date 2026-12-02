# The faster loop for paragraphs that just miss: a trial (2026-12-02)

Joel, 2026-12-02 19:09 UTC: "yes try the faster way", answering: "Should the two articles you're on try the faster way? I recommend yes, starting with paragraphs that read Human Low or Medium."

**The idea.** [The one-change test](../t4-ablation/README.md) found that one small edit often decides whether a near miss reads Human High. So instead of one rewrite per try, propose many single edits at once, check each by itself in one round, and keep one that reads High and still reads right.

**The trial, on past near misses.** From the lane ledgers, 24 paragraphs at the first version that read Human with some window below High: 18 from lineages the lanes then needed two or more further tries to bring to Human High, and 6 at random from those they never did ([SELECTION.json](SELECTION.json)). Codex and Opus each proposed 8 single edits per paragraph from the same [brief](BRIEF.md); [build.py](build.py) applied them (dropping any that changed a digit or a link; none did); all 408 texts were checked by themselves through the API in one round ($34.85; [every result](RESULTS.md)); a Codex reader judged whether each edit that read High kept the meaning and read right ([its brief](BRIEF-SENSE.md), [its verdicts](SENSE.md)).

**What came out.**
- 4 of the 24 starting versions read Human High today with no edit (Pangram's drift), so 20 count.
- One round found a version reading Human with every window High for 13 of the 20; with the reader's verdict too (keep, not doubtful or rejected), for **11**.
- Of the 16 that the lanes had fixed later, after 2 to 4 more tries each, the search found a kept edit for 10. Of the 4 the lanes never fixed, for 1.
- Codex's edits did as well as Opus's: a kept edit for 10 paragraphs from Codex and 9 from Opus. Codex costs no Claude allowance.
- The reader rejected 7 of the 48 passing edits, for real reasons: "Earlier in my experiments" → "Early on in my experiments" moves when the mistake happened; "The mistake suggested" → "The experience suggested to me" widens the source; "If that keeps happening" → "If that happens a lot" changes the condition. So the sense check is needed.

**What it became.** Rule R-edit-search in the rule tree, on trial in the bad trips and neuro de-armoring lanes (lesson pangram-credits-2026-12-02a), run with `tools/humanization/edit_search.py`. In the lanes the order is reversed from this trial: the reader judges every proposed edit first and only the kept ones go to Pangram (Joel, 20:33 UTC: "isn't it pointless to test pangram before the sense check tho?"; lesson pangram-credits-2026-12-02b). The trial checked everything because it was measuring both. Each lane records its searches in its own folder (`edit-search-log.md`) so the trial can be compared with the usual way before it becomes the default everywhere.
