# Hearthwork manuals: current state

Joel, 2026-12-18 02:11 UTC: "now we need to take our fixes on this and use them to start fixing the hearthwork guides (well the pairs guide is a subset of the group guide)".

- Sources: the group manual (about 30,000 words) and the pairs manual (about 14,000), as innerself.love has them, last updated 2026-07-22, copied from `u-dont-existDOTcom/innerself` (`content/ghost/source/`): GROUPS-ORIGINAL-20260722.md, PAIRS-ORIGINAL-20260722.md.
- Who humanizes: GPT 6.3 Astra (Très élevé) in his Article Skill Latest project; Claude reviews, checks and integrates (lesson hearthwork-2026-12-16a). Astra commits each batch to a branch `astra/hearthwork-manuals-gN` through its GitHub connector; Claude merges it into the lane.
- Order: the group manual part by part, then the pairs manual from the group manual's finished paragraphs.
- Working text: **GROUPS-HUMANIZED.md**, the July manual with each finished batch in place (built by `work/integrate_groups.py`, which holds every reader fix of mine; block ids G001… kept as comments). G1 to G6 are in: the whole group manual is drafted (lines 117–2125 of July).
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

## Batch G2: Part 1 and Sessions 1–5 (lines 358–660, G111–G209) — done, cards waiting on him

- Astra, same chat, reply of 05:01 UTC (astra/astra-reply-20261218-0501.md, read from the backend JSON, sha b76b8e52…): astra/Hearthwork-G2.md (sha 416cb3ee…) and astra/Hearthwork-G2-Review.md (sha f71aaeda…), from branch `astra/hearthwork-manuals-g2` (commit f36c1d91), merged into the lane.
- Verified (checks-g2/VERIFIED.md): all 97 final Pangram results fetched; every prompt matches its block or section and every window reads Human High.
- Reader review: reads in his voice and follows the article. Two fixes of mine, each Human High alone and in its section (checks/m2):
  - G130 Tier 4's list of crises now opens "That's for when somebody's …": https://www.pangram.com/history/12565b04-4226-4efd-8bb5-3a4c3c40b5d1, section https://www.pangram.com/history/d10304de-8835-4516-96b7-c72ca2a14164.
  - G045 (in G1; Astra flagged it) the locator is now the question Session 5 asks, child, adult or in between: https://www.pangram.com/history/2f7e723c-00a7-4f78-b67a-fc64616db628, section https://www.pangram.com/history/bec7efc3-cea2-4060-afa7-0d28240d5e1c.
- July's "The aim is to deny the depth of the work but …" (line 443) was missing a "not"; Astra wrote what it meant. G189 follows M2 (no stored-material claim); if he chooses July on M2, revisit G189 and July line 995 together.
- **Marking page (waiting on him):** https://claude.ai/artifact/H6Q1Y7bBEnLTzf5mtAdgq7, cards in [review/REVIEW-G2.md](review/REVIEW-G2.md):
  - M4 the disclaimer: July said it "protects the coordinator" legally; Astra dropped that, and the next paragraph sends paid or ongoing classes to a local lawyer. Advice: keep it out.
  - M5 memory reconsolidation: July's "permanently overwritten" became a possibility "under some circumstances", which matches the research (Elsey, van Ast and Kindt 2018, "viable but hotly contested"). Advice: keep.

## Batch G3: Sessions 6–8 (lines 661–940, G210–G306) — done, cards waiting on him

