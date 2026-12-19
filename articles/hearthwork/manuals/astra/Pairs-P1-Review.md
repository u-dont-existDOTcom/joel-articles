# Hearthwork for Pairs · P1 review

[July pairs](../PAIRS-ORIGINAL-20260722.md#L112-L531), title through Part 7. All 34 headings and 33 § links remain. Four headings needed a second target because GitHub-style Markdown puts two hyphens where July’s link has one. P082 and P121 restore the two diagrams as lists.

## What changed

**P058–P059.** July 255 says “We don't record sessions.” [M14](../review/ANSWERS-20261218-2235.md) supersedes that ban. Both people must explicitly agree in writing. Sharing outside the pair requires anonymization, permission or both. AI notetakers stay off. P3 will need the same decision at July 966 on video calls.

That’s the only change of rule or claim I found. P028 uses *Guide* for July’s “Leader/Guide/Guru.” P137 distinguishes a guard from the Protector. P114 and P116 make M9 explicit using [G333](../GROUPS-HUMANIZED.md#L1171), including the freedom to cry without saying why, Somatic Experiencing and TRE.

Everything fit a pair. In P144 and P148 the second option and the early close both use July’s next session in place of the group referral.

## Three questions for Joel

I kept all three claims at July’s strength.

- **P065, July 283.** “Consistency is the active ingredient.” Is the comparison meant as a teaching example? I’d keep it as one. The schedules also differ in total time, roughly 26 hours versus 15. [White et al.](https://link.springer.com/article/10.1186/s12888-020-02923-3) review one-to-one peer support in services and don’t test those schedules.
- **P116, July 426.** “If a client is shaking, that's the body discharging stored arousal. Be steady. They'll come back.” Could you specify how a peer knows that’s what’s happening? I’d distinguish shaking during discharge from shaking of unknown cause. [MedlinePlus](https://medlineplus.gov/tremor.html) lists several causes.
- **P118, July 430.** “A session with three short bouts of tears spread across the time, with returns to grounded calm in between, does more than a forty-minute sob.” Is this your illustration of pacing? I’d identify it as such. [Kuhfuß et al.](https://pubmed.ncbi.nlm.nih.gov/34290845/) describe preliminary evidence for Somatic Experiencing. Their review doesn’t establish this comparison.

## For integration

The parser reads P001–P155. In [pairs_checks.py at 41a7a575](../../work/pairs_checks.py#L94), the loop tries to unpack `None` into three names. I reproduced the error locally. Use `sec + [(None, None, None)]` so the existing `body is None` branch runs. No checker edits or Pangram calls.
