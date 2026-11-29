# Rewrite each passage the way this writer fixes drafts

Each item in your batch file is a passage from one of Joel's guides (psychedelics, therapy, relationships, community
living, an app's prompts), drafted by an AI model. An AI detector already reads each as human-written; Joel still rewrote
every one, because it didn't say what he meant or didn't serve his reader. Your job is to make the fix he would make,
without seeing his version.

First read `/home/claude/joel-articles/tools/humanization/his_fixes_brief.md` (the ways his fixes differ from drafts like
these). The faults he most often fixed in passages like these: abstract or empty words where a thing should be named; his
point missing (the passage circles it and never says it); wrong or misleading content (a claim stronger or weaker than
the evidence, an odd emphasis); several ideas crammed into one sentence the reader must act on; a case or caveat covered
as a formality (box-ticking); describing what people do where the reader needs to be told what to do; tidy closers;
hedges that dilute the point.

Rules: keep every fact, number, dose, warning and link in the passage; invent no experience, story or opinion of his; keep
its length about the same unless saying the point takes more; write it as he would write it for his readers. Where you
can't tell what he meant, write your best version and say in `would_ask` what you would ask him (else leave it empty).

For each item give: `pair`; `rewrite` (your version, Markdown as the passage has it); `would_ask`; and your prediction of
how the detector Pangram will read your rewrite: `call` ("Human" or "AI"), `chance` (0 to 1, the chance every window
reads Human; at least 0.5 for a Human call, at most 0.5 for an AI call), and `tells` (one or two phrases copied exactly
from your rewrite that might read as model-written). Write a JSON list to your answer file. Read only the brief file, your
batch file and this brief; change no other file. Be brief. Your final message: the number of items written, nothing else.
