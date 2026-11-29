# Could the editor have done these fixes itself? A blind test, 2026-11-29

His questions of 02:54 UTC: "i'm also curious if you could have predicted which of those would have needed me (you say 2
out of 27). and whether learning from me, you could have fixed the 25 yourself". The 27 are the versions he replaced that
already read Human High in every window ([the sweep](../sweep-20261128/FINDINGS.md)).

## 1. Could a reader tell, without his versions, which needed him?

A fresh Fable reader saw only the 27 versions he replaced ([BRIEF-NEEDS.md](BRIEF-NEEDS.md), [NEEDS.json](NEEDS.json)). It
flagged 6 as needing him, and **neither of the 2 that the sorter (who saw his versions) called mainly his own fact or story
was among them**; of the 6 pairs where the sorter saw a fact or story of his among the changes, it flagged 1. So no: a
reader can't yet tell from the text alone what will need him.

## 2. Could fresh writers, from the lessons alone, fix the other 25?

Two fresh Fable writers rewrote the 25 without seeing his versions, from `tools/humanization/his_fixes_brief.md` and the
slop record's kinds ([BRIEF-REWRITE.md](BRIEF-REWRITE.md), [REWRITES.json](REWRITES.json)); each said what it would ask him
(15 of 25 had a question). Every rewrite was checked through the API, its prediction first: **16 of 25 read Human High in
every window.** A fresh judge compared each with his version ([BRIEF-JUDGE.md](BRIEF-JUDGE.md), [JUDGED.json](JUDGED.json)):
**1 fixed what his fixes, 4 partly, 20 not**; in 3 of the others the writer's question would have got the missing part.

What the rewrites missed, most often: his specific names and examples (Niebuhr's prayer, co-dependency, the raindrop
counting, the Escuelita), a cut of what gives the reader nothing (the DeltaFosB aside, the hostage line), the precise
finding (reduced hippocampal astrocyte ATP release), and in two the opposite advice. So the sorting's "only 2 needed
him" was too generous: a fault can be visible (empty words, a missing point) while its fix needs what he knows.

