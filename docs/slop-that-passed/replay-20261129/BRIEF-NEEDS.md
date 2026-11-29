# Which passages need the author?

Each item in /tmp/t81/BEFORE-27.json is a passage from one of a writer's guides (psychedelics, therapy, relationships,
community living, an app's prompts), drafted by an AI model. The writer later rewrote every one. For some, his rewrite
needed something only he has: a fact about his life or his work, a story, a decision about his own product or guide, or an
opinion he hadn't stated anywhere in the passage. For others, a careful editor could have made the needed fix alone, from
the passage itself and general knowledge (plainer words, the point said, a misleading claim corrected, a list unpacked).

For each item give `pair`, `needs_author` (true or false) and `why` (one line: what only he could supply, or what the
editor could fix alone). Judge from the passage only; you will not see his rewrites. Write a JSON list to
/tmp/t81/NEEDS.json. Read only that file and this brief; change no other file. Be brief. Your final message: the number
of items written, nothing else.
