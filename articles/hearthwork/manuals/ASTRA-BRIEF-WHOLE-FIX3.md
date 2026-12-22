# Hearthwork manuals: the whole check, fix round 3 (for GPT 6.3 Astra)

Round 2 cleared the four mediation questions (G338 with G339, High 157), the falling-out card (G590), the keeper's paragraph with the shared document (P473 with P473a, High 110) and the money paragraph (G560, High 169). The plain entries didn't work for the resource lists: as a run, P447 to P449 went from 10 AI windows to one AI stretch of 272 words. So both ways of writing the entries have now been tried, and the sentences aren't the cause.

**Bases, on branch `claude/hearthwork-20261210`:** group `articles/hearthwork/checks/restore/CANDIDATE.md` (sha256 519c6a9d…), pairs `articles/hearthwork/checks/pairs/CANDIDATE.md` (sha256 e22110b0…). G564, G567, P448c and P449 are back to your round 1 wording there, and G613 to the wording his whole check read.

## 1. The resource sections: put them in the reader's order

Joel solved this once himself, on the services list in his bad trips guide, after four versions of mine read AI. [What he changed](https://github.com/u-dont-existDOTcom/joel-articles/blob/main/docs/lessons/2026-12-09-0031-bad-trips.md): the order follows what the reader needs first, and each group opens by saying who it's for and when, down to "or if you can't reach the above services". Most of the sentences stayed the same, and the section went from AI to High 334 in one window. Way 64 in `tools/humanization/his_fixes_brief.md` is the same finding.

Ours go by category: money, kinds of therapy, addiction, on your own. Nobody arrives by category. Work out who opens this section and what they need first, second and after that. One order to consider, not to copy:

1. what you can do tonight by yourself, for free;
2. somebody to talk to when you don't want to be alone with it (the warmline, and what it can't do in a crisis);
3. somebody who knows about your particular trouble (trauma, spiritual emergency, a hurtful relationship, a couple);
4. how to afford them, once you know who you're looking for;
5. addiction, for yourself or somebody close to you, and what's different about each group.

Each group's first sentence says who it's for and when they'd turn to it, and picks up from the group before. Sentences that already work can stay as they are.

- **Pairs:** P447 to P449 (P446 is the heading, P447 the warning that a listing isn't a recommendation). It has no subheadings; bold lead-ins are fine.
- **Group:** G559 to G567, with its four subheadings. Change, move or drop the headings as the new order needs; nothing links to them.
- Use the existing ids as slots, in order, so the new first group goes in P448 and G559/G560, and so on. An id you don't need gets `<!-- P448c: cut -->` or `<!-- G566: cut -->`. A new one is `<!-- after G567 -->`.
- Keep every name, link and fact, and G565's paragraph on Recovery Dharma and Refuge Recovery word for word. What both manuals share stays the same in both, though the pairs manual can leave out the last two lines on Further Reading and Session 4.

## 2. G471, AI High in three versions

It comes just before "What the keeper reads aloud" (G472, G473), and the whole procedure is in G621 to G629. All three versions tried to give the procedure again in brief. Cut it to what it's here for: that from the day you start you can ask, complain or suggest something without signing it, that the coordinator doesn't get to filter what's read, and where to find how it's done (the link to `#anonymous-feedback-protocol-template`). Two or three sentences.

## 3. G613, the last sentence only

Both rewrites of the paragraph read worse than the one his check read, where only the last sentence was Low: "They'll keep what you write confidential, but have a look at how far that promise goes before you decide how much to say." Leave everything before it alone.

## 4. P244 and P244a, the end of "Calling on something larger"

Three versions of P244 all leave something AI in context, either in P244 or at the end of P244a. P244a closes by saying the same thing twice ("they're learning from you", "you're each helping the other grow into that parent"). Consider ending the section on the baby instead: first the people in your life and your partner (P244a), then what matters to that baby whichever way you go about it (P244). July's line 639 has everything that needs saying. You can swap the two ids' contents.

## Rules, and what to send

The rules are round 2's. Send branch `astra/hearthwork-whole-fix3`, from `claude/hearthwork-20261210`, with `Hearthwork-Whole-Fix3.md`, `Pairs-Whole-Fix3.md` and `Whole-Fix3-READ.json` in `articles/hearthwork/manuals/astra/`. The final reading covers both resource sections from their first block to their last, G471 with G473, G613, and P242 to P244a. Then a short note in the chat with the SHA-256 of each file. No Pangram checks; I run them.
