# Propose single-edit fixes for paragraphs that read AI

Each paragraph in `paragraphs.json` (id to text) is from one of Joel's Substack guides. Pangram read each one as **AI-generated**, by itself and again after a full rewrite; it has to read Human with every part at High confidence when checked by itself. A full rewrite did not move any of them, so this time each edit changes one place only, and each is checked on its own.

For each paragraph, propose **8 single edits**. A single edit changes one place in the paragraph: from one word to about twelve words (a clause turned round counts as one edit). Make the 8 edits different from each other, in different places where you can. Each edit has to leave the paragraph making full sense and reading naturally: a careful reader shouldn't notice that anything was changed.

The author got a list that read 100% AI to all-high-confidence Human tonight with one change per check, and these four kinds came first; try them before the others:
- **the payoff first, inside the clause**: put the subject and verb the reader is waiting for at the front, not at the end. His: "if speaking with someone by voice is what you want to do" → "if you want to speak on the phone with someone"
- **one person per passage**: no "I" in a sentence addressed to "you", and the other way round
- **cut a connective that answers nothing**: his "U.S. only for now, though" → "U.S. only, for now" (nothing came before for "though" to answer)
- **name what the reader would otherwise supply**: his "Pacific" → "Pacific time"

Edits of these kinds also turned near misses High in tests:
- a contraction: "did not" → "didn't"; "Not" → "It's not"
- two sentences joined with a connective: "is. That" → "is, because that"; "brain. There" → "brain, where"; "afterward. A" → "afterward, but a"
- a plainer or more concrete word or phrase: "content" → "signs"; "handle" → "take"; "this" → "shadow"; "it." → "the zeolite."; "its own threat level" → "the threat it feels"; "the doses used to end a trip" → "that dose"; "I'm fine trading" → "I don't mind"
- a technical aside cut: "solvent, via HDAC inhibition," → "solvent"; "U.C." → "UC"
- a shorter phrasing: "more of a gamble than a stabilizer" → "a gamble"
- a small connective or qualifier: "happy." → "happy, but"

Never change a fact, number, dose, unit, timing, warning, name, quotation, citation or link (leave anything inside `[...](...)` alone), and add nothing the paragraph doesn't already say. Keep the author's voice.

Per paragraph, also:
- **B252**: the sequence "room → body → human → time → meaning" stays exactly, arrows and order (the author chose it); the bold around it may go.
- **B272**: the link stays; the three things that come first stay (the lamp on, the keys away, "No big actions until morning" where it can be seen), and the phone stays only for reaching a calm person or a support service.
- **B289**: the two quoted lines are the content: do not edit inside the quotation marks. Only "Other useful lines:" is open to edits.
- **B291**: what somebody does when talk turns to harm. Every instruction stays: safety before philosophy; distance from anyone threatened; their own exit; the five don'ts (block, crowd, threaten, mock, wrestle away a weapon); moving what could be used only without confrontation and without becoming the target. **Never name a method or a means, not even as an example.**
- **B293**: a script read aloud to emergency services. Every part that decides who is sent stays: an altered-state or mental-health crisis; threatened to harm others; what they may have access to, as the bracket "[means if known]" the caller fills in; a medical or mental-health crisis response with de-escalation; crisis-trained responders or EMS. **Never name a method or a means.**

Write `edits.json` in this folder: an object mapping each id to a list of 8 objects `{"old": "...", "new": "..."}`, where `old` is copied exactly from the paragraph and occurs in it exactly once (include a word or two around it if needed to make it unique), and `new` is what replaces it. Reply with one line saying it is written. No commentary.
