# Hearthwork manuals: the whole check, fix round 5 (for GPT 6.3 Astra)

Joel ran his free check on parts 1 and 3 of the group manual with your four rounds in them. **Part 1 reads 100% human with no AI in it** (it had two AI windows). **Part 3 reads 98.6% human** (96.5% before), and both lists of outside help read Human High in the whole text. One place still reads AI, and a few read Low. This round is those, plus the pairs passages still below High, so the next whole check can be the last one.

**Bases, on branch `claude/hearthwork-20261210`:** group `articles/hearthwork/checks/restore/CANDIDATE.md` (sha256 d921f71e…), pairs `articles/hearthwork/checks/pairs/CANDIDATE.md` (sha256 8854a202…; it has two answers of his from today, in P432 and P473b). Every window below High, with its block: `articles/hearthwork/checks/whole-manuals/results-20261223/BELOW-HIGH.json`.

## 1. G618b, G618c and G620: the only AI left

AI High from "Everybody has to call from somewhere private with video on" through G618c to "take a minute at the end of each session", 223 words. G616, G618 and G618a just before it read High.

G618b opens on a need (you'd have to know where to send help) and then turns into a string of rules: private, video on, AI off, captions excepted, no transcript. G618c does the same after its question, and G620's items say what to do before anybody can see why. It's what the money part was before your round 4: a string of instructions with no need or obstacle leading to each. Do the same here, in the coordinator's place: what goes wrong on a remote call when somebody's roommate can hear, when you can't see a face, when an app is taking notes nobody asked for. July's own reasons are at line 1199 (video sessions lose nuance; private space, video on, close gently), lines 1185 to 1195 (digital hygiene) and lines 1926 to 1932 (this list). His answers since July stand: recordings only with everybody's written yes, who keeps it and until when agreed beforehand, live captions as the one exception, no transcript, nothing outside the group unless anonymized, permitted or both. The rules for what gets recorded are given in full in G608 and G611b, so G618c can be shorter if it points there and still says who has to agree.

## 2. Low

- **G082**, second paragraph: "As their inner adult gets steadier they get back the ability to make a real choice instead of just reacting" (Low 20) and from "Inside themselves" to "the very rule they've been living under" (Low 46). All four outcomes stay, and so does "Over the years one person might do all four."
- **G608f**, second paragraph: "The keeper leaves out all the names and anything else that would give me away. They do the same for the people I've written about" (Low 26).
- **G647b**: "Instead of just giving them a number, offer to make the call with them and do it together if that's what they'd like" (Low 25).

## 3. Longer Medium passages

Read these as somebody meeting them for the first time, and change one only if you see what would stop a reader: G590 (the pair item, and the last line), G608c's opening, G608e's second and third paragraphs, G611a's first paragraph, G622, G624 with G624a, G647b's first lines. Leave the short ones (a question somebody says aloud, a heading, a one-line rule).

## 4. Pairs

- **P472 to P473c**, how a note gets to the group call. Alone the blocks read High; as a run they read Low, with AI Low in the middle. P473b has just lost texts and email, since both show who sent them (his answer), so three ways are left: a shared document, a form, a person who takes unsigned messages. Put them in the order somebody would try them, each there because of what the one before can't do, the way you did with the resource lists. P473b's wording is new, so change it as you need. Every fact stays. The keeper reads everything aloud, even what's about the keeper, and leaves out what gives people away.
- **P242 to P244a.** No AI left there, but most of it reads Low as a run. If you see why, fix it. If you don't, say so and leave it.

## Rules, and what to send

The rules are the ones in round 2's brief: claims at July's strength with his answers since, nothing from nowhere, one person in a passage, no sentences of one to three words, every link kept, and a passage both manuals share stays the same in both.

Send branch `astra/hearthwork-whole-fix5`, from `claude/hearthwork-20261210`, with `Hearthwork-Whole-Fix5.md`, `Pairs-Whole-Fix5.md` and `Whole-Fix5-READ.json` in `articles/hearthwork/manuals/astra/`. The final reading covers every changed block and the block on each side, and whole runs for G616 to G620 and P470 to P475. Then a short note in the chat with the SHA-256 of each file and anything you left alone. No Pangram checks; I run them.
