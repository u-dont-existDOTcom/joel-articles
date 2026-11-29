# Did the blind rewrite fix what the writer fixed?

Each item in /tmp/t81/JUDGE-IN.json has: `before` (an AI-drafted passage from Joel's guides), `his` (Joel's own rewrite),
`his_comment`, `what_before_lacked` and `evidence` (a reader's reading of what his rewrite fixed), and `rewrite` (another
writer's rewrite of `before`, made without seeing his), with what that writer `would_ask` him.

For each item judge the `rewrite` against `his`: `fixed` is "yes" (it fixes what his fixes, in substance, even in other
words), "partly" (some of it), or "no"; `missing`: what his version does that the rewrite doesn't (one line, or empty);
`worse`: anything the rewrite gets wrong, adds that isn't his, or loses from `before` (one line, or empty); and
`asking_would_have_got_it`: true if the rewriter's `would_ask` names what was missing (so asking him would have closed the
gap). Judge substance (his point, what the reader does, the facts, the plain naming), not wording or style. Be brief and
strict. Write a JSON list to /tmp/t81/JUDGED.json. Read only that file and this brief; change no other file. Your final
message: the number of items judged, nothing else.
