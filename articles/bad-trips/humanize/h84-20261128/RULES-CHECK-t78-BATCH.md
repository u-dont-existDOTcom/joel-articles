[bad-trips-2026-11-28i | docs/lessons/2026-11-28-1852-bad-trips.md]
- **bad-trips-2026-11-28i. A fix is checked where the window read weak, not beside a neighbour that carries it.** The bad
  trips guide's Beach Morning Glory section has a short line at the end of a story paragraph (B176: "I may have given her
  more than I would give now, though, since I was rushing to help her."). Checked with the paragraph after it (B178),
  every wording of that line read Human High, four of four (7a332a1b, caae0369, 2dfaa7bb, 79f9e21f). Checked with the
  paragraph before it (B174), every wording read below High in a window of its own, three of three (60554a64 Low 15,
  e1ccdb68 Medium 17, 64cb7a2a Medium 18), and in the section it read Medium in four checks of five (e1629a55, 3a2d2b12,
  90092966, 095d3a34). Turn 74 checked its fix beside B178, which could not tell a better wording from a worse one, and
  called the line fixed; two section checks later it was Medium again. This turn its fix was checked after B174 (Human
  High 142 in one window, 68297744) and in the section (Human High 322 in one window, 1fcf0738). So when a sentence reads
  below High beside one neighbour and High beside another, its fix is checked beside the neighbour it read weak with,
  then in its section. It is the same point as his rule that an AI paragraph isn't hidden inside other text to pass ("i
  think we already have a rule that you can't hide AI paras inside other stuff to get it to pass right?"), applied to
  where a fix is checked (R-no-hiding-paragraphs).

[bad-trips-2026-11-28j | docs/lessons/2026-11-28-1852-bad-trips.md]
- **bad-trips-2026-11-28j. A short line that reads below High in a window of its own after a long sentence: try joining
  it to that sentence, his way 8.** Twice in one section a short sentence read Medium in a window of its own right after
  a long one, and twice it read High once joined to the sentence before with ", but": B173's nibble ("..., but a tiny
  nibble can sometimes smooth psychedelic nausea ..."; the section's Medium 37 and 50 windows, 08dff6fa and 90092966,
  gone in 095d3a34), and B176's rushing line (Medium 19 to High, above), which went back to the order of his post ("I
  was rushing to help and may have given more than I would now"). In each, the short sentence was the other side of the
  long one (the nibble against the whole leaf; the rush against how well it worked), so the join says how the two go
  together, which is when he joins (way 8 of the his-fixes brief: "Two short sentences he would join with ", but" or
  "so""; R-join-choppy: only where the stretch reads choppy). Splitting went the other way on the same day: Niacin's long
  sentence, cut into three short statements, read Low 42 (518caf2b) where the one sentence had read Medium 32
  (ce28ef7b); one sentence joined the way he talks ("the ones who", "if you want to read up on that", his "Abram Hoffer,
  M.D.") read High 93 with the paragraph before it (6c29346c). A join is never a step to perform on every passage
  (R-join-choppy); it is one try where a tail reads by itself.

[R-no-hiding-paragraphs | rules/TREE.md]
#### R-no-hiding-paragraphs | A paragraph that reads AI alone isn't hidden inside a section that passes
- **Rule:** A paragraph that fails Pangram by itself doesn't count as passed because the section around it passes. Nor is a fix checked only beside text that carries it: when a sentence reads below High beside one neighbour and High beside another, its fix is checked beside the neighbour it read weak with, then in its section.
- **Why:** Joel, saved preference: "i think we already have a rule that you can't hide AI paras inside other stuff to get it to pass right?"
- **Example:** The bad trips guide's B176 line read High beside the paragraph after it in four checks of four, whatever its wording, and below High beside the paragraph before it in three of three; a fix checked beside the first was called done and read Medium again in the section; checked after the second and in the section, the next fix read High in both (lesson bad-trips-2026-11-28i).
- **Checked by:** the record of Pangram checks, which holds each paragraph's own check, and which neighbours each check had.
- **Stages:** check
- **Links:** goes with R-every-window-high; goes with R-stuck-paragraph
- **Replaces:** his saved preferences (first half)
- **Status:** active
- **Record:** his saved preference. Then 2026-11-28, turn 78: where a fix is checked (lesson bad-trips-2026-11-28i, the editor's reading of its own record).

[R-join-choppy | rules/TREE.md]
#### R-join-choppy | Join sentences only where the stretch reads choppy
- **Rule:** Sentences are joined where a stretch reads choppy and joining makes it flow; joining is not a step to perform on every passage, and a sentence may hold more than one step. A short sentence that reads below High in a window of its own right after a long one is such a place when it is the other side of the long one: join it with ", but" or "so" (his way 8) before trying new words; cutting a long sentence into short statements is no fix for it.
- **Why:** Joel, 2026-11-05: "i basically just joined sentences to make it read more flowy and natural"
- **Example:** Bad trips, turn 78: B173's nibble and B176's rushing line each read Medium after a long sentence in the Beach Morning Glory section, and each read High joined to it with ", but" (the section Human High 322 in one window, 1fcf0738); Niacin's long sentence cut into three short statements read Low 42, and one sentence joined the way he talks read High 93 (lesson bad-trips-2026-11-28j).
- **Checked by:** judgment.
- **Stages:** humanize
- **Links:** goes with R-counts-send-to-read
- **Replaces:** audit card C14; "Short sentences that carry one thought are joined" in AGENTS.md; "One step a sentence" in MAKING-SENSE.md
- **Status:** active
- **Record:** 2026-11-28, audit card C14, approved. Then 2026-11-28, turn 78: the short line after a long one (lesson bad-trips-2026-11-28j, the editor's reading of its own record).
