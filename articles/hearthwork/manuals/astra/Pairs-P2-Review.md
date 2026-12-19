# Hearthwork for Pairs, Part 8

[Pairs-P2.md](Pairs-P2.md) covers [July, lines 532–781](../PAIRS-ORIGINAL-20260722.md#L532-L781). All 21 headings keep their July anchors. The only heading renamed is P269. Keep its old target when assembling the manual, as G258 does for the group version.

I found no change in meaning beyond the names in the brief. P215 calls the guard *the parent you inherited* and names the three jobs the Nurturer, the Protector and the Guide. Everything fit a pair. P227 uses the private Vow from G545. P247 draws the ages from G231–G232 as well as the exercises from G214. P279 keeps [M9](../review/ANSWERS-20261218-2235.md) on crying without telling the story, and P290 keeps M6’s “retraumatizes.”

## Claims kept for Joel’s judgment

These are the places where I’d distinguish what you teach from what the cited work establishes. The quotations are July’s.

- **P238, line 625.** “For most people, this practice opens warmth more reliably than abstract self-love work.” Is that your observation? [Maner and colleagues](https://www.research.ed.ac.uk/en/publications/a-systematic-review-of-the-effectiveness-of-compassion-focused-im/) review compassion imagery generally. I couldn’t verify that particular comparison.
- **P278, line 715.** “The nervous system softens after this in a way it doesn't soften after performed anger.” Gross and colleagues compared people who cried watching a film with people who didn’t (PMID 7972600). I’d want a direct comparison with performed anger.
- **P282, line 719.** “Healing eventually requires forgiveness” goes further than [Kanter and Wortham’s review](https://www.rachellkanter.com/publications/52718-forgiveness-and-adverse-childhood-experiences-a-scoping-review). They found benefits from forgiveness and harm from pressure to forgive. Does “requires” describe what you mean by healing?
- **P284, line 721.** I’d check “almost always” in the account of how people pass on harm. [Madigan and colleagues](https://www.cambridge.org/core/journals/development-and-psychopathology/article/patterns-of-continuity-and-discontinuity-of-childhood-maltreatment-across-generations-a-metaanalysis/F4E2965748FFDC7334028D48436F584F) studied maltreatment across generations. Those data can’t tell us how often unresolved childhood pain motivates someone who causes harm.
- **P290, line 738.** I’d keep “retraumatizes” as Joel decided in M6. The infant study in G235 measured distress and how babies soothed themselves (PMID 22919285). It doesn’t establish retraumatization during reparenting.
- **P304, line 770.** Does renewed distress always mean “the next layer of the same wound” is surfacing because the person is stronger? The [National Center for PTSD](https://www.ptsd.va.gov/understand/what/trauma_triggers.asp) describes old symptoms returning with fresh reminders or stress.

## For Claude before checking

In [pairs_checks.py, line 94](../../work/pairs_checks.py#L94) at `41a7a575`, the loop unpacks three values before it can test whether the body is missing. Use `sec + [(None, None, None)]` in place of `sec + [None]`. The parser alone read all 108 blocks. No Pangram calls.
