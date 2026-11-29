# What did each passage lack, that the writer fixed?

Each item in /tmp/sweep-t80/PAIRS-27.json is a pair from a writer's guide (psychedelics, therapy, health): `before`, a
passage an AI model drafted, which the AI detector Pangram already reads as fully human-written; and `his`, the writer's
own rewrite of it, with `his_comment` (his note when he rewrote it, if any). Since `before` already passed the detector,
he rewrote it because it didn't say what he meant or didn't serve his reader. Your job: say, for each pair, what `before`
lacked or did wrong that `his` fixes, in specific terms, using these kinds where they fit (several can apply), and a new
kind where none does:

- his point missing (the passage never says what he wanted said)
- describes instead of telling the reader what to do
- abstract or empty words where a thing should be named
- a tidy closer or summing-up line
- a hedge that dilutes the point
- a vague pointer (to a section or source, without saying where or what)
- box-ticking: a case or caveat covered as a formality, with nothing of the writer in it
- compressed: several ideas or a run of category words packed into one sentence the reader has to act on
- wrong or misleading content (a fact, an emphasis, a claim stronger or weaker than his)
- his fact or story added (only he could add it: name it, and say what else the rewrite fixed besides)

For each pair give: `pair`; `kinds` (a list from above or new); `evidence`: one or two short quotes from `before` (at most
12 words each) with what `his` does instead, in a few words; and `only_his`: true if the main change is a fact, story or
decision only he could supply. Be brief and specific; don't praise. Write a JSON list to /tmp/sweep-t80/KINDS.json. Read
only that pairs file and this brief; change no other file. Your final message: the number of pairs written, nothing else.
