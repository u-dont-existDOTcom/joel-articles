# Hearthwork: fix what the whole-article check found (for GPT 6.3 Astra)

Joel ran the whole article through his Pangram extension on a temporary Substack draft, 2026-12-17: **Mostly Human Written, 95% human, 5% AI** (https://www.pangram.com/feed/a5eaa3b9-7dfc-46a9-99c8-db858dd12935). Every one of these paragraphs read Human High when checked alone, so the AI reading shows up only in context, next to the paragraphs around them.

Files, on branch `claude/hearthwork-20261210` of `u-dont-existDOTcom/joel-articles`:
- the article: `articles/hearthwork/HUMANIZED-SO-FAR.md` (blocks marked `<!-- Bxxx -->`);
- every window of his result with its blocks and text: `articles/hearthwork/checks/whole-20261217/WINDOWS-MAPPED.json`;
- the exact text his extension read (paragraphs only, no headings, one per line): `articles/hearthwork/checks/whole-20261217/DRAFT-TEXT.txt`.

## What read AI in the whole article

| Window | Reading | Block | Starts |
|---|---|---|---|
| 2 | AI High | B004 | "Maybe it was at a dinner, when a friend of a friend…" |
| 3 | AI Medium | B004 to B005 | "You were tired, but it’s hard to just walk away…" (runs into B005's first sentence) |
| 26 | AI Medium | B032 | "Then social media came along and made it worse…" |
| 27 | AI Low | B032 | "That’s how they make their money…" |
| 29 | AI Medium | B033b | "But even the best therapy can’t give you people…" (the whole paragraph) |
| 32 | AI Medium | B035 | "That’s barely an exaggeration, since when a child is hurting…" |
| 33 | AI Low | B035 | "Maybe the child ends up in foster care…" |
| 35 | AI Low | B036 | "But a whole society is coming apart…" |
| 36 | AI High | B038 | "But there will never be enough therapists to go around…" (B038's first sentence is a heading-like lead-in) |
| 37 | AI Medium | B040 | "And even if there were enough of them…" |
| 38 | AI Low | B040 | "It’s one paid person seeing you alone…" |
| 48 | AI Low | B062 | "The good men’s groups exist for guys like him…" |

Human but Low: B031's first and last sentences ("Capitalism needs people to move…", "People used to have church for that too…"), B040's last sentence ("Your therapist won’t drop by…"), B061's last sentence ("Not everybody fits the binary…"), B062's last sentence ("And women’s groups make room…").

The section "Therapy can’t be the village" and "The access story fails" (B030 to B041) holds most of it: a run of short claims about what therapy can't do, several starting "But" or "And", each paragraph built the same way.

## What to do

1. Rewrite B004, B032, B033b, B035, B036's second sentence, B038, B040 and B062, and B031 and B061 where they read Low. Keep each paragraph's meaning and what it says; change how it says it. Nothing new as fact in his mouth.
2. Keep these of his exactly: "a healthy dose of sexual abuse as icing on the cake…", "MAPS-trained dark empaths" with its link, "It takes a village to raise a child." (the pull quote B034 stays as it is).
3. His rules in this project apply, among them: never call the inner child "the kid"; no sentences of one to three words; not "ordinary", "quietly" or "boring"; no mechanical metaphors (holding, carrying, weight standing for meaning); first person and plain words; short paragraphs.
4. Check with Pangram, in the web app:
   - each rewritten paragraph alone, every window Human High;
   - and each stretch in context, as sections of five or six paragraphs, paragraphs only and no headings, as his extension reads them: B003's paragraph through B006 (B004 to B006), B030 to B035, B035 to B041, and B060 to B063. Every window Human High. The failure only showed in context, so the section checks are the ones that count here.
5. Reply with each changed block in a ```markdown block with its `<!-- Bxxx -->` line, and each Pangram history link with what it covers. Don't push to the repo; Claude reviews and integrates.