| Pair | Fixed what his fixes | Pangram | What his version does that the rewrite doesn't |
|---|---|---|---|
| inner-child--m-a13 | no | [High](https://www.pangram.com/history/c19ed69c-ce49-4fc2-9f42-35811083001a) | Names Niebuhr and prints the prayer itself, with the 'universe' option; cuts the vague 'spiritual support' line. |
| inner-child--m-b13 | no | [High](https://www.pangram.com/history/e2554e5b-7ff6-4593-888a-ec3f8f656811) | The plain reason (it could be something you did unaware), 'misery loves company', and his lead paragraph from his own experience. |
| inner-child--m-b28 | partly | [below High](https://www.pangram.com/history/9d57658f-04f7-4143-948b-085c6d1c72d3) | Names it 'co-dependency'; 'as you learn to support yourself more'; 'I've been through it'; splits the paragraph. |
| inner-child--m-b32 | no | [High](https://www.pangram.com/history/6bda166e-d111-478a-98a2-7d0b29548f51) | 'In their shoes' instead of the phone scene; 'aggression' not 'threat'; 'hastily' and 'or hurt'. |
| inner-child--m-b36 | no | [below High](https://www.pangram.com/history/aee61003-c8ae-4822-9391-240c3a73ccc7) | Opposite advice: say what you really feel without justifying, then let it be; they may need time because anger grips; plain first question. |
| inner-signal-rr-2-1 | no | [High](https://www.pangram.com/history/f4e1b3f4-8594-4513-9422-a2dece10b190) | Scare quotes removed from inner child. |
| inner-signal-rr-8-3 | no | [High](https://www.pangram.com/history/4031e72a-b2c6-4a5c-a3fd-e10045c1b0fb) | Deletes the urgency gloss entirely. |
| inner-signal-cv-8-9 | yes | [High](https://www.pangram.com/history/9b1da11b-8a9a-4ac9-95cc-5db9bba75291) |  |
| inner-signal-ed-a1 | no | [High](https://www.pangram.com/history/83c24a92-8df7-4bd5-879d-01c4059b5f7f) | 'Listen silently'; people skip or shorten listening; it is by far the most important step. |
| inner-signal-r-238 | no | [High](https://www.pangram.com/history/61301f1a-bd69-4086-8bd4-0d399d56c3f9) | Separates signal words from script language; the raindrop counting example; borrow qualities from someone who models them. |
| inner-signal-n-239 | no | [High](https://www.pangram.com/history/8e036ef1-20b4-4dc4-b3d8-8ea3bf7ac467) | One central verb that anchors the script (e.g. 'letting go'); sensory examples; closing line naming the target (soft, to the point, easy to say). |
| inner-signal-n-282 | no | [High](https://www.pangram.com/history/0b4ae914-db06-44b6-8c0d-ee8b8d9a54e7) | Turns the slogan into an instruction: imagine Love above, child in the solar plexus, hand massaging there, then 'Say:'. |
| inner-signal-r-561 | no | [High](https://www.pangram.com/history/c07da332-e46b-4d2a-aeea-a0060331c815) | 'Declare' rather than make/turn into; an example of a dishonest reframe; a worked honest reframe at the end. |
| inner-signal-n-757 | no | [below High](https://www.pangram.com/history/d282d785-6b5c-4bd7-9754-fc998ce18734) | Trimmed and less formal: 'like combining', 'scientifically validated', the Cochrane joke. |
| inner-signal-n-580 | partly | [below High](https://www.pangram.com/history/b36cdf3b-0903-43c3-9aca-9591703e1462) | Heading and intro; covert commands folded under consent with his view of hypnotists' claim; urgency as an example of not overriding a real signal; memory valida |
| inner-signal-w-589 | no | [below High](https://www.pangram.com/history/5750b865-182b-4c2e-85e7-fe6f9431b8b9) | The step set inside the full run of the sequence, shortened to 'change an aspect of your pattern's representation', examples dropped. |
| inner-signal-w-596 | partly | [High](https://www.pangram.com/history/c2cbaa5e-edd8-4a69-a945-160854186969) | Plain merge: 'I don't have to obey it or attack it'. |
| inner-signal-w-685 | no | [High](https://www.pangram.com/history/95fde94e-7e1d-419c-be04-805dd748a2f3) | Cuts the redundant hostage/owning line and 'keep it from happening again'; ends on 'understand the pattern well enough that it can't drive you anymore'. |
| inner-signal-w-687 | no | [below High](https://www.pangram.com/history/5116cb0d-18b2-4698-93b9-7de855352be3) | Direct 'borrow them'; names the risk as someone taking advantage of that to run your trip. |
| inner-signal-e-762 | no | [High](https://www.pangram.com/history/f0a368d6-d0cf-4c28-9b7f-7642841c1c69) | Speaks for himself: that's where he 'formally' learned them (most recently); 'don't blame them' for claims or examples here. |
| intentional--w-2 | no | [below High](https://www.pangram.com/history/cc460a7d-bc58-442b-a914-8cd847c14dd7) | Concrete Escuelita (stayed with Zapatista families, learned self-government through everyday life); the stake: a refuge for a lucky few does less than a retreat |
| neuro-de-arm-atp-2 | no | [below High](https://www.pangram.com/history/41c03eee-6b8c-4723-87aa-32d5365f5d9b) | The precise finding: reduced hippocampal astrocyte ATP release. |
| neuro-de-arm-dfb-2 | partly | [High](https://www.pangram.com/history/18d88b0d-0d69-4db0-80ec-145e67797b3c) | Cuts the DeltaFosB aside entirely, since it gives the reader nothing to use. |
| neuro-de-arm-sc-47 | no | [below High](https://www.pangram.com/history/5a77918c-e3b3-4ba3-9eac-f913cddf2f97) | Deletes 'they help some people'; 'yet the VA still recommends' as a contrast, not as evidence. |
| romance-teach-kim-anami | no | [High](https://www.pangram.com/history/365cb846-0726-4d0b-a138-f80b5d4ee685) | Framing line on marriage and spiritual development; 'when used properly', heals and wakes you with your beloved; concrete spillovers; jade-egg run unpacked; the |
