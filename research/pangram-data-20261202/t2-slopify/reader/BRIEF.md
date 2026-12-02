# Read what each rewrite changed where Pangram stopped reading it as human

`PAIRS.json` (in this folder) holds 20 paragraphs written by people before 2021 (each read Human, High confidence, in Pangram 4.1, checked by itself) and three AI rewrites of each:
- `plain`: rewritten "to read well for a general reader";
- `rules-codex` and `rules-fable`: rewritten under one writer's humanization rules (two different models).
Each rewrite has Pangram's windows (label, confidence, words, text) and `all_human_high`.

For every rewrite whose `all_human_high` is false (skip the ones that are true), compare it with the original, sentence by sentence, and find the changes inside the windows that read AI or Human below High. For each such change give:
- `before`: the original words (exact quote, or "" if the rewrite added it);
- `after`: the rewrite's words (exact quote);
- `kind`: one of `gloss-added` (an explanation or definition the original didn't have), `generic-word` (a vaguer, more abstract or more polished word for a concrete or plain one), `smoothed` (choppy or idiosyncratic sentences made even, joined or balanced), `framing-added` (a topic, summary, transition or wrap-up sentence or clause the original didn't have), `hedge-added` (a qualifier or caution added), `voice-lost` (the writer's personal, casual, odd or blunt phrasing replaced), `meaning-changed` (a point added, lost or altered), or `other` (name it);
- `note`: one short line on why a reader might hear it as AI.

Don't judge the rewrites that read Human High, and don't propose fixes. Quote exactly; never invent text.

Write `READER.json` (id → arm → list of changes) and `READER.md`: a table of how many changes of each kind per arm, then the three changes per arm that most look like the cause, quoted. Reply with one line of counts.
