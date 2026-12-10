# Joel Articles meta-map

This is the repository-wide visual index of registered articles, explicit interlinks, deduplication relationships, and accepted interlink opportunities. It does not replace `articles/INDEX.json` or article-local authority.

<!-- article-id: romance -->
<!-- article-id: somatic-therapies -->
<!-- article-id: inner-child-therapy -->
<!-- article-id: inner-signal -->
<!-- article-id: nibbana -->
<!-- article-id: intentional-communities -->
<!-- article-id: neuro-de-armoring -->
<!-- article-id: bad-trips -->
<!-- article-id: healing-the-gut -->
<!-- article-id: hearthwork -->

```mermaid
flowchart LR
    romance["Romance — working canonical authority"]
    somatic["Somatic Therapies — working canonical authority"]
    innerchild["Inner Child Therapy — working canonical authority"]
    hypnosis["Inner Signal — working hypnosis guide"]
    nibbana["Nibbāna — working canonical authority"]
    communities["Intentional Communities — working source master, humanization candidate"]
    neuro["Neuro De-Armoring — working source master, humanization started"]
    badtrips["Bad Trips — working source master, dedup and humanization started"]
    gut["Healing the Gut — working source master, structure and humanization requested"]
    hearthwork["Hearthwork — working source master, guide catch-up and humanization started"]
    innerchild -->|"built on: its changes carry over"| hypnosis
    somatic -->|"built on: its changes carry over"| hypnosis
    innerchild -->|"built on: its changes carry over"| hearthwork
```

An arrow means the post it points to is built on the other (`articles/BUILT-ON.json` holds the sections and when each was last brought in line): a change to the source goes into the post built on it, through that post's own humanization rules, or to Joel, in the same turn (`docs/FIXING-AN-ARTICLE.md`, section 1, item 6). His Hearthwork guide is built on the Inner Child guide too (registered 2026-12-10). His couples card game "Love, Honestly" is built on the Romance guide (Joel, 2026-11-24 16:23 UTC: "update it based on anything it's missing from the article"); it is an app in its own repository, not a post, so it has no box either, and its cards carry over by its own rule (his approval of each card, then a new version).

Romance and Somatic Therapies are registered working articles. No direct cross-article edge between them is currently established. Add relationship edges only when a real and useful editorial relationship is confirmed; do not infer one from generic topic overlap.

Inner Child Therapy is registered as a working source authority. Its current raw Substack master is under active reconciliation with earlier humanization decisions; no cross-article edge is established merely from topic overlap.

Inner Signal is registered from the explicitly identified owner editor source and authorized sleep-only derivative. Its app-reference research remains distinct from article authority and actual app implementation.

Inner Signal r03 synchronized its companion-method content against Joel's 2026-09-11 inner-child companion snapshot (`articles/inner-signal/source/inner-child-owner-20260911.md`), which predates the 2026-09-20 registered Inner Child Therapy master. Joel settled the dependency on 2026-11-20 23:40 UTC ("my hypnosis guide and my hearthwork guide are heavily based on my inner child guide. when i update my inner child guide, those should also be updated (but carefully so as not to break pangram score if they are humanized already)") and added the Somatic Therapies guide on 2026-11-24 21:05 UTC ("this article is highly tied into my inner child article and somatic articles, so whenever i change those you should also think to merge the changes into this one"), so both edges are drawn. r03 never reached the live post: checked on 2026-11-24, none of its wording is in the post of 2026-11-23, so the next edit of the Self-Hypnosis guide starts with a catch-up against both sources as they are now.

Nibbāna is registered from Joel's exact 2026-09-28 current Substack editor body at `articles/nibbana/master.html`. Its pre-registration AI/hybrid and humanization lineage remains under `archive/nibbana-pre-registration-2026-08/` as historical provenance only. The current master has mixed authorship provenance by Joel's direct statement; Pangram-passing status is detector evidence, not an authorship classification. No cross-article Mermaid edge is drawn merely because the article links to Inner Child, Community, or other Joel work.

Intentional Communities is registered from the published Substack text at `articles/intentional-communities/original.md`, the way Inner Child Therapy registers its raw source: the humanized candidate (`candidate/HUMANIZED-SO-FAR.md`) is a working artifact until Joel accepts it, and the article runs the same shared humanization rules as the Inner Child lane. Its published text links to the Romance Guide, the Inner Child guide and the somatic article as companion guides; no Mermaid edge is drawn merely because of those links.

Neuro De-Armoring is registered from his post as it stands on 2026-11-02 (`articles/neuro-de-armoring/master.md`, the editor copy of 28 September, which the post matches word for word). It runs the same shared humanization rules, with one rule of its own from his queue: every compound, dose, unit, timing and warning comes out exactly as it went in (`humanize/FIDELITY-KEYS.json`). Its published text links to his inner child, somatic, psychedelic, detox, DMSO, iboga and keto guides; no Mermaid edge is drawn merely because of those links.

Bad Trips is registered from his post as it stands on 2026-11-03 (`articles/bad-trips/master.md`, the Markdown of the editor HTML he pasted, which the post matches block for block). It runs the same shared humanization rules, with the neuro de-armoring protocol's fidelity rule applied to its remedies and doses (`humanize/FIDELITY-KEYS.json`), and starts with a dedup pass on how its quick checklist and long guide split the work. Its published text links to his DMSO, humic acid, loveyhuasca, inner child, self-hypnosis, sleep and other guides; no Mermaid edge is drawn merely because of those links.
Healing the Gut is registered from the Substack editor HTML Joel pasted on 2026-11-03 (`articles/healing-the-gut/master.html`). He asked for humanizing and for lining up its first part (his and his friends' research) with its book-based recipe. It runs the shared humanization rules plus protocol fidelity (`humanize/FIDELITY-KEYS.json`). It links to his detox, SIBO yogurt, ZHoly3O, H2O2 and sleep guides; no Mermaid edge is drawn merely because of those links.

Hearthwork is registered from the Substack editor HTML Joel pasted on 2026-12-10 (`articles/hearthwork/master.html`). He asked for humanizing and for bringing it in line with the latest Inner Child guide; it is built on that guide (`articles/BUILT-ON.json`), so the edge is drawn. It runs the shared humanization rules.
