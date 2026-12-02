# Propose single-edit fixes for paragraphs that read AI

Each paragraph in `paragraphs.json` (id to text) is from one of Joel's Substack guides. Pangram read each one as **AI-generated** when checked by itself; it has to read Human with every part at High confidence. Each edit changes one place only and is checked on its own.

For each paragraph, propose **8 single edits**. A single edit changes one place in the paragraph: from one word to about twelve words (a clause turned round counts as one edit). Make the 8 edits different from each other, in different places where you can. Each edit has to leave the paragraph making full sense and reading naturally: a careful reader shouldn't notice that anything was changed.

Try these kinds first. The author took a list from 100% AI to all-high-confidence Human with one change per check using them, and in this guide's own search the one AI paragraph that moved did so by the fourth (a clause made its own sentence, with its "it" named):
- **the payoff first, inside the clause**: the subject and verb the reader is waiting for at the front. His: "if speaking with someone by voice is what you want to do" → "if you want to speak on the phone with someone"
- **one person per passage**: no "I" in a sentence addressed to "you", and the other way round. Here: "and it might feel like you have to act" → "and you might feel like you have to act"
- **cut a connective that answers nothing**: his "U.S. only for now, though" → "U.S. only, for now"
- **name what the reader would otherwise supply**: his "Pacific" → "Pacific time"; here "state, and acting on it isn't safe." → "state. It isn't safe to act on the urgency."

Edits of these kinds also turned near misses High in tests:
- a contraction: "did not" → "didn't"; "Not" → "It's not"
- two sentences joined with a connective: "is. That" → "is, because that"; "brain. There" → "brain, where"; "afterward. A" → "afterward, but a"
- a plainer or more concrete word or phrase: "content" → "signs"; "handle" → "take"; "this" → "shadow"; "it." → "the zeolite."; "its own threat level" → "the threat it feels"; "the doses used to end a trip" → "that dose"; "I'm fine trading" → "I don't mind"
- a technical aside cut: "solvent, via HDAC inhibition," → "solvent"; "U.C." → "UC"
- a shorter phrasing: "more of a gamble than a stabilizer" → "a gamble"
- a small connective or qualifier: "happy." → "happy, but"

Never change a fact, number, dose, unit, timing, warning, name, quotation, citation or link (leave anything inside `[...](...)` alone), and add nothing the paragraph doesn't already say. Keep the author's voice.

These words are the author's own and stay exactly as they are; no edit may touch them:
- **B144**: "Smell humic acid; if that doesn't help, take a 5mg lick of it."
- **B282**: ""Closer or farther away?" "Water?" (in small sips)"; ""Closer or farther away?" "Water?" (in small sips) "Need the bathroom?""
- **B327**: "Sleep comes before mission."
- **B409**: "It could be true psychologically, or symbolically, or literally"
- **B83**: "If it helps, you can say to yourself:"
- **B97**: "- Sleep won't return
"
- **R27-PFA2**: "don't try to win an argument with their visions, the entities they spoke to, the memories that surfaced, or whatever cosmic conclusions they reached ten minutes ago..."; "But if they want to talk about it right now, don't try to win an argument with their visions"

Write `edits.json` in this folder: an object mapping each id to a list of 8 objects `{"old": "...", "new": "..."}`, where `old` is copied exactly from the paragraph and occurs in it exactly once (include a word or two around it if needed to make it unique), and `new` is what replaces it. Reply with one line saying it is written. No commentary.
