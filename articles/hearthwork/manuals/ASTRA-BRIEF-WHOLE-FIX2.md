# Hearthwork manuals: the whole check, fix round 2 (for GPT 6.3 Astra)

Your round 1 worked for most of it: 27 of the 38 blocks I checked alone read Human High throughout, and the reading lists, back to plain entries, now read High from the first book to the last (G570 to G575 as one text: 254 words High, 8 Medium). Ten places are left. All 50 results are in `articles/hearthwork/checks/whole-1222-r1/RESULTS.json`.

**Bases, on branch `claude/hearthwork-20261210`** (not main yet): group `articles/hearthwork/checks/restore/CANDIDATE.md` (sha256 9c636209…), pairs `articles/hearthwork/checks/pairs/CANDIDATE.md` (sha256 0438c917…). They hold your round 1, one correction of mine in G572 ("on trauma and race", July line 1455), and G272 and P277 back to their earlier wording, which reads better in Pangram than the rewrite and says the same.

## What's left

1. **The resource lists: G564 and G567, P448c and P449.** Alone they read High. In a run they turn AI: P447 to P448c, and P448a to P449, where 17 of 20 windows are AI or Low. The reading lists had the same trouble until you made them plain entries. Do the same here: one line for each group, book or site, its name linked, then a few words saying who it's for or what's different about it, no full sentence where a name and a tag will do, no question to lead into an item. July's own entries are the measure (group lines 1649 to 1666, pairs lines 919 to 930). Keep every name, link and fact now there, including SMART Recovery's no higher power and no lifelong disease label, the letters of HAMS, and "quality varies" for YouTube. G565, on Recovery Dharma and Refuge Recovery, stays a paragraph and stays word for word. The pairs blocks carry the group's words exactly. If a line needs a remark to be understood, write the remark.
2. **G338**, AI Low alone and AI Medium with G337 and G339. The new version got longer and worse. G339's last item already says what to do if you're halfway through mediating when you find out somebody's been harmed, so the sentence about that can go. What's left to say: go over these four questions with what each of them told you separately in mind; and even if both want to meet, check what rules out either kind of meeting before you bring them together.
3. **G471**, AI High alone. It read AI as a list too, so the shape isn't the cause. What hasn't changed in either version: it runs through the ways of leaving a note as an inventory, for nobody in particular. The full instructions are in G621 to G629, so this only has to tell somebody in their first week that they can do it, how, and that the coordinator can't keep their note from being read. Keep the four ways (a folded note in a box, a shared document, an online form that collects nothing identifying, whoever's taking a turn as keeper), names left out, read aloud in circle.
4. **G590**, all 80 words Low. Three situations, three items. The first item's "before you decide whether you both want to reconnect" makes the reader hold too much at once.
5. **G613**, second paragraph (Medium 46, Low 17): "Before you put anything personal down, make sure you understand when they might have to break confidence."
6. **G082**: "Say they decide to stay." is five words on their own, and the four outcomes that follow read Medium and Low in context. Keep all four, and keep "Over the years one person might do all four."
7. **P243 and P244**, AI Low in context from "You can turn to the divine or keep up a psychological practice" through "steady love and wisdom." P243 opens by asking whether it makes much difference to that baby what you think the inner adult is. The answer to that question is what P244 is for: what does matter to them.
8. **P473**, two sentences in a row starting with the keeper, Low with P473a.
9. **G626** reads High with G627 and Medium in three places alone: "They don't owe anybody an answer." and the last lines of the paragraph on the coordinator's answer. Change it only if you see something a reader would stumble on.
10. **P448**: "Compare that with what the training clinic at the nearest graduate program charges." reads Medium. The same goes: only if you see why.

## Rules that decide

- Claims at July's strength, nothing added from nowhere, no rebuttal or hedge of yours.
- One person in a passage, no sentences of one to three words outside headings, no "ordinary", "quietly" or "boring", no mechanical metaphors.
- Every link stays. A passage both manuals share stays word for word the same in both.

## What to send

A branch from `claude/hearthwork-20261210` called `astra/hearthwork-whole-fix2`, with three files in `articles/hearthwork/manuals/astra/`:

- `Hearthwork-Whole-Fix2.md` and `Pairs-Whole-Fix2.md`, only the changed blocks, each under its id line as in round 1;
- `Whole-Fix2-READ.json`, the final reading of every changed block, one [cue, connection] pair for each sentence, with the unchanged blocks on both sides of each change read too. For the resource lists read the whole run: G560 to G567 and P447 to P449.

Then a short note in the chat with the SHA-256 of each file and anything you left alone and why. No Pangram checks; I run them.
