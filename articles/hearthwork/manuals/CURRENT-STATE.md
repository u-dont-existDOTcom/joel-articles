# Hearthwork manuals: current state

Joel, 2026-12-18 02:11 UTC: "now we need to take our fixes on this and use them to start fixing the hearthwork guides (well the pairs guide is a subset of the group guide)".

- Sources: the group manual (about 30,000 words) and the pairs manual (about 14,000), as innerself.love has them, last updated 2026-07-22, copied from `u-dont-existDOTcom/innerself` (`content/ghost/source/`): GROUPS-ORIGINAL-20260722.md, PAIRS-ORIGINAL-20260722.md.
- Who humanizes: GPT 6.3 Astra (Très élevé) in his Article Skill Latest project; Claude reviews, checks and integrates (lesson hearthwork-2026-12-16a). Astra commits each batch to a branch `astra/hearthwork-manuals-gN` through its GitHub connector; Claude merges it into the lane.
- Order: the group manual part by part, then the pairs manual from the group manual's finished paragraphs.
- Working text: **GROUPS-HUMANIZED.md**, the July manual with each finished batch in place (built by `work/integrate_groups_g1.py`; block ids G001… kept as comments).
- Publishing on innerself.love is his call; the site's repository is `u-dont-existDOTcom/innerself`.
- ChatGPT's prompt to let Astra's cloud browser upload to pangram.com: Joel, 04:05 UTC, "yes always always allow", so it gets "Toujours autoriser".

## Batch G1: opening and Preface (lines 117–356, G001–G110) — done, cards waiting on him

- Astra, chat https://chatgpt.com/g/g-p-6a5d356ea2bc8191b535f9d0a0b13574-article-skill-latest/c/6b2499bb-7664-83e9-8bd2-f02d157c925b ("Humanize Group Manual Preface"): astra/Hearthwork-G1.md (sha 30151ce4…, 7,819 words) and astra/Hearthwork-G1-Review.md, from branch `astra/hearthwork-manuals-g1` (PR 811, merged).
- Verified: all 101 final Pangram results (86 paragraphs, 15 sections) fetched from the history; every prompt matches its block or section (whitespace-normalized SHA-256, checks-g1/EXPECT-G1.json) and every window reads Human High.
- Reader review against the July manual and the finished article: reads in his voice and agrees with the article. Two fixes of mine, each checked alone and in its section (checks/m1, all Human High):
  - G056 "somebody insisting on dividing you up that way can be pretty obnoxious" → "being divided up that way can feel pretty forced" (July: "can sometimes feel forced or imposed"): https://www.pangram.com/history/67ce0770-816d-42e3-8f08-4ad5ef67e179, section S07 https://www.pangram.com/history/3ddd07eb-1905-4ad2-9b4c-b9d1021e0a99.
  - G097 the partner shoulder-rub study (Ditzen et al. 2007) was of 67 women, so the sentence now says "helped the women in another study": https://www.pangram.com/history/e0758b07-82e7-4499-96bf-8882e20eede1, section S13 https://www.pangram.com/history/a7284b63-4d9b-4490-87be-743154b40484.
- All five touch sources in G096–G097 checked against the studies (PubMed 38589702; PMC10229112, between-person cortisol and within-person oxytocin; Essex 36626; Ditzen PNEC 2007; Wang et al. 2020, larger excess mortality for unmarried men).
- **Marking page (waiting on him):** https://claude.ai/artifact/RSvgqNVWgg1f359TKnWYcA, cards in [review/REVIEW-G1.md](review/REVIEW-G1.md):
  - M1 ZEGG and Tamera: July named "histories of boundary violations and founder-centered culture"; Astra names no harm. No source found that shows boundary violations; advice: keep Astra's.
  - M2 discharge: July said the body's recovery processes "release stored emotional material"; Astra kept the practice and dropped the mechanism, which matches the article ("RC never really explained how discharge heals"). The same claim recurs at July lines 605 and 995 (batch G2 and later), so his answer decides those too; advice: keep it out.
  - M3 touch research: claimed more carefully, each claim with its study; advice: keep.
- Smaller changes that follow the article, no card: G077–G082 cuts on the origins of caste and similar; G103 "even if only one of you is interested".
- Headings in G1 are the July ones; the article's headings were rewritten with his approval (marking page 11), so the manual's headings may want the same pass once the group manual is done.

## Batch G2: Part 1 and Sessions 1–5 (lines 358–660, from G111) — with Astra

- Brief: ASTRA-BRIEF-G2.md, sent about 04:31 UTC in the same chat. Astra commits to `astra/hearthwork-manuals-g2` (`articles/hearthwork/manuals/astra/Hearthwork-G2.md` and `-G2-Review.md`).
- **Next:** when it's committed, verify every Pangram link the same way (expect file, history fetch), read it as a reader, apply M2's answer to the July discharge line (605), cards for meaning changes, integrate into GROUPS-HUMANIZED.md.

## After G2

Session 6 (about 3,800 words) as G3, then the rest of the group manual, then the pairs manual from the group manual's finished paragraphs; a whole-manual check at the end (free extension via a temp draft, or as he decides).