- Astra, same chat, reply of 06:22 UTC (astra/astra-reply-20261218-0622.md, sha f551fd0f…): astra/Hearthwork-G3.md (sha 92d58e55…) and astra/Hearthwork-G3-Review.md (sha d2e2724b…), from branch `astra/hearthwork-manuals-g3` (commit 00c279ac), merged into the lane.
- Verified (checks-g3/VERIFIED.md): 94 of 94 final results match their text, every window Human High; the three attachment sources it links checked.
- Reader review: reads in his voice and follows the article. Four fixes of mine, each Human High alone and in its section (checks/m3): G231 "blue in the face" (already in G199) → "all day long"; G233 the three jobs and three ages no longer share "three" (r1 left two Medium windows, r2 High: https://www.pangram.com/history/cd57b829-2352-4349-b4c0-bc436820ea8f, section https://www.pangram.com/history/6e3cdf72-0c80-46cb-8319-7ab49d752d8c); G279 "legally too" → "in court if it comes to that" (July: legal consequences "may" remain); G303 says who thanks whom.
- **Marking page (waiting on him):** https://claude.ai/artifact/91LUm5RbnwwSc8SGLW76vS, cards in [review/REVIEW-G3.md](review/REVIEW-G3.md): M6 the four ages and attachment styles as possibilities and his application of couples research; M7 grief under the anger, without July's nervous-system comparison or forgiveness coming "naturally". Advice on both: keep.

## Batch G4: Sessions 9–10 and Part 3 through Digital Hygiene (lines 941–1202, G307–G405) — done, cards waiting on him

- Astra, same chat, reply of 07:16 UTC (astra/astra-reply-20261218-0716.md, sha ab3c50bd…): astra/Hearthwork-G4.md (sha 0dd2c98e…) and astra/Hearthwork-G4-Review.md (sha 7cd05c69…), from branch `astra/hearthwork-manuals-g4` (commit 53f3c8b5), merged into the lane.
- Verified (checks-g4/VERIFIED.md): 101 of 101 final results match, every window Human High; Lyubansky and Barter 2011 and Nesta's Radical Efficiency checked.
- One fix of mine: G402 "a shared AI your part of the session" → "an AI anybody else's part of the session" (r1, a bigger rewrite, read AI Detected; r2 High: https://www.pangram.com/history/36476f4c-93bc-44d1-bf87-c02bd322d9c0). I tried dropping "one of ten examples" in G331 before finding the report says it presents ten cases; G331 stays as Astra wrote it (checks/m4/NOTE.md).
- **Marking page (waiting on him):** https://claude.ai/artifact/PpH8DuRaE2ojFRduA3P62A, cards in [review/REVIEW-G4.md](review/REVIEW-G4.md): M8 the Restorative Circles figures corrected to what Nesta counted (93% of 400 circles ended in agreement; Campinas 71 → 1) and Mikhail Lyubansky's name; M9 July's theory that blocked movement causes trauma and its history of oppressive institutions left out. Advice on both: keep.

## Batch G5: the rest of Part 3 and Part 4 (lines 1203–1540, G406–G533) — done, cards waiting on him

- Astra, same chat, reply of 08:26 UTC (astra/astra-reply-20261218-0826.md, sha 54661ecf…): astra/Hearthwork-G5.md (sha f9f57834…) and astra/Hearthwork-G5-Review.md (sha 39c1c03d…), from branch `astra/hearthwork-manuals-g5` (commit f107258b), merged into the lane.
- Verified (checks-g5/VERIFIED.md): 118 of 118 final results match, every window Human High. Immediate Safety Protocol read step by step against July 1300–1334: complete and in order. Forum (GEO exchange) and Circle Way sources checked.
- One fix of mine: G483 says Forum happens around an open space before "the middle" (Human High alone and in section, checks/m5).
- Publishing note from Astra: in a Pandoc render the em dashes in the Session 6 and Forum headings give double-hyphen IDs; check the links from G425 and G311 and the § at G481 in the publication preview.
- **Marking page (waiting on him):** https://claude.ai/artifact/B1ZWjbwZLfz1nLSFvR4ue5, cards in [review/REVIEW-G5.md](review/REVIEW-G5.md): M10 Forum in the US, the Circle Way and Kufunda as their own people tell it (advice: keep); M11 a question only he can answer: who looks into a serious complaint about another participant (July routes it to Appendix I, which only covers coordinators).

## Batch G6: Part 5, the appendices (lines 1541–2125, G534–G658) — drafted; ten lists open, cards waiting on him

- Astra, same chat, reply of 09:27 UTC (astra/astra-reply-20261218-0927.md, sha 96f52930…): astra/Hearthwork-G6.md (sha bc77ec80…) and astra/Hearthwork-G6-Review.md (sha 82c6ff69…), from branch `astra/hearthwork-manuals-g6` (commit cae2d5d8), merged into the lane and integrated as it is.
- Verified (checks-g6/VERIFIED.md): 69 of 69 final results match their text; 59 read Human High in every window. **Ten lists and templates are still below High** (G540, G586, G608, G611, G613, G618, G624, G641, G647, G651; six AI High) because **Pangram's web credits ran out**: the web app showed 0 credits left at 09:33 UTC. Nothing more can be checked in the web app until there are credits again (his call: top-up, wait for a reset, or his free extension on a temp draft).
- G565's account of Refuge Recovery, Recovery Dharma and Noah Levine checked against Tricycle and Recovery Dharma's joint statement.
- Appendix I has a marked placeholder (G633) for his answer on M11.
- Publishing note: G578's heading has the same em-dash anchor issue as the two in G5.
- **Marking page (waiting on him):** https://claude.ai/artifact/NVe1SECszQeCmzABYCBm2x, cards in [review/REVIEW-G6.md](review/REVIEW-G6.md): M12 the Vow's "I know what happened to you" → "I know what you've been through" (advice: keep Astra's); M13 the Refuge Recovery / Recovery Dharma / Levine entry (advice: keep); M14 recording: outright ban (July templates) or written yes from everyone (G402)?; M15 how a named person answers an anonymous note without giving anyone away.

## After G6

Fix the ten open G6 lists once there are Pangram credits; apply his answers on M1–M15; then the pairs manual from the group manual's finished paragraphs; a whole-manual check at the end (free extension via a temp draft, or as he decides).

**2026-12-18 22:55 UTC, his answers.** Humanize without changing claims (`review/ANSWERS-20261218-2235.md`). Restoration pass with Astra: `ASTRA-BRIEF-RESTORE.md`. M3, M7, M10, M13 stay; M1, M4, M12 still his; M2 follows his M9 answer.
