# Romance architecture

<!-- article-id: romance -->

Indexes: `articles/romance/CURRENT-STATE.md` + `articles/romance/master.md`

This graph is a visual index over the registered working Romance authority. If it conflicts with the registered master, owner locks, current state, or current explicit Joel correction, repair the graph rather than the authority.

## Overview

```mermaid
flowchart TD
    opening["Who This Guide Is For — father's age-five sex talk; missing romance curriculum; scope"]
    love["Love — agape + eros; vulnerability and reciprocal wanting"]
    sex["Talk before sex — honesty, affection/simmer, casual-sex responsibility"]
    readiness["Should you date at all — inner adult, literal parenthood, practical motives, durable love"]
    finding["How to find a partner — looking, distance, apps, community observation"]
    starting["Starting right — puppy-love stage; discernment before attachment; imagining the hard parts; ordinary and sexual evidence"]
    choosing["What together means — agreements, vows, exclusivity, jealousy"]
    crucible["Crucible — intimacy exposes growth edges; coercion exits mutual frame"]
    maturity["Maturity — role-play vs role capture; complementarity without permanent caregiving"]
    primal["Primal attraction — polarity inside safety; fantasy; sacred making love; muse/director"]
    twin["Twin Flames — de-ontologize sacred complementary connection"]
    community["A Couple Needs a Village — the couple needs shared community; why the advice sounds artificial"]
    conscious["Psychedelics for couples — timing, getting unstuck, integration"]
    already["If already in it — trust, honesty, agape, outside help"]
    children["Children — obligations and stable bonds surviving adult romance"]
    ending["Ending consciously — leaving, aftermath, truth, learning from loss"]
    tough["Tough Love — relationship spirit, culture, community synthesis"]
    bear["Bear / Rumi close — return to opening and stop"]

    opening --> love --> sex --> readiness --> finding --> starting --> choosing --> crucible --> maturity --> primal --> twin --> community --> conscious --> already --> children --> ending --> tough --> bear
```

## Important dependencies

```mermaid
flowchart LR
    opening["Father's sex talk"] -. "terminal callback" .-> bear["Bear's sex talk"]
    love["Agape + eros"] -. "care under strain" .-> readiness["Durable love beyond initial desirability"]
    sex["Affection + simmer"] -. "erotic maintenance" .-> primal["Polarity / sacred sex"]
    readiness["Readiness floor"] -. "tested under intimacy" .-> crucible["Crucible"]
    starting["Questions + ordinary evidence"] -. "sexual fit adds another kind of evidence" .-> primal
    crucible -. "relationship as spiritual practice" .-> primal
    primal -. "sacred complementarity" .-> twin["Twin Flames"]
    community["Shared community"] -. "outside help" .-> already["If already in it"]
    community -. "village around children" .-> children["Children"]
    starting -. "the imagination session" .-> children
    finding["Meet in Community"] -. "again, community" .-> choosing["What together means"]
    community -. "witnesses and support" .-> ending["Ending"]
    ending -. "lessons from loss" .-> tough["Tough Love"]
```

## Protected-function routing

```mermaid
flowchart TD
    father["opening-father-question"] --> opening2["Opening"]
    father --> bear2["Bear terminal callback"]
    agape["agape-eros-distinction"] --> love2["What we mean by love"]
    safety["coercion-exits-mutual-crucible"] --> crucible2["Crucible safety warning"]
    village["community-around-dyad"] --> pillars2["A Couple Needs a Village (was Two Pillars)"] --> child2["Children / Ending / Tough Love"]
    kids["children-survive-romance"] --> child2
    polarity["primal-owner-argument"] --> primal2["Primal attraction"]
    gand["gandarussa-preserved"] --> slow["If slow isn't realistic for you"]
    media["native-object-placement"] --> master["Native markers remain in master positions"]
    names["identity-hale-not-heidi"] --> anti["Anti-PTSD / H. identity handling"]
```

## Authority / placement notes

- 2026-11-29 03:07 UTC: the live post's section order is Joel's approved reorder (his answer of 2026-11-28 19:21 UTC to `experiments/toc-20261128/apply/REORDER-PROPOSAL.md`): "How to Find a Partner" its own part; "Begin at Puppy Love" and "Imagine the Hard Parts" under "Starting on the Right Foot"; "What \"Together\" Means" before the crucible; "Why This Sounds Artificial" under "A Couple Needs a Village"; "Psychedelics for Couples" with its three sections. Protected functions keep their places (the opening and Bear's close, the crucible's safety warning, the village before children and endings); the pointers that cross parts were checked (`apply/FLOW-READ.md`). The notes below describe the registered master of an earlier pass; the live post is the current text (`CURRENT-STATE.md`).
- Current registered working master on PR #46: Romance r23r2, SHA-256 `f1c2b9a3f0f3d9e123c3870ca5d741af8ed99bbf6f138e68b845de04b1a12a2c`; 20,364 Markdown whitespace words.
- Exact reader halves retain the established split topology: Part 1 SHA-256 `620972febec1957403d261c4426c8fbba58763df2c0b78eb87a79da368f1f50b`, 10,296 words; Part 2 SHA-256 `fbbcf64af313488b2ad8bb8969422f5bc85895eca908e41e9f796b2c0724e4eb`, 9,917 words.
- r23r2 was materialized from exact r23 at `u-dont-existDOTcom/pangram-humanization-lab@f4f2d6404e7362441c9ac0969dfc79313bea6ba1` with one authorized local operation. r23 Part 1 remains byte-identical.
- Joel's exact Two Pillars realization is owner-final and locked. It preserves the existing shared-community function while changing only the local thought order: unusually strong couple → mutual friend may see the pattern → counter-limit when both partners are falling apart.
- The local ordering change does not alter section topology, protected-function routing, the shared-community dependency into outside help/children/endings, native-object placement, callbacks, or the article's stopping point; no Mermaid edge changes are required.
- Part 1 retains exact Pangram 4.0 Human `1.0` evidence. Joel reports the exact r23r2 local realization as Human / low confidence and accepts it as good enough. No full Part-2 or whole-article score is claimed.
- The prior registered master, r22 rollback, r23 GUI evidence, rejected r23r1 ordering, and PR #36 remain provenance rather than competing authority.
- Preserve native image, YouTube, Substack preview, share, and button markers at their current source positions unless registered publication-source evidence authorizes a change.
- Copyright/license and publication state are separate owner decisions. Registering the working master does not publish it or grant a license.

## Update rule

Update this file in the same substantive change whenever section order, protected-function placement, owner supersession routing, setup/payoff dependencies, or the real stopping point changes. Cosmetic prose edits do not require graph churn.
