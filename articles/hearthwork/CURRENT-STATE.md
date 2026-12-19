# Hearthwork — current state

## Goal

Humanize "Hearthwork is the Path to Global Healing" and bring it in line with the latest Inner Child guide's teaching and language where relevant (Joel, 2026-12-10 00:14 UTC: "start humanizing hearthwork.u-dont-exist.com article. remember that it should also be updated to reflect the latest innerchild article guidance and language where relevant... do as much as you can until you have important teaching examples for me to help you with"; [his message](answers/JOEL-20261210-0014.md)).

## Authority / baseline

- **Post:** https://hearthwork.u-dont-exist.com (redirects to `ibogaqueen.substack.com/p/hearthwork-an-integrated-peer-counseling`).
- **Master:** his Substack editor body, pasted 2026-12-10: `master.html`. `original.md` is the same body as Markdown with block ids B001–B128 (`work/to_md.py`).
- **Built on:** the Inner Child guide (`articles/BUILT-ON.json`). Live guide read 2026-12-10 in the built-in browser (last edited 2026-12-04); the passages compared are quoted in `ALIGNMENT-20261210.md`.
- **Pangram route:** the web app in the desktop app's built-in browser, Joel's account (the API is out of credits since 2026-12-05).

## Current checkpoint

- **2026-12-19 21:00 UTC.** His answers to page 7 are in (`manuals/review/ANSWERS-20261219-2018.md`); he saw 10 of its 13 cards because M1, M4 and M12 were built as hidden "leave" cards (rule R-asked-cards-show, lesson hearthwork-2026-12-19c, check in `suggestion_review.py`). Those three went to him in chat and wait on his answer. Astra wrote the other answers into both manuals (`manuals/ASTRA-BRIEF-ANSWERS-1219.md`; chat https://chatgpt.com/g/g-p-6a5d356ea2bc8191b535f9d0a0b13574-article-skill-latest/c/6b26ea21-3338-83ea-9d4e-9e7f3bc12024; files `manuals/astra/Hearthwork-Answers-1219.md` 07d78a95 and `Pairs-Answers-1219.md` 59e7e803), plus two fixes of mine (`manuals/astra/Hearthwork-Claude-1219.md` dc50fe47: G618 back to its wording since G618b gives the captions exception; G624 opens the notes box just before the session, which R10 needs). Candidates: `checks/restore/CANDIDATE.md` (states CANDIDATE-FINAL1 before, CANDIDATE-A1 after Astra) and `checks/pairs/CANDIDATE.md`. Checks of every changed block alone and in its stretch: `checks/answers-1219/` (41 checks, built by `work/answers_checks.py`). Questions for him that follow: step 6 of the safety protocol still calls emergency services when the danger is imminent without asking what they agreed (Astra's flag on R7); the pairs manual has no location check for remote sessions, though its new dropped-call question names "emergency services where they are". Next: the Pangram results; fixes for anything below High; promote both candidates; page 8 of the group manual (M1, M4, M12 if still open, step 6); fresh drafts for his free whole check.
- **2026-12-19 14:00 UTC.** Both manuals are in temporary Substack drafts for his free whole check with his extension (`checks/whole-manuals/RECORD.md`: group parts G1–G3, pairs parts P1–P2, every draft's rendered text matched). Web credits: about 230 left. The pairs manual is assembled (`manuals/PAIRS-HUMANIZED.md`, from `checks/pairs/CANDIDATE.md` via `work/integrate_pairs.py`) after Astra's fix rounds 1–4 and my carries; still below High in the web app: the resources run P447–P448c in context, the Nurturer's lines P218–P220, P240–P244's end, P473b and P122c. One revert: P296 (`checks/pairs/REVERTS.md`). Lesson hearthwork-2026-12-19b (a passage two manuals share is carried word for word, block for block). Next: his five feed links, mapped to blocks; then fix what they show, and his page-7 answers.
- **2026-12-19 12:35 UTC.** Pairs manual: the working candidate is `checks/pairs/CANDIDATE.md` (built and fixed by `work/pairs_apply.py`; each state kept as CANDIDATE-<fix>-before.md). After Astra's fix rounds 1 and 2 and two carries of mine (passing group blocks put back word for word: `manuals/astra/Pairs-Claude-Carry1.md`, `-Carry2.md`), about 290 of its blocks read Human alone, nearly all High; seven still read AI and three have Low windows. What decides it: carried group wording passes only when it stays word for word (one changed clause in G101, a split G643, an added sentence per step in G220 each read AI), and a block that merges several passing group blocks reads AI though each passes alone. Fix round 3 (`manuals/ASTRA-BRIEF-PAIRS-FIX3.md`) splits those back and sets the scripted lines inside sentences. Pangram web credits: 481 left, so a web-app whole check of either manual is out; the stretch checks of the pairs manual's changed sections come next, then both manuals go the free way (a Substack draft his extension reads), which is his step.
- **2026-12-19 11:15 UTC.** Pairs manual: Astra's three batches are in (`manuals/astra/Pairs-P1.md`, `-P2.md`, `-P3.md`; 22,200 words from July's 14,400, as the group manual grew). Every block checked alone and every section in stretches: P1 76/94 blocks High alone, P2 63/76 (65 with the reruns), P3 65/112 (72 with the reruns). The main cause, the same in all three: where a pairs block carries group wording that had passed, Astra's changes to it are what read AI (P248 vs G215, P434 vs the safety protocol G448–G448aa, P560 vs G647aa); the agreements and lists read AI as runs. Fix round 1 is out: P1 and P2 in https://chatgpt.com/g/g-p-6a5d356ea2bc8191b535f9d0a0b13574-article-skill-latest/c/6b265160-5824-83e8-b819-9811d6ff1319 (`manuals/ASTRA-BRIEF-PAIRS-FIX1.md`), P3 in .../c/6b26516b-3e1c-83e8-bba5-7a6603d7b6d2 (`manuals/ASTRA-BRIEF-PAIRS-P3-FIX1.md`). Astra's reviews flag claims they doubt; all stay at his strength (R-claims-stay), and those his answers didn't settle are his teaching claims or already on page 7 (R7 covers staying with a person in danger). Pangram credits: about 830 left.
- **2026-12-19 09:35 UTC.** The group manual is finished on my side and promoted: `manuals/GROUPS-HUMANIZED.md` is the candidate (sha256 3b49557a, 51,061 words); how it was built, round by round, is `checks/restore/CHAIN.md`, and the pre-restore base is now `manuals/GROUPS-BEFORE-RESTORE.md`. Every block reads Human alone; every form and template reads Human as a whole (safety protocol, protocol card, keeper's rules and intake form High throughout; participant agreement Human with one Low window in G608f; informal agreement, remote-meeting rules and anonymous-feedback ways High with short Mediums). Lesson hearthwork-2026-12-19a (a form passes unit by unit and still reads AI as a whole; the reasons from inside fix it), as an example under R-no-hiding-paragraphs. Marking page 7 updated on the final text: https://claude.ai/artifact/7UUCTwK1V5w7Sag9L9qytE (13 cards, no answers yet). Pangram web credits: 1,305 left of 2,999. A whole check of the manual (about 510 credits in the web app, or free through a Substack draft his extension reads) is his call (R-free-route-for-big-checks). Next: his page-7 answers and his choice of route; meanwhile the pairs manual from the finished group manual. Pairs: brief `manuals/ASTRA-BRIEF-PAIRS.md` (three batches; only about a fifth of the July pairs paragraphs repeat the group manual's closely, so most of it is humanized from July); P1 in https://chatgpt.com/g/g-p-6a5d356ea2bc8191b535f9d0a0b13574-article-skill-latest/c/6b265160-5824-83e8-b819-9811d6ff1319, P2 in .../c/6b26516b-3e1c-83e8-bba5-7a6603d7b6d2; checks built by `work/pairs_checks.py`.
- **2026-12-19 07:35 UTC.** Every block outside the forms reads Human alone, nearly all High; fix rounds 7 and 8 cleared Focusing (G291–G296), G618 and G626. The forms are done unit by unit (idea B: small units under their own headings, rounds B2–B5), except the intake form's contact fields (G613e), which read AI however they're asked; round B7 gives each field the July manual's own reason for it (`manuals/ASTRA-BRIEF-FORMS-B7.md`). Read as wholes, the safety protocol, remote-meeting rules and anonymous-feedback ways pass; the participant agreement (G608 group) and keeper's rules (G473 group) read mixed. A whole-form round made the participant and informal agreements worse as wholes though ten of twelve units passed alone, so I put eleven units back to B5 (`work/revert_units.py`); round 2 on the participant agreement is out (`manuals/ASTRA-BRIEF-FORMS-WHOLE-2.md`). Candidate: `checks/restore/CANDIDATE.md`, every round's state kept (CANDIDATE-B4, -B5, -FW, -FW-B6). Astra chats: forms B in https://chatgpt.com/g/g-p-6a5d356ea2bc8191b535f9d0a0b13574-article-skill-latest/c/6b261068-48e0-83ea-9a19-7c58ba07f9c8, whole forms in .../c/6b2607d6-5324-83e9-a98d-181115ad574f. Marking page 7 (13 cards) is at https://claude.ai/artifact/7UUCTwK1V5w7Sag9L9qytE, no answers yet. Next: check B7 and whole-2, then promote the candidate to GROUPS-HUMANIZED.md, refresh page 7's quotes, then the pairs manual.
- **2026-12-19 04:35 UTC.** Restoration fix rounds 1–6 done and checked (results in `checks/restore/RESULTS-*.json`, `RES-*.json`; candidate `checks/restore/CANDIDATE.md`, each round's state kept as CANDIDATE-R1/F1–F5). Almost every block reads Human High alone; the stretches checked read High except Focusing G291–G296. Left: seven forms and protocols (G608, G611, G613, G624, G473, G448, G647) AI High in six versions, now getting three causally different tries at once (`manuals/ASTRA-BRIEF-RESTORE-FORMS.md`); G618 and G293 AI; G626 and G422 Low; short Mediums in G082, G201 and two stretches. The old Astra chat hit ChatGPT's length limit; the new one is https://chatgpt.com/g/g-p-6a5d356ea2bc8191b535f9d0a0b13574-article-skill-latest/c/6b2607d6-5324-83e9-a98d-181115ad574f. Page builder: `work/build_review_restore.py` (15 cards: M5, M6, M9, M2 restored; M1, M4, M12 again; Quaker correction; recording retention; four safety questions; two teaching cards).

- **2026-12-19 01:35 UTC.** Astra's restoration (b9253673): 381 blocks rewritten, 3 new, 1 cut. I checked every block in Pangram (new account): 298 of 383 Human High at first; Astra's blind fix round 1 (e38e1a53) brought 60 of 98 more to High; round 2 brief sent (`manuals/ASTRA-BRIEF-RESTORE-FIX2.md`): 38 blocks, the memory stretch G422–G430, the Quaker correction at G299. 24 of 27 clean stretches read High in context. The candidate manual is `checks/restore/CANDIDATE.md`; GROUPS-HUMANIZED.md stays as it was until the candidate passes. The four new rules only reached main in this push (lane_push stages the article folder unless `--add` names more); the lesson is hearthwork-2026-12-18b, since 18a was already taken.

- **2026-12-18 22:55 UTC.** His answers to the group manual pages G1–G6 are in (`manuals/review/ANSWERS-20261218-2235.md`): humanize without changing claims. New rules R-claims-stay, R-no-added-rebuttal, R-nothing-from-nowhere, R-card-shows-before (lesson hearthwork-2026-12-18b). Astra has the restoration brief (`manuals/ASTRA-BRIEF-RESTORE.md`): July's claims back across G1–G6, his answers on M5, M6, M8, M9, M11, M14, M15, and the ten G6 units below High. Pangram: the new account in the built-in browser has 2,999 credits. Next: verify Astra's restore branch, check every changed block in Pangram, integrate, and a marking page showing July, current and new wording.

2026-12-18 (turn of 09:31 UTC): **the whole group manual is drafted, but Pangram's web credits have run out.** Astra's G6 (the appendices) is verified (69 of 69 results match) and integrated; 59 read High, ten lists and templates are still below High because the web app showed 0 credits at 09:33 UTC. That needs Joel (top-up, reset date, or his free extension). Six marking pages wait on him: G1 https://claude.ai/artifact/RSvgqNVWgg1f359TKnWYcA, G2 https://claude.ai/artifact/H6Q1Y7bBEnLTzf5mtAdgq7, G3 https://claude.ai/artifact/91LUm5RbnwwSc8SGLW76vS, G4 https://claude.ai/artifact/PpH8DuRaE2ojFRduA3P62A, G5 https://claude.ai/artifact/B1ZWjbwZLfz1nLSFvR4ue5, G6 https://claude.ai/artifact/NVe1SECszQeCmzABYCBm2x (M1–M15). Details: `manuals/CURRENT-STATE.md`.

2026-12-18 (turn of 08:38 UTC): **manuals batch G5 done; five marking pages are waiting on him.** Astra's rest of Part 3 and Part 4 are verified (118 of 118 results match, every window High; the Immediate Safety Protocol checked step by step), reviewed and integrated with one fix of mine (checks/m5). Marking pages: G1 https://claude.ai/artifact/RSvgqNVWgg1f359TKnWYcA (M1–M3), G2 https://claude.ai/artifact/H6Q1Y7bBEnLTzf5mtAdgq7 (M4–M5), G3 https://claude.ai/artifact/91LUm5RbnwwSc8SGLW76vS (M6–M7), G4 https://claude.ai/artifact/PpH8DuRaE2ojFRduA3P62A (M8–M9), G5 https://claude.ai/artifact/B1ZWjbwZLfz1nLSFvR4ue5 (M10–M11). Batch G6 (Part 5, the appendices) goes to Astra next. Details: `manuals/CURRENT-STATE.md`.

2026-12-18 (turn of 07:29 UTC): **manuals batch G4 done; four marking pages are waiting on him.** Astra's Sessions 9–10 and Part 3 through Digital Hygiene are verified (101 of 101 results match, every window High), reviewed and integrated with one fix of mine (checks/m4). Marking pages: G1 https://claude.ai/artifact/RSvgqNVWgg1f359TKnWYcA (M1–M3), G2 https://claude.ai/artifact/H6Q1Y7bBEnLTzf5mtAdgq7 (M4–M5), G3 https://claude.ai/artifact/91LUm5RbnwwSc8SGLW76vS (M6–M7), G4 https://claude.ai/artifact/PpH8DuRaE2ojFRduA3P62A (M8–M9). Batch G5 (rest of Part 3 and Part 4) goes to Astra next. Details: `manuals/CURRENT-STATE.md`.

2026-12-18 (turn of 06:33 UTC): **manuals batch G3 done; three marking pages are waiting on him.** Astra's Sessions 6–8 are verified (94 of 94 results match, every window High), reviewed and integrated with four fixes of mine (checks/m3). Marking pages: G1 https://claude.ai/artifact/RSvgqNVWgg1f359TKnWYcA (M1–M3), G2 https://claude.ai/artifact/H6Q1Y7bBEnLTzf5mtAdgq7 (M4–M5), G3 https://claude.ai/artifact/91LUm5RbnwwSc8SGLW76vS (M6–M7). Batch G4 (Sessions 9–10, Part 3 to Digital Hygiene) goes to Astra next. Details: `manuals/CURRENT-STATE.md`.

2026-12-18 (turn of 05:39 UTC): **manuals batch G2 done too; both marking pages are waiting on him.** Astra's Part 1 and Sessions 1–5 are verified (97 of 97 results match, every window High), reviewed and integrated with two more fixes of mine (checks/m2, Human High alone and in section). Marking pages: G1 https://claude.ai/artifact/RSvgqNVWgg1f359TKnWYcA (M1–M3), G2 https://claude.ai/artifact/H6Q1Y7bBEnLTzf5mtAdgq7 (M4–M5). Batch G3 (Sessions 6–8) goes to Astra next. Details: `manuals/CURRENT-STATE.md`.

2026-12-18 (turn of 04:39 UTC): **manuals batch G1 done; its marking page is waiting on him.** Astra's opening and Preface of the group manual are verified (101 of 101 Pangram results match their text, every window High), read against the July manual and this article, and integrated with two fixes of mine, each Human High alone and in its section (checks/m1) into `manuals/GROUPS-HUMANIZED.md`. Marking page: https://claude.ai/artifact/RSvgqNVWgg1f359TKnWYcA, cards M1–M3 in `manuals/review/REVIEW-G1.md`. Batch G2 is with Astra. Details: `manuals/CURRENT-STATE.md`.

2026-12-18 (turn of 02:11 UTC): **done and live.** His third whole-article check read Human Written, 100% human, every window High (https://www.pangram.com/feed/4c8fe79f-38aa-436e-854d-ec5e9d26cc46), and on his "you can post" the post was updated at 03:06 UTC, no email, its two summary pictures first fixed to match the text (`checks/post-20261218/PICTURES.md`, `LIVE-CHECK-20261218.json`). The temporary drafts are his to delete. **Next:** the Hearthwork manuals, in `manuals/` (`manuals/CURRENT-STATE.md`).

2026-12-17 (turn of 05:38 UTC): **the whole article is in temporary draft 229698273 for his free check with the Pangram extension**; its secret preview link (paid view) went to him in chat. The rendered text matches the payload exactly (`checks/whole-20261217/RECORD.md`; prediction hw-whole#575, Human 0.75). **Next:** record his result against #575; fix any window below High; then the post update (pictures checked against the text, Instagram embeds), which is his call. The draft is his to delete.

2026-12-17 (turn of 05:22 UTC): **his page 12 answers are in (all seven approved), and every paragraph reads Human High alone.** The humanizing, the contradictions check and the word-for-sense read are done.
- **Next (his call):** the whole-article Pangram check (about 9,000 words, about 90 web-app credits from his account; R-whole-article needs his say-so) and putting the text into his Substack post (an owner decision, AGENTS.md stop conditions). The keep-as-is list is still my reading (notes only).

2026-12-17 (turn of 04:04 UTC): **his B069 is in (Human High 65 alone).** Lesson hearthwork-2026-12-17a (a split window is no pass; look for what it hides) is in the rule tree, and a fresh writer is testing it on B069 (`checks/replay-20261217/`).
- **Word-for-sense read done** (`checks/sense-20261217/FINDINGS.md`): two fresh Opus readers, recall 6 of 6, every block read; the non-word net found nothing. Ten slips in model text are fixed, each Human High alone (h114). The formatting of the manuals list is fixed. B068 now has curly quotes.
- **Marking page 12 (waiting on him):** https://claude.ai/artifact/GbbBouAbFQBjm9WqQQzx7S, seven slips in his own words (S1–S7), each with the smallest fix tested Human High alone (h115, h116).
- **B017 is Astra’s rewrite** (asked 04:24, back 04:29 UTC), Human High 124 alone; its first sentence had read Medium 10 since 2026-12-11, which I missed when I said every paragraph read High. **Every paragraph now reads Human High alone.**

2026-12-17 (turn of 03:28 UTC): **his answers to page 11 are in** (`review/ANSWERS-20261217-0328.json`).
- All 16 headings he approved are in; the post’s headings now fit Substack’s contents sidebar.
- B019, B023, B045, B054 and B088 carry his answers and each reads Human High alone (h111).
- B023b (new, his C16) and B024c (his C17) are GPT 6.3 Astra’s wording (asked 03:33, back 03:38 UTC), each Human High alone with curly quotes (h112). **Every paragraph his answers touched reads Human High alone.**
- Then: the sense read before anything goes in his post. B069’s two-word Medium window is his call.

2026-12-16 (turn of 02:30 UTC): **Every paragraph from B070 to the end reads Human High throughout when checked alone**, after GPT 6.3 Astra’s trim pass (3,880 words to 3,634; the earlier text had 2,956).
- Astra’s reply (02:01 UTC): 23 replacement blocks, `checks/astra-20261216/astra-trim-blocks.md`, each matched by SHA-256 to the chat’s copy. Its Pangram texts match the blocks, and every link reads High in every window (`checks/RESULTS-20261210.md`).
- My read of the trim fixed B106 (“ordinary”) and B112 (a comma); both Human High alone (h108).
- **Contradictions check done (02:39–02:50 UTC):** 29 items; 13 explained, 6 not contradictions, 10 questions. Five model-text fixes are in, each Human High alone (B019, B053, B054, B088, B095b).
- **Headings:** 17 of 22 are cut off by Substack’s contents sidebar (`tools/humanization/toc_sidebar.py`); 16 cards suggest headings that fit (the post title isn’t one).
- **Marking page 11 (waiting on him):** https://claude.ai/artifact/9hUDYu8SUU1FkBQgQ67d3A, cards in [REVIEW-20261216.md](review/REVIEW-20261216.md): 9 questions (C04–C28) and 16 headings (H01–H16).
- **KEEP-AS-IS.json started:** six entries from my reading (clienting, pl/ork, two jokes, his two closing lines), notes only until he rules.
- **Next:** take his answers to page 11; then the sense read before anything goes in his post. B069’s two-word Medium window is his call.

2026-12-16 (turn of 01:00 UTC): **B070 to the end is GPT 6.3 Astra’s text, reviewed and in both working copies.**
- Astra replied at 01:05 UTC with the Markdown and nine section links, all Human High (its exact reply: `checks/astra-20261216/astra-B070-end.md`).
- I read it as a reader against his rules and the guide and fixed nine spots (`work/astra_review_20261216.py`; compare read in `checks/astra-20261216/compare/`, 7 small findings, each with a fate). Quotes made curly to match the article.
- Each paragraph checked by itself (h106, h107): 45 of 46 units read Human, 41 of them High throughout (`checks/RESULTS-20261210.md`).
- **Open:** B092a (High 46, AI Low 47 on the Nurturer/Protector sentence; two tries) goes back to Astra. B096 keeps a Medium 11 opening window. B095b, B099 and B102 have Medium windows on short quotes from the guide.
- **At his 01:14 and 01:19 UTC messages in the same chat, Astra revised four shared rules (PR #786, lesson humanize-2026-12-16a) and tried cuts where its text grew (3,884 words against 2,956), leaving the article to me.**
- **01:47 UTC: I asked Astra in the same chat for the trim pass on B070 to the end, from the working text on main, with B092a, B096's opening and the quote windows, each paragraph checked alone, no push.** Next: review what it returns the same way (reader's read, each changed paragraph alone in Pangram) and put it in.

2026-12-16 00:15 UTC: Joel moved the humanizing to GPT 6.3 Astra, with Claude reviewing (lesson hearthwork-2026-12-16a).
- **Sent:** the rest of the article, B070 to the end (about 3,100 words), went to Astra at "Très élevé" in his ChatGPT project "Article Skill Latest": https://chatgpt.com/g/g-p-6a5d356ea2bc8191b535f9d0a0b13574-article-skill-latest/c/6b21d8be-dc8c-83ea-87b6-e7fd9feb8cde. It was asked to reply with the Markdown and its Pangram links, and not to push.
- **Next:**
  - read Astra's text as a reader against his rules and the inner child guide;
  - check each paragraph alone where its checks were of sections;
  - fix or send back what a reader would stumble on;
  - put it in `HUMANIZED-SO-FAR.md`.

2026-12-15 (turn of 23:42 UTC): B068 is GPT 6.3 Astra's version, at Joel's T15 answer. The Codex lane put it in the text, Human High 86 (https://www.pangram.com/history/862a0f1b-86d9-4ef7-9540-9746423bd56a; `checks/h-b068-11/RESULTS.md`).

I asked Astra in Joel's "Humanize Pangram Text" ChatGPT chat how it knew what to do. It said to enter a stalled story through what the narrator was doing, and, for repeated Medium results, "compare your attempts and identify what you've never changed". That became lesson hearthwork-2026-12-15d:
- way 82 in the brief;
- a `never_changed` note in `pangram_ledger.py predict`;
- an "astra" field that `suggestion_review.py` requires on teaching cards from pages built 2026-12-16;
- R-stuck-paragraph now says to ask Astra before a card.

The bridge came back and both waiting tries were checked; neither passed:
- B065 t11 read AI (https://www.pangram.com/history/cd50a037-e4ea-45ba-bad0-1cbe330a26f2).
- B069 t8 read Human Medium (https://www.pangram.com/history/9884993e-0bfe-491a-a7fc-776b9e714970).

I then asked Astra for B065 and B069 in the same chat:
- **B065 passed with Astra's suggestion, Human High 67** (https://www.pangram.com/history/35dd66b5-db3b-4eb0-9528-fa2fca3940dd). Its last sentence is now a question in the reader's place: "If what a Western therapist files under “social context” is running your whole life, can reparenting help with that?" B066 answers it.
- **B069: Astra suggested "her" for "H."**, which my t5 had already tried (Human Medium 67, one window). So t4 stays in the text: High 42 and High 23, with Medium only on the two words Pangram cuts off after the initial.

2026-12-15, B068, opening of "On possession and unbound entities". Joel requested Human High on the [linked paragraph](https://www.pangram.com/history/3ef82379-7d1d-4111-bb47-c50b516c46a2). [Try 11](https://www.pangram.com/history/862a0f1b-86d9-4ef7-9540-9746423bd56a) reached Human High in one segment of 86 words. The short-text overview says "Possibly human". [Wording and evidence](checks/h-b068-11/RESULTS.md). This revision is in both working copies, pending Joel's review. H. retains the period. No decision to rename her is needed for this paragraph. Only B068 was checked.

2026-12-15 (turn of 22:58 UTC): his T14 (B066) is in, Human High (https://www.pangram.com/history/a953128f-cf1b-413e-b969-4cc1f126eb7e).
- His fix became way 81 (gather the comparisons into the claim; say the jab as the principle) and lesson hearthwork-2026-12-15c.
- The Fable replay read Mixed, its first 61 words Human. My editor's pass on it read AI because it undid the gathering (`checks/replay-20261215c/RESULTS.md`).

Human but not yet High (best so far is in the text):
- B065 (t10: High 40, Medium 29; https://www.pangram.com/history/b49e1413-cfa0-47f7-bac1-02d7ba25bcc0)
- B069 (t4: High 42, Medium 2, High 23; the Medium window is the two words Pangram cuts off after "H.")

The earlier request for help on B068 in [card T15](review/REVIEW-20261215c.md) records tries 1–10 ([original marking page](https://claude.ai/artifact/ASwLSYqivHDwCtPm8MV3hg)). Try 11 resolved the confidence question without changing the initial. This gives no result for B069.

## Completed

- Source saved and converted; lane registered in `articles/INDEX.json` and `ARTICLE-META-MAP.md`.
- Baseline: `checks/base/RESULTS.json`.
- Guide catch-up: `ALIGNED.md`, `ALIGNMENT-20261210.md` (27 changes, 1 move).
- Working copies are [Markdown](HUMANIZED-SO-FAR.md) and [HTML](HUMANIZED-SO-FAR.html). See the [paragraph results](checks/RESULTS-20261210.md) for the checks completed so far.

## Evidence / artifacts

- `checks/LEDGER.jsonl`: predictions and results.
- `checks/base/`: the baseline batch.

## Remaining

1. Leave B068 at try 11 unless Joel edits it. B065 and B069 still have Medium segments. Review those two before proceeding.
2. Resume at B070 for new paragraphs. Check the full section separately when it is ready.
3. A KEEP-AS-IS list (his coinages pl/ork and clienting, the "MAPS-trained dark empaths" and "icing on the cake" jokes, "That's us.").
4. The sidebar headings pass (the heading "When somebody quietly turns you into their therapist" has "quietly", on his avoid list) and the contradictions check, before anything goes in the post.

## Blockers / unresolved

- None.

## Next safe action

Check for any new owner edits before resuming the remaining paragraphs. Keep B068 as tested when checking the section in context.
