# Propose single-edit fixes for paragraphs that just miss Human High

Each paragraph in `paragraphs.json` (id to text) is from one of Joel's Substack guides. Pangram read each one as Human, but part of it only at Medium or Low confidence; it has to read Human with every part at High confidence when checked by itself.

For each paragraph, propose **8 single edits**. A single edit changes one place in the paragraph: from one word to about eight words. Make the 8 edits different from each other, in different places where you can. Each edit has to leave the paragraph making full sense and reading naturally: a careful reader shouldn't notice that anything was changed.

This is a second round: one edit from a first round is already in some of these. Also try the author's four moves: the payoff first inside the clause; one person per passage; cut a connective that answers nothing; name what the reader would otherwise supply.

Edits of these kinds turned paragraphs like these High in tests:
- a contraction: "did not" → "didn't"; "Not" → "It's not"
- two sentences joined with a connective: "is. That" → "is, because that"; "brain. There" → "brain, where"; "afterward. A" → "afterward, but a"
- a plainer or more concrete word or phrase: "content" → "signs"; "handle" → "take"; "this" → "shadow"; "it." → "the zeolite."; "its own threat level" → "the threat it feels"; "the doses used to end a trip" → "that dose"; "I'm fine trading" → "I don't mind"
- a technical aside cut: "solvent, via HDAC inhibition," → "solvent"; "U.C." → "UC"
- a shorter phrasing: "more of a gamble than a stabilizer" → "a gamble"
- a small connective or qualifier: "happy." → "happy, but"

Never change a fact, number, dose, unit, timing, warning, name, quotation, citation or link (leave anything inside `[...](...)` alone), and add nothing the paragraph doesn't already say. Keep the author's voice.

These words are the author's own and stay exactly as they are; no edit may touch them:
- **R37-CHEST-LIST**: "- Shortness of breath or sweating shows up also."
- **R31-ALONE**: "the other on your solar plexus just under your chest"
- **B330b**: "or how hard you pushed a practice."

Write `edits.json` in this folder: an object mapping each id to a list of 8 objects `{"old": "...", "new": "..."}`, where `old` is copied exactly from the paragraph and occurs in it exactly once (include a word or two around it if needed to make it unique), and `new` is what replaces it. Reply with one line saying it is written. No commentary.
