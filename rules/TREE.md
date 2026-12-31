# The rule tree for Joel's articles, version 1 (2026-11-28)

Every rule the AI editor follows on Joel's articles, each said once, in the branch that says what it protects. Where an older file disagrees with this tree, the tree holds.

## 1 For the reader

Rules that make an article easy and worthwhile to read; they come before anything about Pangram.

### 1.1 Make sense

The reader always knows what is being said, why they are reading it, and how it follows.

#### R-gauge-audience | Gauge the audience: it decides how much to explain
- **Rule:** Before deciding how much to explain, gauge who the article is for, from the article and from where it will be published. Where it sets out to teach general readers (his posts), terms and the links the prose leaves unsaid are explained for someone who doesn't know the subject; a research paper for peer review, or a comment on a forum of people who know the field (SuttaCentral's, say), assumes what its readers know. How much to explain, gloss or unpack follows from that. Only if the article and its venue both leave it open is he asked, in the same message as the research question (R-studies-where-expected).
- **Why:** Joel, 2026-11-28: "for "explain for someone who doesn't know" that depends of course on the article. like if you already see in the article i'm trying to teach people about stuff, then that determines the level of explanation required. gauge the audience. if it's a research paper for peer review obv that's not the same audience right... if it's a comment on SuttaCentral forums obviously i'm not going to explain everything the way i would in my nibbana post for the general readers."
- **Checked by:** judgment; the audience is noted when work on an article begins.
- **Stages:** start, sense
- **Links:** comes before R-explain-hidden-links; comes before R-gloss; comes before R-unpack-lists; goes with R-studies-where-expected
- **Status:** active
- **Record:** 2026-11-28, his message of 15:23 UTC.

#### R-payoff-first | The reader knows early why they are reading this
- **Rule:** At each sentence and paragraph, ask whether the reader knows in time why they are reading it. At a natural paragraph boundary, stop and ask what thought, problem or reason to read on the actual words have given the reader. Comprehending or correctly recounting the information, or guessing what the writer will do with it next, is not a pass. A short deliberate setup can earn its details with a specific question at the end; do not mistake the earlier absence of an explicit statement of purpose for a need to simplify sound formal detail. If the reader can only supply an unstated purpose, repair the text rather than accepting the reviewer's reconstruction. The ways he has done it (opening on the reader's own case, the deciding limit first, the purpose before the means) are examples to consider, not forms to require. He is not asked again what "payoff first" means. On the final wording, read each sentence with only the preceding text in mind. At what point can the reader tell why it belongs here? Check what the words already establish. Naming a topic or recognizing a reference from the brief can conceal a missing explanation. When a step’s purpose may be unclear, show only the text through the proposed cue (`early_read.py show`). Can the intended reader tell what the step means and why this particular step follows? Before reading on, use the existing connection note to identify what the reader has already seen that explains this choice. A reason supplied later cannot justify the cue. If the reader has to wait unnecessarily, bring the connection forward. Give necessary qualifications room. A short answer may already be clear from the question the previous sentence raised. Check every join made by a cut, move or merge, including across paragraphs and between untouched sentences. Restore any lost explanation. Preserve the evidence and its limits. Never invent a reason or force a transition. Repeat the check on any revised wording. Read the whole literal sentence, including any reference the reader is assumed to recognize, when identifying its cue. Compare any paraphrase used in its review against these words: if the paraphrase quietly repairs a missing connection, repair the text itself. Preserve every potentially material concern raised by a consulted reader in the source record before revising. Each concern needs a disposition supported by the wording being delivered, or a reason the concern does not apply to the intended audience. A subsequent reader’s silence cannot dispose of it.
- **Why:** Joel, 2026-11-04: "the fix was to give the reader payoff sooner so they understand why they should read ... we have to read all the way to the end of the sentence before we understand why we were reading the sentence ... how come i keep explaining this and you keep forgetting?" Joel, 2026-11-21: "my goal is to make it read well and lead on so i'm not wondering all the time why i am reading this" Joel, 2026-12-02: "you made the same mistakes as always, not connecting ideas and bringing the payoff first" Joel, 2026-12-02, on a resource entry: "i changed the syntax to bring the payoff quicker" and that it "flipped that part human" - the change being from a predicate-last clause to one that opens on you want to (humanize/h91-20261201/HIS-MESSAGE-20261202-2007.md)
- **Example:** before (mine, already a question) "Why would D-serine matter for therapy? The NMDA receptor only opens once D-serine (or glycine) fills a spot on it, and the learning that therapy depends on needs that receptor, so D-serine may help therapy work as well." / after (his) "Why would D-serine make therapy work better? Because the learning that therapy depends on needs the NMDA receptor open to work." In mine the answer comes at the end of a long sentence; in his it comes next.
- **Example (his, at the level of the clause):** before (mine) "the line I'd call first if speaking with someone by voice is what you want to do" / after (his) "the line to call first if you want to speak on the phone with someone". Same facts, same order; the predicate-last construction holds the point to the end of the clause and read AI, his read Human (04227742). Payoff first is a syntax move too, not only an order-of-ideas move.
- **Example (his, 2026-12-05 18:00, B278):** before (mine) "Use local emergency services (911 in the United States) for immediate danger, a medical emergency, a weapon, or a crime in progress. In the United States, 988 can provide mental-health crisis guidance, ..." / after (his) "If there's immediate danger, like a medical emergency, someone with a weapon or an actual crime happening, call local emergency services (911 in the United States). There's usually a separate number to call for mental-health crisis guidance, ... (988 in USA)." The reader's situation first, then the action; the point that holds everywhere first, the US number in brackets. He kept my nominalized middle and last sentence, and they read Human in his order: "it was mostly just not bringing the point home fast enough as usual" (https://www.pangram.com/history/6cce2a8e-2d18-440f-ba86-8f08a61aa613). Four versions of mine, one grounded with real numbers, had read AI High.
- **Example (his, 2026-12-21, formal voting):** The three preference-count sentences were already comprehensible; the excerpt gave the reader no reason to know those counts. He kept those sentences, added the specific question about changing the order of voting, and reported Human High. No simplification was needed. The literal excerpt, his correction, the complete original opening (which had a different question), and the independent paragraph-boundary checks are in [the regression](../docs/lessons/2026-12-21-1231-paragraph-payoff.md).
- **Checked by:** judgment; the linter only points at candidates. After the whole-thought adverse read in R-reads-well-first, and before a detector submission, an edit card or export of new model prose, record the words where each sentence becomes relevant, the specific connection apparent by then, and the outcome of checking cuts and changed joins. Use `tools/humanization/early_read.py` on the exact version. A missing, pending, incomplete or stale check blocks it. The submission boundary revalidates this evidence: `pangram_ledger.py prepare` for browser/manual inputs, the existing API and batch gates, and `owner_delivery_gate.py deliver` or the gated suggestion page for model-prose delivery. Reopened plain-text delivery is checked with `owner_delivery_gate.py verify --show`. See [the admission procedure](../docs/EDITORIAL-BOUNDARY-ADMISSION.md). The current receipt preserves exact complete sentences and records the dispositions of reader findings. Compare it to the independent findings file when one exists; `pangram_ledger.py --reader-findings` checks the original list and preserves it across the lineage. The reader judges meaning (R-rules-fit-capability). This check is part of proofreading, with no prescribed transition, word count or requirement to rewrite sound prose. For the paragraph-level check, distinguish the actual payoff established by the passage from what the reader merely anticipates; in a consulted reader’s report, keep the literal evidence for that judgment, including a failure to find any purpose.
- **Stages:** sense, humanize, check, show
- **Links:** goes with R-connect; comes before R-reads-well-first
- **Replaces:** audit card C03; gates E357, E368, E369, E374; lessons neuro-2026-12-02a (his question-then-answer opening), bad-trips-2026-12-02-2030 (his syntax flip); the receipt's "opens" refusal; lesson bad-trips-2026-11-19 (limit first); "The means before the payoff" in the fixes brief; AGENTS.md "The point comes first in every sentence and paragraph"; his saved preferences
- **Status:** active
- **Record:** 2026-11-28, audit card C03, approved, with his note: "yes and this also has to do usually with connections between sentences, paragraphs, ideas." 2026-12-20, Joel asked to enforce the proofreading safeguard after an edit had cut the explanation of why evidence mattered. See [the change and its limits](../docs/lessons/2026-12-20-0442-early-read.md). [Checking the step before reading on](../docs/lessons/2026-12-20-1701-reader-step.md) records the follow-up that day.

#### R-connect | Each sentence, paragraph and idea shows how it follows
- **Rule:** The reader sees early how a sentence follows from the one before, and how paragraphs and ideas connect; this is judged by reading, not by where a link word sits. Read the passage on its own, without the writer’s explanation of it. What would the intended reader want to know here? The reader can understand how a fact fits and still have no reason to want it. Let them see what prompted the writer’s curiosity while it can still make that fact interesting. If a few words will do it, change only those words. Leave a passage alone when the reason is already clear. Never force a question, a show of surprise or a particular expression. A sentence that starts "In one trial on..." out of nowhere is the failure he keeps finding. In his D-serine paragraph (2026-12-02), each sentence follows from the one before, most with a word that says how: "Because ...", "And that receptor only opens once ...", "We only have therapy trials for D-cycloserine (DCS) though ...", "That's the reason ...". In his Unlock paragraph (2026-12-02), the studies are tied to what they show before they come: "we use "System Reformats" (Psychedelics and Iboga) which help new neurons, axons, and connections grow and regenerate."
- **Why:** Joel, 2026-11-22: "S2 doesn't follow from S1 ... what's connecting them? even "So" would connect" Joel, 2026-11-28: "one classic fail eexample you keep making for some reason is a sentence that begins, "In one trial on.." like out of nowhere, totally unexpected. whenever i read AI articles people publish it always takes like so long for me to understand anything becauuse of how disconnected it all is" Joel, 2026-12-06 20:55 UTC, refusing to help with a teaching card whose evidence paragraph went on "In a review of 16 children with leukemia whose ...": "i'm not helping you with the cards because you're not listening to the rules i already gave you. look at what you have there." Then, of "In a review...": "where is that coming from? no introduction? why should i read? i'm done" (lesson neuro-2026-12-06f)
- **Also:** a colon is not a link. Joel, 2026-12-05, B293: "Be brief and specific with emergency services: \"Someone is ...\"" became "Be brief and specific when speaking with emergency services. A sample script would be, \"Someone is ...\"" (29f98727); and B291's "Create distance from potential targets" became "Create distance between the tripper and anybody who might be a target" (15a8c40e), his "make connections more direct between the ideas/sentences" (R-doer).
- **Also:** a connective that answers nothing is itself a tell, not a harmless word. Joel, 2026-12-02, cutting one word from a list entry: "now almost all high conf after i removed \"though\" since that wasn't responding to anything" ("Their FAQ says they are U.S. only for now, though" set up a contrast with nothing before it; f5d66763).
- **Also:** in a paragraph that gives evidence, every claim-and-study sentence says its study as the evidence, and the paragraph says the step from a fact to what the reader does and the tie from a fact to what the article is working on. Joel, 2026-12-06, after fixing the potassium science paragraph himself: "i keep fixing this kind of thing over and over" (his version Human High in one window, f5a583af; mine AI-Assisted 50%, 816dce68). Minimal pairs: no one change of his lifted mine; the inference ("and so it makes sense to balance ... by eating more potassium"), the study said as evidence ("as evidenced by one diet trial that showed") and the tie ("the stress hormone cortisol that we've been trying to reduce with this protocol") carried it, with one more claim-and-study sentence said his way; the hedge, the nouns and the reader's-situation phrasing were noise. A fresh writer that made the same moves in its own polished words read AI every time (76%, 95%, 100%, 100%), so the regression case `neuro-potassium-evidence-20261206` (`tools/humanization/regression_cases.json`) stays open, and his plain wording is the model for the fix (way 47 of `his_fixes_brief.md`; lesson neuro-2026-12-06g).
- **Also:** the link between a claim and its study is said in words, as something we know from the study, never a claim line with a colon or a "where" clause before the study; and from a near miss, edit only what is wrong and keep the rest. Joel, 2026-12-07, question 83: "83 fixed", my DMSO paragraph's "It quiets glutamate right at its receptors, at least in rat brain cells in a dish: at 0.5 to 1.5%, DMSO quickly turned down ..." became "We know from rat studies that at a concentration of 0.5 to 1.5%, DMSO quickly turned down ..." (Human High; way 49; regression case neuro-dmso-evidence-20261207; lint O85).
- **Also:** the tie holds across a heading too: the first sentence of a section says how it follows from what the reader just read. A section that reads Human High by itself can read AI right after one in his voice when nothing ties it to it. Neuro de-armoring, 2026-12-09 (lesson neuro-2026-12-09a): Part 1's opening (from "Psychology is the Software" to the next heading, about 850 words) read AI 21% (07a5ba4b), though the Psychology section alone (669a23e0) and the Red Line section alone (647ef77f) each read one window High; the headings, their level and their "#" marks changed nothing (19e46c56, 02fec974, 70c152f5), and three rewrites of the Red Line paragraph that each read High alone left the part AI (8d067edc, b12b7297, 0a707bc6). Its first sentence tied to the few-seconds practice just before it ("Part of why a few seconds works better than an hour is ...") took the part to Human 0% AI (dc380823, then 5d67f1f5 with the fresh read's fixes, his next sentences High as he wrote them). Pangram gets no headings, so two sections that each read High alone can read AI joined, and the start of a part of a whole check shows it: in Hearthwork's pairs manual (2026-12-23), the troubles of a group chat and the agreements that answer them each read High alone, and together, as a part's opening, AI High for 380 words. Following one message through one chat, to the point where you'd want the agreements, took the run to Human with no Low (lesson hearthwork-2026-12-23b).
- **Example (his, 2026-12-21):** His local-library rewrite gives the reason for the booking requirement at the point the capacity change becomes relevant ("Because of reduced capacity ...") and joins the relocated class with its unchanged schedule. He reported Human High after many tries. Use those relationships only when source-supported. Joel later explicitly kept this example eligible for learning despite the incidental synthetic seat-count and calendar variations; record exact fact differences separately rather than disqualifying a useful aligned writing demonstration. It is not a controlled test isolating any particular detector effect. [Exact comparison and limits](../docs/lessons/2026-12-21-2059-genre-owner-corrections.md).
- **Checked by:** judgment, and since 2026-12-06 a pointer and a refusal: `tools/humanization/tells_lint.py` O83 points at a sentence of mine that opens on a study ("In a review of ...", "In rat brain cells, ...", "When 9 healthy people took ..."), and `suggestion_review.py` refuses a teaching card with one in its new words until its "connect_ok" names the words before it that tell the reader what the study shows and why it is here (lesson neuro-2026-12-06f: the judgment was skipped on the try that went on his card, twice in two cards). Since 2026-12-06 also O84, a study tucked behind "since", "as ... did for" or "at least among" with its citation trailing (a pointer: the regression case shows the lint can be satisfied by text that still reads AI). Use the same final reading as R-payoff-first across paragraph breaks as well as within paragraphs. In the same connection note, say what the reader wants to know at the point where the interest might be lost. Check that the passage itself gives them that reason.
- **Stages:** sense, humanize
- **Links:** builds on R-payoff-first; goes with R-reads-well-first
- **Replaces:** audit cards C02, C03; the "first five words" test in the receipt tool; lessons bad-trips-2026-11-22 (ties), neuro-2026-12-02b (his ties in the D-serine paragraph), neuro-2026-12-02g (studies tied to what they show)
- **Status:** active
- **Record:** 2026-11-28, audit card C03, approved, with his note (quoted above). 2026-12-20, [why the reader wants the next fact](../docs/lessons/2026-12-20-1735-reader-curiosity.md).

#### R-doer | Every action has its doer and its object, and no sentence carries three claims
- **Rule:** Every verb, and every noun that stands for an action ("talk", "confrontation", "response", "support"), has its doer in the sentence or in the one just before, as a word the reader can point to ("you", "they", "the tripper"); a passive or a nominalized action with no one doing it is rewritten with the doer as the subject. A verb that acts on someone has its object ("them"). People and things are named, not filed under a category ("potential targets", "means"). No sentence carries three or more claims or actions, and no idea is said twice in a paragraph. A passive stays where the clause around it has its doer. This is checked clause by clause, in writing, on every paragraph of model text before its Pangram check (tools/humanization/clause_audit_brief.md), because the editor's own drafts read fluent to it: reading the paragraph through is not the check.
- **Why:** Joel, 2026-12-05, on B291, which read AI High in my version and which he fixed to Human High in one try: "you were failing to apply the same old rules as always. stop using passive voice, connect the agent to the actions, and make connections more direct between the ideas/sentences"; on B293: "for b293 you had redundancy and overcompression"; and "i really want an explanation for why you can't see the obvious tells i'm seeing all the time". Joel, 2026-10-30: "passive voice overuse also high freq AI" (tell O48). Joel, 2026-10-07, on abstract agents: "that AI tell again, in the linter. abstracts doing things." Until this rule, the doer was only a linter entry (O48 counted three passives a paragraph before it spoke; the abstract-agent check needed a parser that was not installed), not a rule of the tree, and neither caught "When talk of harm continues" or "that can be done".
- **Example (his, 2026-12-05, B291):** before (mine) "When talk of harm continues, shift from philosophy to safety. Create distance from potential targets and keep your own exit. Don't block, crowd, threaten, mock, or physically wrestle away a weapon. Quietly remove means only when that can be done without confrontation or turning yourself into the target." / after (his) "When they keep talking about doing harm to others, shift your focus from philosophy to safety. Create distance between the tripper and anybody who might be a target, while also keeping your own path to an exit. Don't block, or crowd them, and obviously don't threaten or mock them. Don't attempt to physically wrestle away a weapon. The only time you should consider physically removing the means of violence would be when it can be done without being noticed and turned into a target." The talk gets its speaker and the harm its object; the distance gets both its ends; the don'ts get "them"; the five-verb list becomes two sentences; "you should consider" governs the last clause, whose passives then read Human. 48 words became 84 (https://www.pangram.com/history/15a8c40e-9f15-48d0-921f-0246384f9caa).
- **Example (his, 2026-12-05, B293):** before (mine) "Be brief and specific with emergency services: "Someone is in an altered-state or mental-health crisis, has threatened to harm others, may have access to [means if known], and needs a medical or mental-health crisis response with de-escalation support. Please send crisis-trained responders or EMS if available."" / after (his) "Be brief and specific when speaking with emergency services. A sample script would be, "Someone is in an altered-state or mental-health crisis. They have threatened to harm others, they may have access to weapons. Please send crisis-trained responders or EMS if available to help with de-escalation."" One subject with four predicates became three sentences; "crisis" three times, "medical" beside "EMS", and a need stated and then requested were said once; the colon became a sentence that says what the quote is (https://www.pangram.com/history/29f98727-75d4-4f28-8e87-0bbaa0acce80).
- **Example (his, 2026-12-05 17:10, B289):** "Other useful lines:" became "Here are some other useful lines I might say:", and "no harm, no proof, no mission, sleep first" became "no harm, no need to prove anything, no mission to complete other than to get some rest": his "once again doing the same thing of making it active voice" and "the compression made it sound AI". 33 words became 69 (https://www.pangram.com/history/c72a8434-3cd2-4439-8843-fec495920aef); see also R-ground.
- **Checked by:** the clause audit, in writing (tools/humanization/clause_audit_brief.md); the linter's O48 and abstract-agent checks only point at candidates.
- **Stages:** sense, humanize
- **Links:** goes with R-connect; goes with R-cut-repeats; goes with R-explain-hidden-links; goes with R-unpack-lists; goes with R-read-against-his-fixes
- **Tested:** 2026-12-05, the same turn: a blind writer from the audit read Human High on B291 and AI on B293; applied to 24 paragraphs it moved 3 to High by my hand and 3 of 16 more by fresh writers (articles/bad-trips/humanize/h91-20261201/RESULTS-H99.md). Needed, and not enough by itself.
- **Replaces:** tells O48 and W78 as the place this rule lives (they stay in the linter as candidate finders); lesson bad-trips-2026-12-05a
- **Status:** active
- **Record:** 2026-12-05, his message of 02:17 local, lesson bad-trips-2026-12-05a.

#### R-ground | Ground a general point in something real, true and checked
- **Rule:** Where a general point would land better tied to something from the real world (a named source the reader may know, such as a scripture, a teaching, a study or a known saying; a real case, place or thing), the editor ties it there, and the tie is true, checked against a source in the same turn, and fits the point. The reference goes where the point then follows from it ("So it doesn't ask for violence as a test"). Never an invented reference, and never a reference put in his mouth as his habit or memory ("I always think of ...") unless he wrote it; in model text it is said plainly ("Paul wrote that ..."). It is not a decoration added to every paragraph: a lesson's method is the reason he gave (R-lesson-reason-not-feature), here that a model "pretty much never grounds things".
- **Why:** Joel, 2026-12-05 17:10 local, on B289, which read AI High in my version and in both rewrites of turn 99: "I added a reference to what Paul said as it sounded relevant and grounded it in something from the real world (ai pretty much never grounds things)".
- **Example (his, 2026-12-05, B289):** before (mine) "Other useful lines: "Maybe you are touching something divine. Divine doesn't need a violent test." "Tonight the commandment is no harm, no proof, no mission, sleep first."" / after (his) "Here are some other useful lines I might say: "It's wonderful if you are touching something divine. I always think of the apostle Paul when he said that God's peace surpasses all understanding. So it doesn't ask for violence as a test." and "Tonight the commandment we obey is no harm, no need to prove anything, no mission to complete other than to get some rest."" Philippians 4:7 grounds the line for someone who believes they are God, and "So" makes the point follow from it. Human High, 69 words (https://www.pangram.com/history/c72a8434-3cd2-4439-8843-fec495920aef).
- **Checked by:** the clause audit, item 8 (tools/humanization/clause_audit_brief.md); every reference checked against a source the same turn (R-claims-match-sources).
- **Stages:** sense, humanize
- **Links:** goes with R-doer; goes with R-claims-match-sources; goes with R-no-invented-life; goes with R-lesson-reason-not-feature
- **Also (his, 2026-12-05 18:00):** said plainly, the reference still reads Human: "It's like how the apostle Paul said that God's peace surpasses all understanding. So it doesn't ask for violence as a test." (Human High 67, https://www.pangram.com/history/da209a3f-5e34-44c4-8ed9-c0d2e87ee025); "no you can't pretend you are me, but you didn't need to".
- **Tested:** 2026-12-05, the same turn: a blind writer grounded B289 in Genesis 22 and read AI High; fresh writers grounding the 11 paragraphs left with true, checked references read 0 of 11 Human (articles/bad-trips/humanize/h91-20261201/RESULTS-H100.md). A reference added as a citation does not do what his did; his came in his own voice. 2026-12-05 18:37: stock example pairs added to B258's script ("like quitting my job or ending a relationship") read AI Low and AI High where the version without them read Human High 75 (articles/bad-trips/humanize/h91-20261201/RESULTS-H102.md, section 3); stock cases are not grounding. 2026-12-06: grounding at a real thing's first mention moved a whole section. "Abuse Memories Surface?" read AI High in fourteen ungrounded versions though its paragraphs read Human High alone; with its first paragraph tied to the guide's own reddit poster and to the people of the 1990s who took back accusations made from memories recovered in therapy (checked against a 2025 review), the don't given a concrete consequence, and the helpers tied to the guide's own ICEERS entry, its body read one High window of 338 words (https://www.pangram.com/history/e0e3bea8-7d32-48c2-a1be-49958c6abc3c). The same cases mentioned a second time, to tie a later sentence back to them, read AI both times (articles/bad-trips/humanize/h91-20261201/RESULTS-H103.md); lesson bad-trips-2026-12-06a. 2026-12-06, turn 104: a real thing grounds by its detail, not its name. "the treadmill that Off the Healing Treadmill describes" left B428 and its section AI; "went through dozens of MDMA sessions that felt harmful before one finally helped her, and very few people could keep that up" moved both, and with the section's run of eight questions out it read one High window of 242 words (https://www.pangram.com/history/1c89f8a8-5b50-48c6-82e5-301f97669916; articles/bad-trips/humanize/h91-20261201/RESULTS-H104.md); lesson bad-trips-2026-12-06e.
- **Replaces:** nothing; lesson bad-trips-2026-12-05b
- **Status:** active
- **Record:** 2026-12-05, his message of 17:10 local, lesson bad-trips-2026-12-05b.

#### R-explain-hidden-links | Explain for the reader the article is written for
- **Rule:** Compressed text is explained to the level the article's audience needs (R-gauge-audience): for readers who don't know the subject, the links the prose leaves unsaid are spelled out. An expansion has to clarify; it never pads.
- **Why:** Joel, saved preference: "just explain stuff to someone who doesn't already know the hidden links in your prose's thinking" and "expand IN A CLARIFYING WAY, not just expanding with filler, everything should have a purpose ... clarity is paramount"
- **Checked by:** judgment.
- **Stages:** sense, humanize
- **Links:** builds on R-gauge-audience; goes with R-gloss; goes with R-unpack-lists
- **Replaces:** his saved preferences
- **Status:** active
- **Record:** his saved preference; 2026-11-28, made to depend on the audience (his message of 15:23 UTC).

#### R-accurate-word | The word that says exactly what the thing does
- **Rule:** Use the accurate, natural word for what something does or is, whether or not the passage already has that word. A vaguer word, or one whose everyday sense could send the reader elsewhere, is replaced. A word is not swapped for a paraphrase to get past Pangram.
- **Why:** Joel, 2026-11-27: "it's not about using the same word. it's about using a word that's accurate. didn't i explain that? "change" doesn't mean much. "improves" is not what smoothes means, it's more vague." Joel, 2026-11-05: "i felt the first way you statted it sounded like ai trying to bypass pangram with a paraphrase that looked strangely out of place" Joel, 2026-12-02, on a drug cited because it acts like the one the paragraph is about, which I had called "a different drug": "even contradictory (different instead of similar!)"
- **Example:** before "improves the trip" / after "smooth the trip"; before "turned straight into" / after "converted into"; before "tone" / after "receptors"; before "a different drug that works on the same spot" / after "a similar drug that works on the same spot"
- **Checked by:** judgment.
- **Stages:** sense, humanize
- **Links:** goes with R-clear-it; goes with R-lesson-reason-not-feature; goes with R-emphasis-only-where-called-for
- **Replaces:** audit cards S1, C14, C21; ways 10 and 30 of the fixes brief; "The plain word" in SKILL.md and AGENTS.md; the three-part first-fix declaration; lessons bad-trips-2026-11-27j and l, neuro-2026-11-26 (plain word), neuro-2026-12-02c (no word that works against why a thing is mentioned)
- **Status:** active
- **Record:** 2026-11-28, audit cards S1 and C14, approved; 2026-12-02, his fix of the D-serine paragraph (card W-P30) added its example.

#### R-one-addressee | "You" is one reader per section, and a switch is said
- **Rule:** Where an article has two readers (in the bad trips guide, the one tripping and the one looking after them), each section speaks to one of them as "you" and to the other as "they", from its first sentence to its last. A section that turns to the other reader says so where it turns ("As the person helping, you ...", "If someone's too overwhelmed ..., help them ..."). A sentence that would flip "you" inside a section is said about the same person the section was already speaking to. When work on an article begins, the editor notes who each section speaks to (R-gauge-audience), and reads for flips before anything goes to him; an article with two readers says once, near where they first mix, how its parts divide between them. In the bad trips guide that sentence is his: the one tripping is also the sitter of their own trip, the inner adult caring for the inner child.
- **Why:** Joel, 2026-12-07 00:45 local: "i notice there is some drift sometimes wher eit seems like we move from talking to someone as if they are the tripper vs they are caring for the tripper, that makes the guide look really weird. let's re-read the whole thing and make sure to fix those places. this should also be a general repo rule for every article because i see it in other articles as well sometimes"
- **Example:** bad-trips, the Grounding Menu: every entry speaks to the one tripping ("Put one hand on your heart", "If you want to talk it through, find someone calm") but Music, which spoke to the helper: "Use music the person already knows and likes, if you can." Said to the same reader as the rest: "Put on music you already know and like, if you can." And "Chest Pain and Injury" says "they" for the person in pain down to its last line, which had "even if you feel the pain fade".
- **Checked by:** the clause audit, item 11 (tools/humanization/clause_audit_brief.md); a fresh reader given tools/humanization/his_fixes_brief.md (way 48); a read of the whole article for it when work begins on one with two readers (the first: articles/bad-trips/humanize/h91-20261201/RESULTS-H109.md).
- **Stages:** start, sense, check
- **Links:** goes with R-one-person; builds on R-gauge-audience
- **Replaces:** nothing; lesson bad-trips-2026-12-07a
- **Status:** active
- **Record:** 2026-12-07, his message of 00:45 local (articles/bad-trips/humanize/h91-20261201/HIS-MESSAGE-20261207-0045.md), lesson bad-trips-2026-12-07a.

#### R-one-person | One person per passage: no switching between I and you
- **Rule:** A passage stays in one person. Advice written to the reader as "you" does not also carry an "I" in the same sentence or entry, and a passage in his own voice stays in it. Where both are wanted, they go in separate sentences with the change visible.
- **Why:** Joel, 2026-12-02, cutting the first person from a resource entry: "i removed first person since it's siwtchin from 1st to 2nd which does read a bit awkward, that brought human part high conf" (the Fireside entry had carried an I in a sentence addressed to you; dropping it left the entry entirely in the second person; 611e7b9a, and every wording step by step in articles/bad-trips/humanize/h91-20261201/HIS-MESSAGE-20261202-2007.md). I had put the I there on purpose, as a human tell, and it was the thing holding the reading down.
- **Checked by:** judgment; reading the passage for who is speaking and who is addressed; every brief to another writer quotes this rule (Joel, 2026-12-18, on a humanized Hearthwork paragraph that went from "Here's how you'd work with that possibility" to "First I've got to be in touch": "make sure we are not switching the subject pronouns like in p21 "you'd work" "i've got to.."" that gets confusing i thought that was already a rule?").
- **Stages:** sense, humanize
- **Links:** goes with R-payoff-first; narrows the use of a first-person aside as a human tell (tools/humanization/human_tells.md)
- **Replaces:** nothing
- **Status:** active
- **Record:** 2026-12-02, his message of 20:07 local, lesson bad-trips-2026-12-02-2030.

#### R-clear-it | "It" where it is clear, the name where it isn't
- **Rule:** Whether to keep "it" or name what it stands for depends on the context. Name it when the thing it stands for is too far back, or when something in between could be taken for it; otherwise "it" is fine.
- **Why:** Joel, 2026-11-28: "it's not that we always want to name what it stands for, it depends on the context. sometimes you want "it" and sometimes it's unclear what exactly it stands for either bc it was too late after the rferent or there were other things between the referent and it that it could stand for"
- **Example:** before "it" / after "honesty"; before "won't look" / after "won't look at the truth"; before "11 a.m. to 11 p.m. Pacific, every day" / after (his) "11 a.m. to 11 p.m. Pacific time, every day" - the unit the reader would otherwise supply themselves, and the last window to go high confidence (Joel, 2026-12-02: "all high conf human after i specified \"time\" for Pacific"; e4fe68b1)
- **Checked by:** judgment.
- **Stages:** sense, humanize
- **Links:** builds on R-accurate-word
- **Replaces:** audit card S1; way 10 of the fixes brief; lesson romance-2026-11-23h
- **Status:** active
- **Record:** 2026-11-28, audit card S1, approved, with his note (quoted above).

#### R-gloss | Explain a term where the reader first needs it
- **Rule:** A term this article's reader may not know (R-gauge-audience) is explained where they first need it, in whatever form reads easily: inside the sentence, in a bracket, or in a sentence after. Don't explain what the words around it already say, and don't put an explanation on every name in a list.
- **Why:** Joel (old gate, no date recorded): "it's actually harder to read now with these 2 parentheticals. can you fix the reader?" Joel, 2026-11-26: "the main issues in your version were lack of explanation, connection, clarity"
- **Checked by:** judgment; no bracket count and no tool refusal.
- **Stages:** sense, humanize
- **Links:** builds on R-explain-hidden-links
- **Replaces:** audit card C24; gates E264, E342, E360; SKILL.md "Never a bare (X)"; "at most one per passage" in CLARITY-READ.md; lesson neuro-2026-11-25a
- **Status:** active
- **Record:** 2026-11-28, audit card C24, approved.

#### R-join-choppy | Join sentences only where the stretch reads choppy
- **Rule:** Sentences are joined where a stretch reads choppy and joining makes it flow; joining is not a step to perform on every passage, and a sentence may hold more than one step. A short sentence that reads below High in a window of its own right after a long one it answers is one place to try a join, where the two belong together and joined they read more naturally (his way 8); it is one try among the others, not an order.
- **Why:** Joel, 2026-11-05: "i basically just joined sentences to make it read more flowy and natural"
- **Example:** Bad trips, turn 78: B173's nibble and B176's rushing line each read Medium after a long sentence in the Beach Morning Glory section, and each read High joined to it with ", but" (the section Human High 322 in one window, 1fcf0738); the same day, Niacin's long sentence cut into three short statements read Low 42, and one sentence joined the way he talks read High 93, one case with other changes in it (lesson bad-trips-2026-11-28j).
- **Checked by:** judgment.
- **Stages:** humanize
- **Links:** goes with R-counts-send-to-read
- **Replaces:** audit card C14; "Short sentences that carry one thought are joined" in AGENTS.md; "One step a sentence" in MAKING-SENSE.md
- **Status:** active
- **Record:** 2026-11-28, audit card C14, approved. Then 2026-11-28, turn 78: the short line after a long one (lesson bad-trips-2026-11-28j, the editor's reading of its own record).

#### R-quote-what-is-said | Quotation marks where a "said" word wouldn't parse without them
- **Rule:** Where what a person, a feeling or an inner voice "says" is a bare word or phrase, it goes in quotation marks, so the sentence parses for a reader.
- **Why:** Joel, saved preference: ""Unlovable" is what shame "says" ... if you just say "Shame says unlovable" it doesn't parse for humans at all"
- **Example:** before "Shame says unlovable" / after ""Unlovable" is what shame "says""
- **Checked by:** judgment.
- **Stages:** sense, humanize
- **Replaces:** his saved preferences
- **Status:** active
- **Record:** his saved preference; narrowed on 2026-11-28 to his point, that the sentence has to parse, after the rules check found "always" read wider than his one case.

#### R-fit-his-chat-words | What he says in chat is fitted to the article
- **Rule:** Something Joel says in chat is not pasted into an article as it is. Its thought is kept and written so it makes sense to a reader in that place.
- **Why:** Joel, saved preference: "you can't just take what i say to you and publish it. it has to make sense in context"
- **Checked by:** judgment.
- **Stages:** sense
- **Links:** goes with R-keep-what-he-meant
- **Replaces:** his saved preferences; AGENTS.md "Reader-facing realization gate"
- **Status:** active
- **Record:** his saved preference.

#### R-contradictions-check | Every article is checked for statements that can't both hold
- **Rule:** In every article a fresh reader lists the statements that contradict each other. Each one the text doesn't explain goes to Joel as a question. Before paraphrasing a flagged closing sentence, check its actual claim and practical implication against what the paragraph already says. If the model-added sentence undercuts or overstates the position, test whether ending at the preceding sentence completes the thought. A cut must preserve every needed claim, caution, qualification and protected wording; make and record it only where the existing editorial authority permits. Otherwise repair or ask. A personal preference can coexist with uncertainty.
- **Why:** Joel, 2026-11-20: "let's make the contradictions check a standard step in joel-articles (especially for clearly contradictory statements that aren't explained)"
- **Checked by:** a fresh reader, then judgment.
- **Stages:** sense
- **Links:** goes with R-ask-when-needed
- **Replaces:** gate neuro-2026-11-20a; FIXING-AN-ARTICLE.md section 5 item 5
- **Status:** active
- **Record:** [The owner-authorized closing-sentence cut and its limits](../docs/lessons/2026-12-28-2140-context.md) (2026-12-28; lesson context-2026-12-28b).

#### R-section-pictures | A picture that sums up a section says what the section says now
- **Rule:** Before a post is updated, every picture in it that sums up a section or the whole article (an infographic, a map, a table, a chart) is read line by line against the text as it reads now. A line the text no longer says, says differently or contradicts (a dose, a step, a name, a claim, a typo) is changed in the picture with ChatGPT, at chatgpt.com in the browser, in his account. Each picture gets its own chat with the original attached, and the instruction names each change and asks to keep everything else exactly as it is. The result is checked line by line against the instruction and against the original, and goes into the post in place of the old file. A picture that sums up nothing (a meme, a photo) is left alone. The record lists each picture, what changed and why.
- **Why:** Joel, 2026-12-09 18:11 local: "also make sure the image in the article is updated, that shoul dbe a repo rule if there are images that sum up sections check to make sure they are still accurate if not edit them in chatgpt.com on your browser"
- **Checked by:** judgment; the lane reads each picture against the text before it updates the post.
- **Stages:** sense, show
- **Links:** goes with R-contradictions-check
- **Replaces:** nothing
- **Status:** active
- **Record:** 2026-12-09, neuro de-armoring lane, round x1209k (`articles/neuro-de-armoring/humanize/fix-20261108/x1209k/`). The route is the bad trips lane's of the same day (`articles/bad-trips/publish/IMAGE-UPDATES-20261209.md`).

#### R-close-read | A close word-by-word read for sense before a post
- **Rule:** Before an article goes into his post, every word is read for sense, to catch a real word standing where another belongs. An obvious wrong word is fixed and he is told; a word whose intended meaning is unclear goes to him. The read is tested with planted errors, as it is now.
- **Why:** Joel, 2026-11-03: "do we have more nonsense in here (from emulate i guess)? how are you not catching this?" and "make sure this closer reading is also part of the general joel-articles skill"
- **Example:** before "oily" / after "old"
- **Checked by:** judgment.
- **Stages:** sense, show
- **Links:** goes with R-his-own-text-stays
- **Replaces:** audit card C26; gate E331; SKILL.md "Word-for-sense read before publication"; his saved preferences
- **Status:** active
- **Record:** 2026-11-28, audit card C26, approved; then 2026-11-28, his answers on the open questions (15:23 UTC): approved (the planted-error test stays).

### 1.2 Say it once

Each point is made in one place, and what repeats or only fills space goes.

#### R-cut-repeats | Cut a repeat, a second explanation or filler when the article reads better without it
- **Rule:** A repeat, a second explanation of something already explained, or filler that a model drafted is cut when the article reads better without it, whatever Pangram says, and anything only that copy said moves to the place that stays. Where two places in one section say the same thing in different words, the first offer is the merge: one place, where the reader acts, holding every clause that only one of them had; a cut of one of them is offered only where a merge can't be made. An example, a term's explanation or a reason that adds understanding stays, and so does a qualifier the claim needs. A sentence that seems to restate or reassure is read for what it does before it is called a repeat. A cut is made only when no important meaning is lost; a sentence that implies something the reader should do is completed, not cut. A Pangram result is never the reason for a cut; the one exception he allowed is a title like "Dr." dropped as a hack, last (R-hacks-last).
- **Why:** Joel, 2026-11-06: "make the cuts regardless of pangram if it makes the guide read better, that was what we were supposed to do already prior" Joel (old gate, no date recorded): "overcompletion is when you already have it explained and then you explain it again." and "as much as possible we should be deduplicating because i feel the article is really too redundant" Joel, 2026-10-17: "you can only cut if it isn't losing important meaning or there's no good way to merge" Joel, 2026-12-02, on my 60-word agmatine conflict warning beside his 45-word one: "youurs was way bloated" Joel, 2026-12-07 20:21 local, after I had offered to cut one of two sentences on humic acid and then moved the steps up under the paragraph that repeated them: "don't you think it's kinda weird how i'm explaining dmso twice right there? can we make this more organized like merging the info on the remedies from fist para into the steps"
- **Example:** his warning is as long as the reader needs to act: "Serine can't help learning happen during an exposure therapy or EMDR session if you are also taking agmatine, since they work in opposite ways on the NMDA receptor. For exact timing between them, see the Glutamate Shield section." Mine (60 words) gave the reason as each substance's mechanism, named more kinds of session, added "so it's better kept for calming storms", and put the timing rule in brackets.
- **Example:** his serotonin syndrome paragraph (2026-12-03), less than half as long: he opened on what to do with the reason after it ("Avoid mixing 5-HTP with anything else that raises serotonin, like antidepressants or MAOIs, as this can cause serotonin syndrome"), cut a case report and detail the article gives elsewhere, and said the iboga waits in one rising sentence; his Scott paragraph put the tolerance drop beside the cravings, where he said the sentence belonged ("3rd sentence was in the wrong place"), and cut a hedge sentence and a long restatement to "This case suggests that in the right person, UMP can help rebuild synaptic membranes and recover dopamine receptors." His words: "your version was so bad, way bloated and failing clarity and point-first flow as usual".
- **Also:** A section that reads AI is read for what it says twice before any pattern in it is changed, and it is fixed whole: every repeat, not the first one found. A pattern fix where nothing is said twice is tested against the text as it stands and goes in only if it reads better.
- **Example (2026-12-08, after his "so you didn't see the tells? overcompletion, list of 3..."):** bad-trips, "No Rash Actions" said three things twice (the urgency is part of the state, in three places; write it down and go back over it; it can wait). As it stood, AI 92% (https://www.pangram.com/history/30935b2f-b76b-4fa3-a8a5-d2ea2d60b484); with one of the repeats merged, AI 88% (https://www.pangram.com/history/1da45534-518f-4f8b-89ec-2a199dda641d); with each thing said once, Human, High 234 in one window (https://www.pangram.com/history/b53429e8-2b49-46a7-996a-c52754639267), his own list inside that window word for word where it had read AI Medium. The same turn, the "What to Do and Say" list, where nothing is said twice, reworded by what the linter flags: AI 87% (https://www.pangram.com/history/c51d810a-1854-48af-8692-e7b7a919bef0) where the list as it stood read Human (https://www.pangram.com/history/359b5154-a29d-466f-8673-ecc6c80f56c5). His own fix of the helper paragraph that turn: my second sentence said the first again as two examples; he kept its one new instruction as five words ("nor pester them with a bunch of questions") and cut the rest (lessons bad-trips-2026-12-08e and f).
- **Also:** A sentence that reads below High may be a repeat inside its own section. In "Activated Charcoal" my closing "Medicines bind to charcoal too ..." repeated the first sentence's "drugs bind to activated charcoal". Six rewordings that kept that point read Medium or AI. His fix kept only the new part (medics), in a parenthesis on the first sentence, and read High 76 in one window (lesson bad-trips-2026-12-09h, way 66).
- **Example (his, 2026-12-21):** In the simulated model-kit abstract the question already named the endpoint, and the results already supplied the two conditional medians. He cut the extra endpoint sentence and the four-minute recap, while naming the primary outcome where it did necessary work in the qualification about nonfinishers. He reported Human High on his first try. Check what the reader already knows, then whether the new sentence can do all the remaining work without the recap; do not cut an independent finding or necessary limit. [Exact aligned pair and replay](../docs/lessons/2026-12-21-2059-genre-owner-corrections.md). The replay still repeated the endpoint; the newer held-out abstract failed Pangram even after editing, so this is a teaching example, not a proven cure.
- **Also:** Rules a manual gives in full in one place are not given again in short in another; the second place keeps what only it has to say and links the full ones. Look for that before giving a string of rules its reasons. The Hearthwork group manual's appendix gave the remote-call rules a fourth time and was the only AI left in its part of his whole check; with a reason written for each rule it read AI in eleven windows (https://www.pangram.com/history/60402490-fc45-4bc2-b8c5-305b63bf1403), and cut to the one new thing, where everybody is, with a link for the rest, the section read Human, High 703 in one window (https://www.pangram.com/history/a5f31d93-d93e-4b65-a201-ff8473721082).
- **Example (his, 2026-12-23):** I offered "start every session by telling each other where you actually are that day" and a second sentence on why last week's answer won't do, which "every session" already says. He dropped the second and used the room for another thing partners need to tell each other: "and how much privacy there is in the space". Lesson hearthwork-2026-12-23a.
- **Checked by:** judgment.
- **Stages:** sense, humanize
- **Links:** goes with R-cuts-shown; goes with R-never-cut-important; goes with R-link-not-repeat
- **Replaces:** audit cards C06, C29; gates E209, E210, E257, E260, E328, E378; lessons bad-trips-2026-11-06a, bad-trips-2026-11-11 (every other place goes), neuro-2026-12-02d (his short warning); "each sentence they can lose goes" in AGENTS.md; "Cut a sentence that restates, sums up or reassures" in the old gate; "Cut the hedge or the filler sentence" in EMULATE-FALLBACK.md; the two "My pick" lines in CLARITY-READ.md; his saved preferences
- **Status:** active
- **Record:** 2026-11-28, audit cards C06 and C29, approved; the repeat rule and the overcompletion rule made one, as his note on C07 asks ("in general merge any rules that could be merged").

#### R-specific-or-cut | A line that could be said in any situation is said for this one, or it goes
- **Rule:** Each sentence earns its place by saying something about this situation: what this reader, in this state, does, sees or can expect. A stock line of reassurance or therapy talk that would fit any hard night unchanged ("You don't have to decide tonight.", "Be gentle with yourself.") is filler. The editor says it for this situation (who does what, when, with what from the text or the guide), and if it can't be said that way, it goes and the cut is listed. A caution, or a line he wrote, goes to him first (R-cuts-shown). A point any guide would make is not cut for that reason alone: where the reader needs it, it stays, said briefly, and the space and the weight go to what only this article has.
- **Why:** Joel, 2026-12-06 15:24 local, on my cut of "You don't have to decide tonight.": "yeah that's cookie cutter therapy speak. we should try to avoid that cookie cutter filler. if it can't be said specific to the situation it doesn't dserve its spot. make that a rule." Joel, 2026-12-06 23:15 local, on the Room entry cut from the Grounding Menu: "we acn't ignore stuff just because any guide would mention it, but we should mostly focus on the unique value here not giving equal weight and time to the obvious stuff."
- **Example:** bad-trips, "Abuse Memories Surface?": "You don't have to decide tonight." added by itself to a paragraph that read Human High 111 (https://www.pangram.com/history/d05be6e2-3006-466f-94d4-3cbb5b03ab05) turned all 122 words AI High (https://www.pangram.com/history/7d78a808-5be7-4c56-937e-cf622545d391). What it means there is said by the sentences that name who, when and what: "After you've slept, you can go back to what you wrote with a trauma-informed therapist, an integration specialist (...), or a grounded person you trust. With their help, you can start to work out what it was that you saw." The section with the line cut is in the guide as he checked it (https://www.pangram.com/history/02494ec5-733f-478e-b4d4-52ecab114184).
- **Example (his, 2026-12-06 16:22):** bad-trips, "After the Storm": the guide's eight questions ("Then ask what actually happened. What was medical or environmental? What was emotional? ... What needs therapy, an apology, rest, or plain practical action?") held the section AI as they stood and as I rewrote them; his version says the two things only they carried, as facts tied to the noun just named: "Sometimes the blockage was medical or environmental rather than psychological. Sometimes there's a change in one's outward life that's needed in addition to inner change." In the same fix the list of nine don'ts became what to do: "Integration therapy has you investigate what the blockage is. Diagnose and debug why that session didn't work or made things worse while you're sober and thinking well." Human, one High window of 269 (https://www.pangram.com/history/dbe4b100-2ef3-4bce-82b5-fb934c9424af); lesson bad-trips-2026-12-06f.
- **Also:** How a stock line gets said for the situation: think inside it. Take each piece of the advice and ask whether it would work, and make sense, for this reader, in this state, at this hour and in this place; where it wouldn't, say so, and say what to do then. The walked-back part changes what the reader does (a lamp that throws scary shadows stays off; at 3 a.m. the call goes to a warm line, since a friend is asleep). A bracket that only restates the advice, or decorates it, changes nothing and reads the same as the flat line. A new voice, or a reason tacked on each item, doesn't do it either. Joel, 2026-12-07 22:31 local, on his own version of "Alone at 3 in the Morning" after six wordings of mine read AI 100%: "pangram just hates generic therapy speak (generic stuff in general but esp generic therapy speak which AI has colonized). the solution here required thinking inside the therapy speak to walk back the stuff that might not make sense".
- **Example (his, 2026-12-07 22:31):** bad-trips, "Alone at 3 in the Morning". Mine, AI 100% as it stood (https://www.pangram.com/history/d2953f70-14e2-404c-9ff9-fafb35e1b0b5) and in six wordings (plain, a talking voice, a reason on each thing): "The triage app has the stripped-down 3 a.m. plan. Once the lamp is on, the keys are away, and "No big actions until morning" is visible, use the phone only to reach a calm person or support service." His, Human High 184 in one window (https://www.pangram.com/history/68317008-65ed-4d26-97a7-e3e02d6a7875): "The triage app has the stripped-down plan for when you find yourself in an overly intense altered state late at night with nobody around to help. Basically, start by turning a lamp on (unless it projects scary shadows on the wall!), putting the car keys out of reach, and maybe even sticking a "No big actions until morning" sign somewhere you'll see it." and, for the phone, "If you still need some extra help, dial up a calm friend (wait, that might not work at 3a.m., maybe try a warm line), and if they need a little help to help you, send them the human-anchor script." He said the situation where I had a label ("the 3 a.m. plan"), questioned the lamp and the friend from inside that night, made the note optional ("maybe even"), said what the script is for, and put calming yourself before calling anyone. He also changed the heading, which read Medium as "Alone at 3 a.m." The same move on the section before it, "Get One Human Anchor" ("in the room" walked back to the phone, since its script is sent to someone who may be far away; "one more calm adult" held to one, since more is the crowd its first paragraph warns about; a crisis professional said as the phone lines; blanks in the script for what was taken and where), took that section from AI in place, where it pulled his section's start into an AI window (https://www.pangram.com/history/a6a12395-3fd2-4a53-b754-3894939c3cc8), to Human with every window High but one Medium sentence (https://www.pangram.com/history/9d330ba2-2dd5-44c9-bb28-b9c86833f93b); four tighter tries whose brackets only decorated the advice ("not zero and not five") had read AI 100%. By itself that try still read AI (https://www.pangram.com/history/3d94dfab-74df-495f-9e7e-2b391ece72bb), so it was not done (R-no-hiding-paragraphs); lessons bad-trips-2026-12-07o and p.
- **Example (his, 2026-12-08 00:20):** his own version of "Get One Human Anchor" reads Human High 288 by itself (https://www.pangram.com/history/7369e921-150f-4383-a64f-d1a917a95984) and High 472 with his next section (https://www.pangram.com/history/a5131035-6b53-4492-bed6-5959331548c4). He kept my second paragraph but for one sentence, a reminder the sentence after it makes anyway ("Just keep in mind that one person can only handle so much."); put back, it sits by itself at Medium (https://www.pangram.com/history/6485b4fa-2f2d-4794-99ef-7edb2521cd12). In the first paragraph, where I had general statements ("Alone, a frightened or dead-certain mind tends to just keep circling the same thought." and "... somebody explaining what it all means while somebody else panics along with you."), he said what the reader feels: "It's when you're alone that you tend to be more vulnerable to fear or "inescapable conclusions."" and "you can ironically feel alone in a crowd, or stuck with the loudest people by your side." Each of mine reads High when it is the only one of mine in his paragraph (https://www.pangram.com/history/93aa7882-b587-422f-9951-fff1d3c2b227, https://www.pangram.com/history/d8af0d60-44e0-4373-8be9-b9bf3584e4bc): no one sentence was the tell, and one sentence a paragraph that only he would write carried the plainer ones. The script he thought through from both ends: the friend who gets it ("You don't need special training", "just please stay with me for a bit"), the sender's reason before each thing asked ("My mind is going too fast, so please speak slowly"), and, where "remind me where I am" can't work on the phone and I had patched it with blanks to fill in, a request that can ("Remind me to breathe"); lesson bad-trips-2026-12-08b.
- **Checked by:** the clause audit, item 9 (tools/humanization/clause_audit_brief.md); a fresh reader given tools/humanization/his_fixes_brief.md (ways 42, 44, 52 and 53).
- **Stages:** sense, humanize
- **Links:** goes with R-cut-repeats; goes with R-ground; goes with R-cuts-shown; goes with R-no-hiding-paragraphs
- **Replaces:** nothing; lesson bad-trips-2026-12-06b
- **Status:** active
- **Record:** 2026-12-06, his message of 15:24 local, lesson bad-trips-2026-12-06b.

#### R-reason-not-label | Advice comes with a reason the reader can test, said the way he reasons
- **Rule:** Where the article tells the reader what to do, what to hold off on or what their state is, it gives the reason, and the reason is one the reader can try for themselves in the state they are in. A label from outside ("Psychiatrists call thoughts like these grandiosity"), the rule from the section before said again ("so keep the lock on for the same 24–72 hours"), a slogan ("Bliss is not proof of safety") or the list of signs any leaflet gives is generic even when it is about this very situation: it tells the reader what somebody else concluded about them and gives them nothing to do with their own thought. Before writing such a line, the editor looks for how he reasons about that very thing, in the article and in his other guides (a story of his, what he says to the person, the test he uses), and says the reason that way. Where the article holds none, the editor asks him one pointed question; it doesn't fill the place with a standard line or invent a reason for him (R-no-invented-life). What he leaves open stays open (a vision may be a real insight; his test tells which). Emergency checklists are the exception: there the short instruction is the right form. A passage like this can read Human High, so Pangram doesn't find it; a read of the whole article does.
- **Why:** Joel, 2026-12-06 20:52 local, on my version of a section that read Human: "the whole section actually sounded super lame and generic, we need to check the guide for lame generic junk like that. i fixed it" Joel, 2026-12-06 23:15 local, confirming this reading: "yes exactly. ... it's like ok psychiatrists or someone calls this something, how does that impact anyone? we're looking for actually how to test things, what makes sense, think it through, what to do... not just labeling stuff as if it solves everything."
- **Example:** bad-trips, "If the Trip Feels Amazing". Mine (Human; High 23, Medium 12, High 24, Medium 27, High 81; https://www.pangram.com/history/79ed4656-7b68-4520-9b21-46c09a6fac78): "Psychiatrists call thoughts like these grandiosity, and they're one of the signs of mania, along with feeling rested on three hours of sleep. Feeling this good will make you want to wave off anyone who tries to ground you, so keep the lock on for the same 24–72 hours." His: "The important thing is whether you can question your thoughts. ... If everyone "must" do something, what happens when reality hits and they don't do it? That's what happens in daily life, so if God isn't able to handle that, that's not a very powerful God. What happens when someone says your ideas are wrong, can you listen and consider their points? That's what differentiates grandiosity and mania from genuine spiritual insight." And where the guide had "Have I slept?" with a rule, his gives the reason turned on the reader's own aim: "everyone needs to get deep restorative sleep, so what is the mission worth if it can't even accomplish that first?" (https://www.pangram.com/history/9c1bcfdd-b241-48d8-8674-97c01ca92ef1, Human, High 246 and High 199). The guide already showed how he reasons with such a thought (he asks the commanding voice for its timeline in The First Five Minutes; "Yes, I know you are God. God is in everyone" in When Talk Turns to Harm), and I had brought a clinical frame from outside it.
- **Also:** A section of instructions says why while it gives them. Where the reader's first urge would be wrong, the section names the urge and says why it goes wrong, which answers the question the reader is about to ask. Joel, 2026-12-08 21:27 local: "pangram really hates the instruction manual style. that's ok because people also hate it. what flips pangram human and reads better is to explain why we are giving these instructions while giving them ... so we need to ask questions or answer questions in the process, show how the instructions might be unexpected, wrong, surprising, that kind of thing." His "When Talk Turns to Harm" read Human, High 275 in one window (https://www.pangram.com/history/1d85f85a-5548-4205-b989-aded18f4d914); the same text without its two "why" sentences ("because often the real issue is the person feels like nobody could possibly understand how they feel"; "We have a natural urge to stand up to delusions and threats, but we don't want to prove them right that this requires a fight") read AI 100% in six windows (https://www.pangram.com/history/e2e847b0-d4e4-4eb7-bbfb-3fcea867fa0c). Way 62 in tools/humanization/his_fixes_brief.md; lesson bad-trips-2026-12-08p.
- **Also:** A list of resources is ordered by the reader's path, and each group opens on who it is for and when, which is the group's reason. His "Who to Contact" (2026-12-09): trip lines, then help afterward, then general crisis lines "if you can't reach the above services"; Human, High 334 in one window (https://www.pangram.com/history/eaeb8e34-15ca-4cc5-8be3-838bfb869c8a), where my four forms of the same services in another order read AI. Way 64; lesson bad-trips-2026-12-09a. The list is checked as one text, since entries that each read High alone can read AI as a run; in both Hearthwork manuals the order, each group there because the one before didn't fit, and a need or obstacle leading to each instruction took it from AI to Human, High 937 in one window (https://www.pangram.com/history/7c5f5d32-53a8-44bd-8404-e9dd9d854cbb). A reading list of books stays plain entries. Lesson hearthwork-2026-12-22b.
- **Checked by:** the clause audit, item 10 (tools/humanization/clause_audit_brief.md); a fresh reader given tools/humanization/his_fixes_brief.md (way 46); a read of the whole article for it when he asks (the first: articles/bad-trips/humanize/h91-20261201/RESULTS-H107.md).
- **Stages:** sense, humanize
- **Links:** builds on R-specific-or-cut; goes with R-ground; goes with R-slop-that-passed; goes with R-no-invented-life; goes with R-few-cautions
- **Replaces:** nothing; lesson bad-trips-2026-12-06i
- **Status:** active
- **Record:** 2026-12-06, his message of 20:52 local (articles/bad-trips/humanize/h91-20261201/HIS-MESSAGE-20261206-2052.md), lesson bad-trips-2026-12-06i. He confirmed the reading on 2026-12-06 23:15 local ("11a yes exactly"; articles/bad-trips/humanize/h91-20261201/HIS-MESSAGE-20261206-2315.md). 2026-12-08, his round-74 answer (articles/bad-trips/humanize/h91-20261201/HIS-MESSAGE-20261208-2127.md), lesson bad-trips-2026-12-08p (a section of instructions says why while it gives them). 2026-12-09, lesson bad-trips-2026-12-09a (a list of resources ordered by the reader's path). 2026-12-22, lesson hearthwork-2026-12-22b (such a list is checked as one text).

#### R-cuts-shown | Every cut or merge can be seen and put back
- **Rule:** Every cut or merge is listed with its before and after, so he can put one back. A cut to text he wrote himself, or to a warning or caution, is proposed to him on the marking page with the "after" already made; any other cut of a model's text is made and listed.
- **Why:** Joel, 2026-11-20: "don't cut "sensitivity varies" ... if it gives the reader nothing to do, we can explain they should try less at first"
- **Checked by:** judgment; the list of cuts is part of the turn's report.
- **Stages:** show, record
- **Links:** builds on R-cut-repeats; goes with R-after-shows-result; goes with R-few-cautions
- **Replaces:** audit card C06; "without a Pangram reason or a card" in FIXING-AN-ARTICLE.md; AGENTS.md "Treat deletions and consolidations as explicit proposals"
- **Status:** active
- **Record:** 2026-11-28, audit card C06, approved.

#### R-link-not-repeat | Point to the other section instead of saying it again
- **Rule:** While working, look for places where a section should call out and link to another one, so the article doesn't repeat itself. A subject already covered is not brought back needlessly: where it fits, what is said about it stays with its first mention. A practice or remedy of his that the article explains has a heading of its own, however small, so every other mention is a few words linked to that heading and never a second explanation. When a version of his goes in, each thing it says is looked up in the rest of the article the same turn: what is said nowhere else stays, a thing with its own section becomes a link, and what the same section already says goes to him as a card with the cut tested. A line that reads Human alone and AI in its section is read first as a repeat of what stands just before it.
- **Why:** Joel, saved preference: "you should always be looking to see whether a section should be calling out and linking to another one to avoid duplication, redundancy etc." Joel, 2026-11-23: "didn't you already mention magnesium? is there no way to keep it with the previous mention?" Joel, 2026-12-07 17:15 local, on Systema breathing in the bad trips guide: "maybe you can make a little subheading for systema brewathing part so that if it's referenced elsewhere in the article it can point back to that anchor (i think it would hopefully be just minimally referenced in various places, no need for more explanations of it tho)" Joel, the same day, on his own rewrite of a step: "probably duplicating info in other places, ideally we can prevent that..."
- **Example:** the last of the brain steps counted off seven conditions for calling medics right after "So if any of the checks above fail, call medics right away". Alone it read Human High; in the section it read AI High in three wordings; a link to the guide's Call Medics For list read High both ways (bad trips guide, turn 110).
- **Checked by:** judgment.
- **Stages:** sense
- **Links:** goes with R-anchor-links; goes with R-shared-links-and-passages
- **Replaces:** his saved preferences (second half); audit card C21; "everything about it goes with its first mention" in the fixes brief; lesson bad-trips-2026-11-23i
- **Status:** active
- **Record:** his saved preference; 2026-11-28, audit card C21, approved; 2026-12-07, lessons bad-trips-2026-12-07e and f (a heading for a thing explained; his new version checked against the article).

#### R-shared-links-and-passages | Across his Substack, one link per thing and one copy per shared passage
- **Rule:** Whenever an article mentions something he has a reference link for, it links that link; an article that mentions another of his articles links it, and where it speaks of one part of that article, it links that part (the section's anchor), asking him when unsure which part; a passage several articles share is kept once. Where he gives the core of an explanation for a thing (what it is, in his words), every article that explains the thing says that core and links his page for it.
- **Why:** Joel, 2026-11-20: "anytime i mention it in any article you already know to link that one, or if any article mentions another, it links that, or if there are things that should be like snippets that are the same in different articles we can store them once rather than twice" Joel, 2026-11-28: "for linking to other substack posts, if i'm specifcally talkinbg about one part of it, link to that part that's relevant (ask if unsure)" Joel, 2026-12-07 00:45 local, on Systema breathing: "i have more info at systema.innerself.love so just link systema breathing to that as it will be up to date on my systema findings and explanations. that should also be propagated to any articel that talks about systema make sure the explanations share the common core and link to that."
- **Also (the editor's reading of its record, 2026-12-19, lesson hearthwork-2026-12-19b):** where one article carries a passage another has finished (the Hearthwork pairs manual carrying the group manual's), it carries it word for word and block for block, changing only the words its readers can't use (a coordinator, a circle, supervision), and puts anything of its own in a block of its own. One changed clause, an added sentence, a split or two blocks merged turned the group manual's passing wording AI each time (P501, P211, P553, P448), and the same blocks carried back read High.
- **Checked by:** judgment.
- **Stages:** sense, record
- **Links:** goes with R-link-not-repeat; goes with R-anchor-links
- **Replaces:** his saved preferences
- **Status:** open question: he is still deciding on a system to track this across the Substack. Until then, the links he has named are used wherever their subject comes up.
- **Record:** his saved preference; 2026-11-28, links to the part meant (his message of 15:23 UTC); 2026-12-07 17:15, his fuller explanation of Systema breathing (continuous breath through the nose, no forced timing or volume, breathing as priority so the parasympathetic nervous system takes over, breath and body as two streams of awareness) is in the bad trips guide under "Systema Breathing", and his page systema.innerself.love stays the link.

### 1.3 Lists

When a list helps the reader and when it reads like a machine's.

#### R-lists-only-when-needed | A list only where one is really needed
- **Rule:** Prose is the default; a list is used where the content really is a list.
- **Why:** Joel (old gate, no date recorded): "try to avoid that unless it's really needed"
- **Checked by:** judgment.
- **Stages:** sense, humanize
- **Links:** comes before R-unpack-lists
- **Replaces:** audit card OLD-GATE; "Lists themselves are fine" in the old gate
- **Status:** active
- **Record:** 2026-11-28, audit card OLD-GATE, approved.

#### R-unpack-lists | Unpack a list where its audience needs each item explained
- **Rule:** Ask what these readers need from the list (R-gauge-audience). Keep a list of names where names will do, as with fifteen medicines to avoid. Explain the items a reader may not know or needs help acting on. Sometimes the missing piece is how two items go together. Show that once and leave the familiar items short. His two list paragraphs are examples, not a form.
- **Why:** Joel, 2026-11-07: "high conf human on first try. seems like you didn't even try to make it less like a massive robotic compressed list." Joel, 2026-11-28: "i wouldn't necessarily unpack every list robotically, that could be bloating things obviously like say we have a list of contraindications, we can list 15 meds and pangram is fine with that, no need to unpack each one, but if the list contains things that aren't so obvious and could use explaining, then that's part of the clarifying rule" and "re: compressed, that rule looks too general. it depends on the audience. does the audience need to know how to act on each item? then you can't just use a compressed list. do they know what the items mean? etc."
- **Checked by:** judgment.
- **Stages:** sense, humanize
- **Links:** builds on R-gauge-audience; builds on R-explain-hidden-links; goes with R-lists-not-overfull
- **Replaces:** audit card C13; lessons bad-trips-2026-11-07j, bad-trips-2026-11-12a and f; the list frames in SKILL.md and AGENTS.md; "these six come before any other rewrite"
- **Status:** active
- **Record:** 2026-11-28, audit card C13, approved, with his note (quoted above); made to depend on the audience by his message of 15:23 UTC. Revised 2026-12-16 (humanize-2026-12-16a).

#### R-lists-not-overfull | Don't fill a list to cover every hole
- **Rule:** An AI list tends to hold too much. Look for a balance: one word can sometimes say two items, and an item that is beside the point or explained elsewhere can go. What the reader has to check for themselves stays, "etc." only ends a run of examples of one thing, and a firm don't stays firm where someone could get hurt.
- **Why:** Joel, 2026-11-28: "in general AI tends to have too much in its lists, because it wants to cover every part of the advice and avoid holes in the argument. there should be some balance there. sometimes we can say two things with one word, or sometimes one part of the list is more tangential or it's already expalined elsewhere" Joel, 2026-11-12: "putting back the symptoms that don't overlap which you cut"
- **Checked by:** judgment.
- **Stages:** sense, humanize
- **Links:** goes with R-unpack-lists
- **Replaces:** audit card C13; "fewer reasons" in lesson bad-trips-2026-11-12a; lesson bad-trips-2026-11-12e
- **Status:** open question: what looks right in different kinds of list is still to be tested with him ("we can do some more testing on this to see what looks right in different cases"). Until then, each list is judged on its own.
- **Record:** 2026-11-28, audit card C13, approved, with his note (quoted above).

### 1.4 Cautions and safety

How few cautions an article carries, where they sit, and which ones stay.

#### R-few-cautions | Few cautions, each said once, none that treats the reader as an idiot
- **Rule:** A safety, caution or reassurance line stays only where it changes what the reader does there, isn't said elsewhere, and doesn't treat the reader as an idiot. Anything could hurt somebody, so "it could hurt" is never by itself a reason for a caution. Sometimes the cautions can sit together in one section instead of being repeated through the article. A caution that fails is proposed to him on the marking page, cut or moved to that section, with the "after" already made (R-cuts-shown).
- **Why:** Joel, 2026-10-23: "all the extra extra ridiculous safety language which gets repeated everywhere" Joel, 2026-11-28: "i'd like to be a bit more strict on the safety thing, in general we want to minimize the placement of caution statements -- sometimes we can just put all the cautions in one section rather than repeat them everywhere. there's always something that could hurt a reader. if i say drink water, that could hurt if they drink it wrong or too much, so we should question whether this caution statement is making the reader into an idiot." and "she said, "breathe in now, if it feels safe" -- i commented, "you mean it might be safer not to breathe in?" this kind of stuff is annoying as hell"
- **Checked by:** judgment.
- **Stages:** sense, humanize
- **Links:** goes with R-safe-word; goes with R-model-cautions-checked; goes with R-cut-repeats; goes with R-cuts-shown
- **Replaces:** audit card C08; gate E247; "Reassurance lines are content, not scaffolding" and "Safety lines ... are not boilerplate however generic" in FIXING-AN-ARTICLE.md; his saved preferences
- **Status:** active
- **Record:** 2026-11-28, audit card C08, to revise, written as his note says; the rule on few cautions and the idiot test made one rule.

#### R-safe-word | "Safe" has to be needed and clear
- **Rule:** Each time "safe" appears, check that it needs to be there and that it is clear what it refers to and how the reader would make sure of it. "If it's safe" is an AI tell.
- **Why:** Joel, 2026-11-11: "pretty much any time you see the word "safe" make sure it needs to be there and there's no ambiguitiy about what it's referring to or how one would ensure that"
- **Example (2026-12-08):** bad-trips, No Rash Actions had "it doesn't make it safe tonight for you to murder or assault someone". Joel: "like maybe tomorrow it could be "safe" to murder them? how does ai come up with this crap". "Safe" there was on a thing that does not get safe; he cut the sentence (lesson bad-trips-2026-12-08h).
- **Checked by:** the linter points at the word; judgment decides.
- **Stages:** sense, humanize
- **Links:** goes with R-few-cautions
- **Replaces:** his saved preferences; tell W127
- **Status:** active
- **Record:** his saved preference.

#### R-model-cautions-checked | A model's caution is checked against his words and its source
- **Rule:** A caution a model wrote is also checked against what Joel himself has said on the subject and against its source. He is asked only when it contradicts those; whether it could hurt someone is not the test (R-few-cautions).
- **Why:** Joel, 2026-11-25: "i do not recommend calling poison control to see about giving charcoal" Joel, 2026-11-28: "there's always something that could hurt a reader."
- **Also:** A caution is read for what it allows, before any pattern in it is changed and before any check. For each "not", "don't" and "isn't safe": what does the sentence say is OK, and when? A word that limits when (tonight, for now, yet, until) on something that is never OK says it can be OK once the limit is past, and a section's frame (wait and look again) is not carried onto harm. I reworded "it doesn't make it safe tonight for you to murder or assault someone" as "it's still not OK tonight to murder or assault someone", tested it (Human, High 234) and told him every item of the caution stayed. Joel, 2026-12-08 12:57: "it sounds like you're saying it might be ok tomorrow to murder someone". His caution is one sentence with no clock, "That goes double for anything that would harm someone (including yourself), or that the other person hasn't consented to." (https://www.pangram.com/history/b08985a6-292c-499d-a6fc-139c69dfe52a, Human, High 117 in one window; lesson bad-trips-2026-12-08h).
- **Checked by:** the linter fails a sentence with a harm that is never OK, a word that limits when, and "OK", "safe" or the like, and flags the same without that word (`tools/humanization/tells_lint.py`, O86; `tests/test_scoped_never.py`). The reading for what a caution allows is judgment.
- **Stages:** sense
- **Links:** goes with R-few-cautions; goes with R-ask-when-needed
- **Replaces:** audit card C08; "For each instruction in a caution ... ask on the card" in FIXING-AN-ARTICLE.md
- **Status:** active
- **Record:** 2026-11-28, audit card C08, to revise: the card's "or following it could hurt or confuse the reader" is dropped, as his note says.

#### R-his-warnings-stay | His harm-reduction warnings stay, by meaning and facts
- **Rule:** A warning Joel wrote against a dangerous combination stays in the article. Its words may change while the humanizing is done, as long as every fact stays: what, when, how much. Amounts he wrote stay, and the editor adds none. Where it repeats another of his warnings, moving it to one place or cutting the repeat is proposed to him (R-few-cautions).
- **Why:** Joel, 2026-10-11: "it's not instructions FOR mixing, it's instructions AGAINST a dangerous combo. That's called harm reduction." Joel, 2026-11-04: "8a not sure why you had to ask that, the whole point is rewording stuff here"
- **Checked by:** judgment.
- **Stages:** sense, humanize
- **Links:** goes with R-keep-what-he-meant; goes with R-few-cautions
- **Replaces:** audit cards C08, C10; gates E162, E358; "No drug amounts or recipes, even inside a warning" and "held word for word" in FIXING-AN-ARTICLE.md; his saved preferences
- **Status:** active
- **Record:** 2026-11-28, audit cards C08 (to revise) and C10 (approved); then 2026-11-28, his answers on the open questions (15:23 UTC): approved (no amounts added).

### 1.5 Evidence and sources

What an article claims, what backs it, and how much research it carries.

#### R-science-first | In a science article, get the science right before the wording
- **Rule:** Before a science article is humanized, its claims are checked, so the wording isn't worked on twice. A paragraph whose tries keep reading AI, or that he sends back as unclear, has its claims checked again before the next try: a claim that doesn't hold can't be worded clear.
- **Why:** Joel (no date recorded): "the first thing before humanizing a science article is to make sure the science is right". On 5 December his fixes of W-P48 and W-P51, each after ten tries of mine read AI, changed the claims: the catch's two signs don't tell high cortisol from low (his research), and slow COMT is about adrenaline, not cortisol ("I don't know if he had high cortisol"). The twenty tries had reworded claims that didn't hold (lesson neuro-2026-12-05b).
- **Checked by:** judgment.
- **Stages:** start, sense
- **Links:** comes before R-reads-well-first
- **Replaces:** audit card C19; lesson neuro-2026-11-07a (its card for every open flag is dropped)
- **Status:** active
- **Record:** 2026-11-28, audit card C19, approved.

#### R-claims-match-sources | No benefit or risk wider or vaguer than the sources show
- **Rule:** A benefit or a risk is stated no wider and no vaguer than its sources show. Where the evidence tells forms or doses apart, the form or dose is named.
- **Why:** Joel, 2026-11-08: "you can't say "they help some people" since you showed zero evidence that they do ... the fact that the VA recommends them is not science" Joel, 2026-11-20: "don't make it seem like niacin in general or "certain formulations" causes liver injury. that's not true."
- **Checked by:** judgment.
- **Stages:** sense
- **Links:** builds on R-science-first
- **Replaces:** audit card C19; lessons neuro-2026-11-08g ("only against placebo, harms beside it"), bad-trips-2026-11-20b ("from the study that compared them")
- **Status:** active
- **Record:** 2026-11-28, audit card C19, approved.

#### R-studies-where-expected | Cite a study only where the reader expects evidence, and ask at the start how much research the article carries
- **Rule:** Looking up a study to back a point can be good, but it looks odd where the reader wouldn't expect one. Add evidence where it fits the context, and ask Joel when that is unclear. When work on an article begins, ask him one plain question, how much research evidence goes in: none (his experience and reasoning carry it); a little, only where a reader would expect a source; or full citations for every claim of fact. The answer decides whether studies are looked up at all, and where.
- **Why:** Joel, 2026-11-28: "one thing i notice is you tend to try to look up studies to give evidence, which can be good, but sometimes it can look weird if that's not what the reader would expect there. so try to make sure that is appropriate in context and if unclear you can ask the author. probably also good at the beginning of any article to ask how much research evidence shoudl go into the article. you can brainstorm this also"
- **Checked by:** judgment.
- **Stages:** start, sense
- **Replaces:** audit card C19; gate E212 (now one case)
- **Status:** active
- **Record:** 2026-11-28, audit card C19, approved, with his note (quoted above); then 2026-11-28, his answers on the open questions (15:23 UTC): approved (the one question with three answers).

#### R-his-experience-stands | Once he says his experience stands, it is written as his
- **Rule:** When Joel says a point rests on his experience and stands, it is written as his, and no further source objection is sent on it.
- **Why:** Joel, 2026-11-24: "I don't care if the science isn't clear on this yet but I and everyone I know are totally clear about this."
- **Checked by:** judgment.
- **Stages:** sense, show
- **Links:** goes with R-claims-match-sources
- **Replaces:** audit card C19; lessons bad-trips-2026-11-24b and i
- **Status:** active
- **Record:** 2026-11-28, audit card C19, approved.

#### R-citations-not-assumed-cut | A missing citation isn't assumed cut on purpose
- **Rule:** A citation missing from his version stays out when it makes sense that he removed it or when nothing left rests on it; otherwise it goes back where its claim is, or he is asked.
- **Why:** Joel, 2026-11-06: "if it's not needed fine, if it is put it back ... don't assume a citation was removed on purpose unless it makes sense that it owuld be, ask the user if unsure"
- **Checked by:** judgment; the check of key facts warns when a citation's year is lost.
- **Stages:** sense, record
- **Links:** goes with R-keep-what-he-meant
- **Replaces:** gate E380; AGENTS.md "A citation missing from Joel's version"
- **Status:** active
- **Record:** 2026-11-28, audit card C19, approved (kept as it was).

### 1.6 Voice

What makes the prose sound like Joel and like a person.

#### R-human-tell | What counts as a human tell
- **Rule:** A human tell is something a model tends not to write. It comes from Joel's writing, from other human writing, or from a list of real human tells; a phrase any model writes isn't one, whoever wrote it.
- **Also:** the editor never names its own phrasing as a human tell, in an ask to him or in a check's record; it names the AI tells it sees and fixed. Joel, 2026-12-07: "all of those human tells could easily have been written by AI, and i'm pretty sure they were. if you don't know what a human tell is then stop pretending that you do, just focus on what the ai tells are" (lesson neuro-2026-12-07b).
- **Why:** Joel, 2026-11-26: "in general, if AI wrote it, it can't be a human tell, right? fix that rule... you could make a human tell if you have a list of real human tells or if you're copying from human writing perhaps" Joel, 2026-11-27: ""it's the same kind of thing" isn't a human tell, ai can write that also ... post-ashwa is a human tell bc ai doesn't tend to reduce the full name"
- **Checked by:** judgment.
- **Stages:** humanize, show
- **Links:** comes before R-human-tell-attempts
- **Replaces:** audit card C15; the four older definitions (budget file, old gate, tell panel, lesson neuro-2026-11-24); way 28's "what only he could" clause; "none of it is your own writing"
- **Status:** active
- **Record:** 2026-11-28, audit card C15, to revise, written as his note says.

#### R-human-tell-attempts | The editor tries human tells in the author's style, and the author approves them
- **Rule:** Copying the author's style, the editor tries to write human tells itself, from the author's own writing where there is some. Each one it makes up is a "human tell attempt", shown to the author on the marking page, until the author approves, rejects or changes it; only then does it count as a human tell. A tell taken from a real list of human tells counts as one already (R-human-tell). This is for better writing in any article where it fits (perhaps not an academic study); passing Pangram doesn't need it. He asked for it as a higher priority to develop.
- **Why:** Joel, 2026-11-28: "if the model wrote a human tell that comes from a legit list of human tells from human tells, then that would still bea  human tell. the model is also trying to copy the style of the author so it should be trying to create these human tells itself" and "should then be categorized as "human tell attempts" which the author would then approve reject or modify before they can be categorized as human tells. this should be higher priority to develop to better match the author's voice and make the prose sound more human"
- **Checked by:** Joel's answer on each attempt.
- **Stages:** humanize, show, record
- **Links:** builds on R-human-tell; goes with R-humor-lesson; goes with R-no-invented-life; goes with R-marking-page
- **Replaces:** audit card C15
- **Status:** to build once the bad trips guide is finished (his answer, 2026-11-28 18:52 UTC: "yeah can try the human tell attempts after we finish the bad trips post"); of the things still to build it stays the higher priority (card C15). His fixes teach the Pangram rules first (R-his-kept-words-teach-pangram); his words are used now wherever the editor knows them.
- **Record:** 2026-11-28, audit card C15, to revise, written as his note says. Then 2026-11-28 18:52 UTC, his answer on when to start: after the bad trips post is finished.

#### R-humor-lesson | A lesson on writing more human jokes
- **Rule:** Joel and the editor do a lesson on making jokes that sound human, in the author's voice.
- **Why:** Joel, 2026-11-28: "i also wanted to help you make more human jokes, we never did that lesson, we should do that (of course trying to copy author's voice)"
- **Checked by:** Joel.
- **Stages:** humanize, record
- **Links:** goes with R-human-tell-attempts; goes with R-his-jokes-stay
- **Replaces:** audit card C29 (his note)
- **Status:** to build
- **Record:** 2026-11-28, audit card C29, approved, with his note (quoted above).

#### R-his-jokes-stay | His jokes stay unless he cuts them
- **Rule:** A joke of Joel's stays unless he cuts it. A line that only explains his joke, or only comments on the text, is offered to him as a cut on his page.
- **Why:** Joel, 2026-11-03: "that's the joke yeah you forgot."
- **Checked by:** judgment; the keep-as-is list.
- **Stages:** sense, humanize, show
- **Links:** goes with R-keep-as-is-list; goes with R-humor-lesson
- **Replaces:** audit card C29; "goes even when it's his joke" in CLARITY-READ.md
- **Status:** active
- **Record:** 2026-11-28, audit card C29, approved.

#### R-no-invented-life | Nothing is invented about his life, and no opinion is written as his
- **Rule:** In his voice, only life facts he has stated are used, and general advice is never told as his story. An opinion is never written as his unless he gave it; a joke or a human tell the editor writes in his voice is an attempt he approves (R-human-tell-attempts). A particular (a number, a place, a person, an exact detail) goes in only when the article or Joel supplies it. Where the reader needs one that isn't there, he is asked; he is never asked for one only to get past Pangram (R-no-lived-experience-needed).
- **Why:** Joel, saved preference: "don't confabulate things about my life" Joel (old gate, no date recorded): "debug that, stoop confabulating my life story. i didn't say that. it was general advice as per the guide."
- **Checked by:** judgment.
- **Stages:** humanize
- **Links:** goes with R-human-tell-attempts; goes with R-hacks-last; goes with R-no-lived-experience-needed
- **Replaces:** audit card C28; his saved preferences; gate E207; "give an example a number, a place or an oddly exact detail" in FIXING-AN-ARTICLE.md; "Name the person and the moment" and the fixed order of moves in the old gate
- **Status:** active
- **Record:** 2026-11-28, audit card C28, approved. The card's "Never write an opinion or a joke as yours" is kept for opinions; a joke in his voice goes to him as an attempt, after his notes on C15 and C29.

#### R-break-manual-march | A manual-like march is broken by making each point read well
- **Rule:** A stretch that marches like a manual is broken up by making each point read well, keeping every point; that also reads closer to the style he wants. A question or an exclamation goes in where the thought has one, never as a first move because such things have read Human.
- **Also:** a block that reads like a condensed instruction manual (label lines, rules in a row, conditions packed in, an instruction said twice) is the AI tell even when each line reads clear: read it for whether it reads well, not only whether each point is clear, then take out what doesn't belong there, merge what belongs together, write it out as explanation, and cut the redundant instructions. Joel, 2026-12-07, on Scenario A and the agmatine paragraph after eight and six versions of mine read AI 100%: "it really didn't read well so i'm surprised you couldn't tell that" and "the ai tells are that it looks like a condensed instruction manual and has lots of lists and some redundancy" (ways 50 and 51; regression cases neuro-scenario-a-manual-20261207, neuro-agmatine-manual-20261207).
- **Also:** In the order the reader uses it, in plain words (lesson neuro-2026-12-08a; Joel, 2026-12-08 00:52 UTC, on my Weeks 1–2 lines: "your organization was wrong, you had unnecessary detailed listicle, and some lack of clarity. i think you should have been able to fix all that."). A rule about something comes after the line that introduces it, and steps go in the order the reader takes them (his Scenario C made the add-ons Step 1, said against the stimulant people reach for instead); a list whose items only stand for a kind of thing becomes the kind ("any of the other suggestions"); a label the reader must act on is said as what it means about them; a long instruction sentence becomes short ones, each with its reason where the reader needs it. Plain, literal words with the subject named read Human High where my reasons as ", since ..." tails and figures of speech read AI (neuro x1207g). Blind writers given these lessons still read AI 0 of 6 (x1207h): they wrote orders ("Take ...", "Stop taking ...", "Do not ..."), where his lines talk the reader through it as advice, with the reason in it ("that's a sign you're probably ...", "It needs choline and DHA/EPA to work, so supplement those", "Keep in mind that ...", "On the other hand, if ..."); that is the next lesson to test. Given it (lessons v4, x1208b), they read AI 0 of 6 again: they turned each order into "you can ..." or "it's worth ..." and kept every list, since a writer who sees only the block can't tell what the rest of the article already says, which is what his cuts rest on; a blind test of a cut gives the writer the sections the block points to. His fixes: his_fixes_brief ways 54 to 56; regression cases neuro-w12-listicle-20261208, neuro-w37-ps-ump-20261208, neuro-scenario-c-order-20261208.
- **Why:** Joel (old gate, no date recorded): "i had to do a lot of work breaking up the therapy manual style which pangram hates, but the point is, it also reads closer to the style I want anyway"
- **Checked by:** judgment.
- **Stages:** humanize
- **Links:** builds on R-reads-well-first; goes with R-human-tell-attempts
- **Replaces:** audit card OLD-GATE (cluster C33); "the first drafts use the moves that have read Human" and "Give a paragraph a clear break" in the old gate
- **Status:** active
- **Record:** 2026-11-28, audit card OLD-GATE, approved.

### 1.7 Headings and contents

Headings and the table of contents, read the way a reader scans them.

#### R-headings-answer-reader | A heading names what the reader is looking for
- **Rule:** A heading names the question, objection or curiosity its section answers for the reader scanning the contents; it is not a summary of the section. All headings follow one capitalization rule, title case.
- **Why:** Joel, saved preference: "we are thinking like the reader [...] wondering what question or objection or curiosity we are answering for them" and "Earning Trust, Day to Day should be title case... i mean, there should be a rule that the headings follow"
- **Checked by:** judgment; the heading-case tool warns.
- **Stages:** sense
- **Links:** goes with R-no-twin-headings
- **Replaces:** his saved preferences; the headings brief
- **Status:** active
- **Record:** his saved preference.

#### R-no-twin-headings | No two headings say the same thing, and twins are a sign to look at their sections
- **Rule:** No two headings in an article say or ask the same thing, ideally, wherever they sit; there may be exceptions. Two that do are a sign to read the prose of both sections: they may need merging, or one may be cut back and point to the other (R-link-not-repeat). Sameness is judged on meaning by a reader; a shared word only suggests pairs to look at.
- **Why:** Joel, 2026-11-21: "why would you put 2 serotonin syndrome headings in a row" Joel, 2026-11-28: "re: headings, really no two headings should say the same thing, ideally. there might be exceptions but in general i mean. that's also an indicator to check the prose in those sections to see if the sections should be merged or one should be reduced and point to the other or something like that."
- **Checked by:** the contents check lists candidates; a reader decides.
- **Stages:** sense
- **Links:** builds on R-headings-answer-reader; goes with R-link-not-repeat; goes with R-cut-repeats
- **Replaces:** audit card C25; the shared-word gate in the contents check; lesson bad-trips-2026-11-21 (headings)
- **Status:** active
- **Record:** 2026-11-28, audit card C25, approved; widened from "in a row" to the whole article by his message of 15:23 UTC.

#### R-contents-order | Sort the contents with his reasons, and show him the whole order once
- **Rule:** To reorder an article, first read the contents alone, then the guide and his answers for what each part holds. Ask him, in one message before sorting, only what those leave open. Sort with his heuristics and put the whole proposed order to him once, with a reason for each move and a pick. A section that moves gets its own Pangram check. Fresh readers are tested on the contents ("where would you look first?") only when he asks. The rule holds inside a section too: where a section says what to do in two places, or its instructions sit below their explanation, the first question is the order, and the whole section goes to him once in the order the reader acts, before any cut is proposed.
- **Why:** Joel, 2026-11-20: "i want to save those instructions in joel-articles repo so that next time you can do most of the work for me ... if unsure why i picked something you can ask me" Joel, 2026-11-21: "send me any qeustions that you can't find answered in the article" Joel, 2026-12-07 18:46 local, on "My Brain Feels Damaged", whose steps sat at the bottom under the checks and the evidence: "why is everything so disorganized?"
- **Checked by:** judgment; Joel's answer on the proposed order.
- **Stages:** start, sense, show
- **Links:** goes with R-ask-when-needed; goes with R-anchor-links
- **Replaces:** audit card C16; the contents-order brief ("move by move", "ask him ... what each role and part holds", "needs no check"); gate E197; FIXING-AN-ARTICLE.md section 3 item 8
- **Status:** active
- **Record:** 2026-11-28, audit card C16, approved; then 2026-11-28, his answers on the open questions (15:23 UTC): approved (reader tests only when he asks).

#### R-text-under-link-heading | Text under a link heading gets a heading of its own in a contents proposal
- **Rule:** In a contents run, read what sits under each heading that is a link. Where text does, the proposal gives that text a heading of its own, keeps the link as a heading above it or as a plain line, and the readers test it. On his picks page the new heading is a row of its own (or, while the page can't show a new row, a question with the outline shown), never a choice in the link heading's row: every choice in a row is a name for that same heading.
- **Why:** Joel, 2026-11-28, typed into the card-game heading's own-words box: "why would you propose \"who this guide is for\" when it's the couple's card game link?"
- **Checked by:** the readers' test of the contents; judgment on the page.
- **Stages:** sense, show
- **Links:** builds on R-headings-answer-reader; goes with R-contents-order
- **Replaces:** lessons romance-2026-11-28a and c
- **Status:** active
- **Record:** 2026-11-28, lesson romance-2026-11-28a: the romance lane's own lesson from its readers (0 of 10 found the opening under the card-game link heading; 12 of 12 with a heading of its own), not from his words; his were "fix the ToC". One post so far. Then lesson romance-2026-11-28c, from his answer of 18:04 UTC: the page had offered the new heading as a choice in the link's row, which read as renaming his link.

#### R-heading-known-phrase | Where readers find a heading vague or jargon, name the missing piece with a phrase they know
- **Rule:** Where a reader marks a heading as jargon or as not saying what's under it, and the mark holds up when judged (a lead, R-flags-are-leads), the proposal offers a phrase readers already know that names the missing piece (an idiom, a stage people name, the section's own claim), in his playful register, beside his own coinage on the picks page; his coinage stays in his text, and stays the pick where it fits.
- **Why:** Joel, 2026-11-28 19:21 UTC, asked whether that was why he picked the known phrases (Rose-Colored Glasses, Begin at Puppy Love and the others) over his coinages and the flat names: "yes that was my reason"
- **Checked by:** judgment; the next contents run compares a namer's picks with his.
- **Stages:** sense, show
- **Links:** builds on R-headings-answer-reader; goes with R-text-under-link-heading; goes with R-flags-are-leads
- **Replaces:** lesson romance-2026-11-28d
- **Status:** active
- **Record:** 2026-11-28, lesson romance-2026-11-28d, confirmed by Joel at 19:21 UTC ("yes that was my reason"). It began as the romance lane's reading of his heading picks (saved 18:04 UTC), when he had given no reasons. Where readers had flagged a heading, he chose "Rose-Colored Glasses" over his "Anti-PTSD", "Twin Flames Demystified" over "De-ontologizing", "Begin at Puppy Love" over "The Missing Middle", "The Pre-Nut Clarity Window", "Confer With Friends First", "Fantasy Requires Safety" and "Settling for Monk Mode" over the proposal's flat names. Not yet tested. The rules check had flagged that his reason wasn't known (medium), so he was asked; he said it was.

#### R-anchor-links | Links to sections are catalogued and fixed when a heading changes
- **Rule:** Every link to a section of an article is catalogued, so a heading change fixes its links with no effort. A mention of a section links to it.
- **Why:** Joel, saved preference: "every time a heading changes, we have to fix the anchor links. make sure that's part of the protocol in joel-articles. so the anchor links should all be catalogued so this is automatic and easy."
- **Also:** The catalogue is brought in step with the article in every turn that changes a heading or a section link, and so is anything built from it (a router table, a contents list). Checking the article's own headings is not that check: the bad trips lane ran `section_links.py check` each turn, and its catalogue, last brought in step on 2026-11-27, lacked two new headings and 23 of the guide's links when his heading "Alone at 3 in the morning" replaced "Alone at 3 a.m.", and the triage router's row still pointed at the old anchor (lesson bad-trips-2026-12-07q).
- **Checked by:** `python3 tools/humanization/section_links.py links CATALOG --article ARTICLE.md` (every catalogued link lands, the article carries each, none uncatalogued); in the bad trips lane `python3 articles/bad-trips/tools/sync_section_links.py --check`, which also brings the triage router's rows in step.
- **Stages:** sense, record
- **Links:** goes with R-link-not-repeat
- **Replaces:** his saved preferences (first half); lesson toc-2026-11-23
- **Status:** active
- **Record:** his saved preference.

#### R-toc-hint | A long Substack post says at the top where its contents menu is
- **Rule:** A long post on Substack, one with enough headings that Substack gives it a contents menu, has a bold line at the top, under any link that opens the post, telling readers to mouse over to the left to see the Table of Contents menu. His line on the bad trips guide is the model: "Mouse over to the left of this guide to see the Table of Contents menu.", with "article" or "guide" to fit the post. A lane adds it the next time it updates a long post of his that lacks it, and puts it in a new long post before it goes out; the post's source file in Git gets it too, so a whole-post update keeps it.
- **Why:** Joel, 2026-12-09 15:58 local, after adding it to the bad trips guide himself: "i updated the guide with a hint at the top to mouse over to the left to see toc menu. we should add that to any long article bc people don't generally know about that on substack, it's hard to see unless youmouse over"
- **Checked by:** judgment; the lane reads the top of the live post before it updates it.
- **Stages:** show
- **Links:** goes with R-anchor-links
- **Replaces:** nothing
- **Status:** active
- **Record:** 2026-12-09, bad trips lane, turn 132: his line read back from the live post and put in the guide's source (`articles/bad-trips/humanize/h91-20261201/apply_h132.py`).

### 1.8 How his fixes differ from my drafts

The ways Joel's fixes read differently from the drafts he fixed, and how the editor uses them.

<!-- include: his_fixes_ways -->

#### R-read-against-his-fixes | The editor reads its own text against his fixes
- **Rule:** Before any check, the editor itself reads its text against his fixes: the ones in this article and any in the repository that could help in this context. A fresh reader before a text's first check is a help whose marks are each judged; it is not a gate rerun on every version. Any such reader runs on the lead's own model. A reading quiz without Pangram is offered only when the editor thinks it would help more than trying first through Pangram. On trial from 5 December for the next six cards in the neuro de-armoring lane (lesson neuro-2026-12-05a): the reader is taught with his fixes in full, each as my draft, his comment and his version, never with his complaints written as rules, and a version it fails goes to him only with what it flagged named on the card. In the test that started the trial, readers given his five recurring complaints in his own words told his accepted versions from my sent-back ones 11 times in 32, worse than chance, and readers taught with eight of his fixes did it 26 times in 32 on the other eight. He chose the six-card trial on 5 December, 02:40 UTC (question 74, answer a); he decides after them whether it stays.
- **Why:** Joel, 2026-11-12: "have you systematically looked at all of the fixes i've shown you and what are the idfferences in how you write vs how i fix?" Joel, 2026-12-05: "it seems like i keep teaching lessons and they often aren't applied. is this sort of hopeless?" Joel, 2026-11-28: "and not just against my own fixes in that article of course but any fixes in the repo that could be useful for that context" and "and quizzes are only offered if you think they would be more helpful than trying first thru pangram"
- **Checked by:** judgment.
- **Stages:** sense, humanize, show
- **Links:** goes with R-fixes-searchable; goes with R-lesson-reason-not-feature; comes before R-reads-well-first
- **Replaces:** audit card C17; gates bad-trips-2026-11-12g, E294; "every sentence it marks is changed first" in AGENTS.md; "The fresh reads ... run again on each new version" in SKILL.md; lesson bad-trips-2026-11-21f
- **Status:** active
- **Record:** 2026-11-28, audit card C17, to revise, written as his note says.

#### R-fixes-searchable | His fixes are easy to search for the ones that could help
- **Rule:** His before-and-afters are kept in an index, one line each, saying what the passage lacked (from the ways his fixes differ from the editor's drafts) and what he did. Before the editor rewrites a passage, a reader picks from the index the fixes closest to it by meaning, and the editor reads those in full. A graph only if the index isn't enough.
- **Why:** Joel, 2026-11-28: "we should also try to make some kind of graph for the fixes so that it's easy to find which fixes might be most helpful, although maybe graph is the wrong approach, i'm not sure how to make the fixes searchable exactly."
- **Checked by:** nothing yet.
- **Stages:** humanize, record
- **Links:** goes with R-read-against-his-fixes; goes with R-mimic-pangram
- **Replaces:** audit card C17 (his note)
- **Status:** to build (the way he approved)
- **Record:** 2026-11-28, audit card C17, to revise, written as his note says; then 2026-11-28, his answers on the open questions (15:23 UTC): approved (the index).

## 2 His words and meaning

Rules that keep what Joel wrote, decided and meant.

### 2.1 Whose words

Which words are Joel's to keep and which are the editor's to fix.

#### R-model-text-is-mine | A model's text is the editor's to fix, even after he humanized it
- **Rule:** In an article a model drafted, the words are the model's unless they were his before the humanizing began. In wording he humanized himself, what he decided stays; the editor fixes the rest of that wording itself, tested, and it goes in like any tested change (R-tested-change-goes-in). He is asked only where the editor is unsure the fix still says what he was saying, or where a fix may only have made AI slop pass Pangram: passing that way is a sign the passage lacks the author's voice (R-slop-that-passed). It is never handed back to him as his words to fix.
- **Why:** Joel, 2026-11-06: "'my words' for an AI article, are not my words, unless those were human before we started humanizing ... otherwise it's AI words that i humanized" and "your job is to do the fixing, that's the whole point here" Joel, 2026-11-28: "right you only need to ask me if you're unsure if it still says what i was saying, OR if you think you might have just "fixed" some ai slop so it passes pangram, but it's an indicator that it lacks the author's voice."
- **Also:** Where a model's paragraph was drafted from a note of his, and a sentence of it reads below High, his own words for that sentence are the first thing to try: read the note again before writing anything new. In the bad trips guide's CBD isolate section, a paragraph drafted from his note ended "... and I haven't worked out what decides which. The same person can get it one way in one session and the other way the next, so deep in an iboga trip CBD is a gamble." and its last sentence read Low at the end of its section (https://www.pangram.com/history/766d91e4-e55c-42bf-bb79-142262b03027). His note had said "hard to understand how it affects each person differently each time". With "It's hard to understand how it affects each person differently each time." in place of the model's two clauses and its closing aphorism, the paragraph reads High by itself (https://www.pangram.com/history/3dfa7355-4893-4765-8716-6ea41ad5fb94) and the section High 423 in one window (https://www.pangram.com/history/e453fb98-2607-4c61-be78-2818e1a1898d); lesson bad-trips-2026-12-08c.
- **Checked by:** judgment.
- **Stages:** humanize, show
- **Links:** goes with R-his-own-text-stays; goes with R-stuck-paragraph; goes with R-tested-change-goes-in; goes with R-slop-that-passed
- **Replaces:** audit cards C12, C26; gate E373; "words from his published text count as his even where an AI tool drafted them" in AGENTS.md and SKILL.md
- **Status:** active
- **Record:** 2026-11-28, audit card C12, approved; then 2026-11-28, his answers on the open questions (15:23 UTC): approved (a fix goes in and is reported), with his note.

#### R-his-own-text-stays | What he wrote himself stays, with obvious slips fixed
- **Rule:** Text Joel wrote himself stays. An obvious slip (a typo, a doubled word, a missing word) is fixed without asking; a word he invented is kept.
- **Why:** Joel, saved preference: "no need to ask me for obvious corrections" and "yes i know i invented a word, that's cool you can invent words for informal pieces like this if they sound right"
- **Checked by:** judgment.
- **Stages:** sense, humanize
- **Links:** goes with R-model-text-is-mine; goes with R-keep-as-is-list
- **Replaces:** audit card C12; his saved preferences; "goes to him with the smallest fix" in the old gate
- **Status:** active
- **Record:** 2026-11-28, audit card C12, approved.

#### R-keep-as-is-list | A lasting list of what he said stays as it is
- **Rule:** What Joel says stays as it is in an article (a joke, a chosen word, a cut he meant) goes on that article's keep-as-is list the turn he says it, and every pass reads the list before flagging anything. Only what he said goes on it; the editor's own guesses are notes that block nothing. A kept line readers can't follow is raised with him.
- **Why:** Joel, 2026-11-03: "i guess you need to somehow keep track of the jokes in an article more durably, add that as one of the rules in the repo, how to durably keep track of stuff you'd otherwise flag in an article"
- **Checked by:** the marking page blocks a card that changes kept words.
- **Stages:** start, show, record
- **Links:** goes with R-his-jokes-stay; goes with R-his-own-text-stays
- **Replaces:** audit card C12; gate E340; "my reading, not asked" entries; "never with a change" in lesson bad-trips-2026-11-25o; his saved preferences
- **Status:** active
- **Record:** 2026-11-28, audit card C12, approved.

### 2.2 Keep the meaning

The editor may change words; it may not change what he means.

#### R-never-cut-important | Never cut something important, or keep something unclear, to pass Pangram
- **Rule:** Nothing important is removed, and no version a reader can't follow is kept, to get a passage past Pangram. When the clear, faithful version reads AI, it stays, and the next try has to be clear, faithful and Human; the version a reader can't follow is never the fallback, nor the alternative offered to him. When no faithful version will pass, Joel gets the best faithful one and shows how to fix it.
- **Why:** Joel, saved preference: "from now on, never take out something important in order to pass pangram. give your best *faithful* version to me, i'll show you exactly how to fix it without doing that" Joel, 2026-10-29: "we never publish nonsense because it passes pangram. we come back and we try again if clarity loses on pangram." Joel, 2026-10-28: "the guide itself is now too incomprehensible, we went wrong somewhere"
- **Checked by:** judgment; the once-per-pass compare with his text (R-check-rewrite-once).
- **Stages:** sense, humanize, check
- **Links:** goes with R-stuck-paragraph; goes with R-check-rewrite-once; goes with R-hacks-last
- **Replaces:** his saved preferences; audit cards C22, C27; the old gate's loss rules; gates E284, E285, E291; AGENTS.md "Detector results are evidence, not editorial authority"
- **Status:** active
- **Record:** his saved preference; gates E284, E285 and E291 kept as they were. The rule against cutting and the rule against unclear versions made one on 2026-11-28 (his note on C07: "in general merge any rules that could be merged").

#### R-keep-what-he-meant | Keep the meaning, scope and condition he gave, not every word
- **Rule:** For each point of his, check that its sentence keeps the meaning, scope and condition he gave. Something relevant he said stays with his point, or has a reason to go, or he is asked when it's unclear whether it is relevant. A missing word is a lead to judge; it is not a failure in itself and is not put back by force.
- **Why:** Joel, 2026-11-27: "it's not that every word of my answer has to reach the sentence that says my point, but clearly if i'm saying something which is relevant and then you're removing that, you'd need to have a reason for removing it. if you're unsure, you'd ask." and "you forgot the most important part, sensitive skin... that's why i said under the armpits"
- **Checked by:** judgment; the tool only checks that a recorded drop has a reason.
- **Stages:** sense, humanize, record
- **Links:** goes with R-concept-word-stays; goes with R-fit-his-chat-words
- **Replaces:** audit cards S2, C10; "every word of four letters or more"; "A lost key word is restored, not outvoted"; gate E358; lessons bad-trips-2026-11-27k and m
- **Status:** active
- **Record:** 2026-11-28, audit cards S2 and C10, approved.

#### R-claims-stay | Humanizing keeps every claim at his strength; a claim in doubt goes on a card, never into vaguer words
- **Rule:** A humanizing or editing pass keeps each of his claims at the strength and scope he wrote it. It doesn't turn a claim into a possibility ("under some circumstances", "might", "I imagine"), drop it, or swap it for a sentence that says less. Where a claim may not hold up, the text keeps it and a card asks him, quoting his exact wording, with the question and a recommendation (a correction with its source, a cut, or keeping it). A figure, name or date a source shows is wrong may be corrected exactly, with the source, and the correction goes on a card. A claim he makes as his teaching or about the practices in his own text (that several practices in the manual use memory reconsolidation) isn't treated as a research finding that has to be proved.
- **Why:** Joel, 2026-12-18 22:35 UTC, on card M5: "p22 right now feels like it's basically saying nothing. we should have a rule to make sure that doesn't happen again, it's the exact conversion of real meaning into "ai slop" that i'm trying to prevent. if the claims don't hold up, don't just replace claims with slop, mark it for review with questions and or recommendations about how to fix it or cut it if need be." and "we didn't make any claims that needed to be researched at all. didn't say that we have proof that reconsolidation can be measured while it's happening. so just humanize without changing claims." On card M9: "we can't remove the basic claims here, no that'sridiculous, why would the rules allow that? that's how ai slop is generated."
- **Example:** Hearthwork group manual, Session 4. July: "Several practices in this manual use this mechanism whether or not they name it." The humanized version made reconsolidation something that happens "under some circumstances", left that sentence out, and ended on a question nobody had asked: "How would you know just from seeing somebody shake whether any of that was going on?"
- **Checked by:** the once-per-pass compare with his text (R-check-rewrite-once), which now reads each claim for its strength as well as its presence; every brief to another writer quotes this rule.
- **Stages:** sense, humanize, show
- **Links:** narrows R-smaller-points-may-change; goes with R-keep-what-he-meant; goes with R-never-cut-important; goes with R-claims-match-sources; goes with R-card-shows-before
- **Replaces:** nothing
- **Status:** active
- **Record:** 2026-12-18, his answers to the group manual pages G1–G6 (articles/hearthwork/manuals/review/ANSWERS-20261218-2235.md), lesson hearthwork-2026-12-18b.

#### R-no-added-rebuttal | No added hedge or rebuttal that undercuts his point
- **Rule:** A rewrite doesn't add a sentence or clause that argues against his point or implies nothing can be known ("Those figures alone won't tell you ...", "How would you know ...?"). The reader can tell a reported figure from a claim beyond it. A limit he wrote himself stays; a limit a reviewer thinks is missing goes on a card.
- **Why:** Joel, 2026-12-18 22:35 UTC, on card M8: "i don't like how AI keeps rebutting my points as if nothing can be known at all, this needs a rule to block it." and "the reader can already understand we are not claiming anything aside from the facts that are known."
- **Example:** Hearthwork group manual, Session 9: "In 2009 when the schools adopted Restorative Circles there was one such arrest, a drop the report puts at 98%. Those figures alone won't tell you how much of that change was due to the circles or what you can expect in your group." He cut everything after "one such arrest".
- **Checked by:** judgment; the once-per-pass compare with his text, reading for sentences his text doesn't have that weaken a point; every brief to another writer quotes this rule.
- **Stages:** sense, humanize
- **Links:** goes with R-claims-stay; goes with R-nothing-from-nowhere
- **Replaces:** nothing
- **Status:** active
- **Record:** 2026-12-18, his answer on card M8, lesson hearthwork-2026-12-18b.

#### R-nothing-from-nowhere | A sentence with no lead-in and no source in his text is cut or shown to him
- **Rule:** Read every passage of a rewrite for sentences that come out of nowhere: a point nothing leads into and his text doesn't make. Trace each to his source. If it isn't there, cut it; if it might carry something he'd want, show it to him with his original beside it.
- **Why:** Joel, 2026-12-18 22:35 UTC, on card M9: "i don't understand where this came from " There's quite a difference between your deciding you don't want to tell me and my deciding I don't want to hear it." is that in the original guide? it sounds like some tangent ai slop again." and "make sure we read everything to check for when stuff just seems to come out of nowhere that's a sure ai slop sign."
- **Example:** that sentence, in the Hearthwork group manual's Session 9, isn't in the July manual; neither is the paragraph after it, which asked who keeps the peace in your circle.
- **Checked by:** judgment; the once-per-pass compare with his text; every brief to another writer quotes this rule.
- **Stages:** sense, humanize, check
- **Links:** goes with R-no-added-rebuttal; goes with R-check-rewrite-once
- **Replaces:** nothing
- **Status:** active
- **Record:** 2026-12-18, his answer on card M9, lesson hearthwork-2026-12-18b.

#### R-concept-word-stays | A word that names a concept isn't swapped for a different concept
- **Rule:** A concept word stays where another word would name a different concept. In his inner child writing, "protector" and "guard" are different terms. When he says to "smell" a remedy he means smell it, and the text must not let a reader think of snorting.
- **Why:** Joel, 2026-10-12: "we can't replace "dyads" with "romance" that's not the same concept" Joel, saved preference: "make sure we are not using "protector" to mean "guard"" and "NOT SNORTING IT, ppl keep thinking i mean snorting when i say smell"
- **Example:** before "romance" / after "dyads"
- **Checked by:** judgment.
- **Stages:** sense, humanize
- **Links:** builds on R-keep-what-he-meant
- **Replaces:** audit card C10; his saved preferences; gate E274 (protector and guard)
- **Status:** active
- **Record:** 2026-11-28, audit card C10, approved.

#### R-change-what-he-named | A content answer changes what he named
- **Rule:** When Joel answers on content, change what he named. Where his answer plainly contradicts another line of the same article, fix that too and tell him; but a change that adds or drops a drug, a caution, a dose or a source, or that changes an explanation he approved, is shown to him first. His answer is recorded for its article unless he says it is wider.
- **Why:** Joel, 2026-11-26: "i don't want to say never take 5-HTP with shrooms, that's up to them, and i don't think it shoul dbe a problem in this microdose protocol either"
- **Checked by:** judgment.
- **Stages:** sense, show, record
- **Links:** goes with R-approved-goes-in; goes with R-ask-when-needed
- **Replaces:** audit card C09; lessons neuro-2026-11-26 (cautions), neuro-2026-11-27 (everyday word), bad-trips-2026-11-23 (brand)
- **Status:** active
- **Record:** 2026-11-28, audit card C09, approved.

#### R-smaller-points-may-change | A smaller point may change if that helps the reader; the larger argument is his
- **Rule:** A supporting point that doesn't hold up or doesn't help the reader may be changed, after checking it against a source, and the change is explained to him. The larger argument is changed only by asking him.
- **Why:** Joel, 2026-11-04: "you are always totally free to change up what is being said if you can make it more helpful and clear ... obviously you wouldn't want to change the larger argument without asking, and if you do change the smaller points you'd explain to the author why"
- **Checked by:** judgment.
- **Stages:** sense, show
- **Also:** a point that doesn't hold up is changed only by an exact correction with its source, or it goes on a card; it is never made vaguer or hedged (R-claims-stay, 2026-12-18).
- **Links:** goes with R-claims-match-sources; goes with R-ask-when-needed; narrowed by R-claims-stay
- **Replaces:** gates E344, E348; AGENTS.md "A supporting point that doesn't hold up"
- **Status:** active
- **Record:** unchanged.

#### R-check-rewrite-once | A rewrite of his sentences is compared with his text once per pass
- **Rule:** After a pass that rewrites his sentences (a humanizing pass, a reader's edit), a fresh reader reads the result beside his text once, sentence by sentence, at a size that fits the change, for every place it now reads worse: garbled, unclear, a point or a step lost, vaguer. Each such place is fixed or goes to him. The old per-edit ledgers, the fixed three writing rounds and the audit offers don't block work.
- **Why:** Joel, 2026-10-28: "the AI guide was making more sense by far" Joel, saved preference: "the point of this was that you would learn to do this better and quicker but it seems like it's getting slower"
- **Checked by:** a fresh reader, once per pass; the compare tool.
- **Stages:** humanize, check
- **Links:** builds on R-never-cut-important; goes with R-quicker-not-slower
- **Replaces:** audit card C27; AGENTS.md "After any rewrite of his sentences ... a fresh reader reads it beside his own text"; the compare read in FIXING-AN-ARTICLE.md section 5; the preservation gate, the architecture gate, the delivery gate, the cold-audit gate, the supervised-writing file's three iterations, the reader-question audit offers
- **Status:** active
- **Record:** 2026-11-28, audit card C27, approved, with his note: "some of this can be mergeed". The compare that two other rules each asked for is this one check. Then 2026-11-28, his answers on the open questions (15:23 UTC): approved, none of the old gates.

### 2.3 His changes and corrections

What the editor does when Joel changes or corrects something.

#### R-learn-from-his-changes | When he shows a change, fix the process that missed it
- **Rule:** When Joel shows a change and the editor agrees with it, the editor works out what the passage lacked (a named thing, the reason, the exact word) and fixes its own process so it could have made the change itself, apart from knowledge only he has. Where an edit of his is mixed, a fact only he has beside wording the editor could have fixed, the wording fix is learned from too (R-slop-that-passed).
- **Why:** Joel, saved preference: "it's a rule i hope that when i show you changes (and you agree) you need to fix yourself so you could have figured it out yourself (minus info you couldn't have, like my own experience)" Joel, 2026-11-03: "i'd like you to learn as much as possible from my edits and reorgs to see all the things you could have done yourself"
- **Checked by:** judgment; the lesson's test on his paragraphs.
- **Stages:** record
- **Links:** comes before R-lesson-tested; goes with R-lesson-reason-not-feature
- **Replaces:** his saved preferences; audit card C28
- **Status:** active
- **Record:** his saved preference.

#### R-his-kept-words-teach-pangram | When he keeps the editor's words, he is teaching Pangram, not his voice
- **Rule:** When Joel keeps the editor's words in a fix, that shows those words can pass Pangram; it doesn't show they match his voice. For now his fixes train the editor on what Pangram reads; using his words and idiosyncrasies would be better, and he sees that as the next training step, after the more important Pangram rules are down, since word choice can carry a passage past Pangram and hide a general rule it breaks. Where he has put his own words in and it is unclear which change moved the reading, and a lesson would rest on it, minimal pairs (one change per check) show what did what.
- **Why:** Joel, 2026-11-28: "regarding word choice, i notice i'm often trying to keep your words to show you that your words also can pass pangram, but that doesn't mean your word choice is matching my voice. so i'm training yoo to understand pangram at this point more than training you to write like me, so keep that in mind. if you used my words and idiosyncracies that would be better, but i'm thinking that is the next training step after we get the more important pangram rules down. because it's easy to overlook the general pangram rules otherwise as it might pass things just based on the word choice sometimes. sometimes i might be putting my words in rather than training you, in which case you might want to run some mimimal pairs to understand what did what."
- **Checked by:** judgment; minimal pairs in Pangram where a lesson rests on which of his changes moved the reading.
- **Stages:** humanize, record
- **Links:** goes with R-learn-from-his-changes; goes with R-lesson-reason-not-feature; comes before R-human-tell-attempts; comes before R-lesson-tested
- **Status:** active
- **Record:** 2026-11-28, his message of 15:23 UTC.

#### R-slop-that-passed | His edits of text that passed Pangram are kept and learned from
- **Rule:** Whenever Joel edits a section because it doesn't get his points across, the edit is recorded with the version he fixed and how it read in Pangram (docs/slop-that-passed/), and the editor works out, in specific terms, what that version lacked or did: his point missing, a description where the reader needed what to do, abstract or empty words, a tidy closer, a hedge that dilutes the point, a vague pointer, a passage there only to tick boxes or handle edge cases as a formality, with no character (his gray area), and so on. Each reason is the editor's reading until he confirms it. His edits of text that read High before this record began are found by comparing his versions (on the marking pages, in the masters, in his published posts) with the versions the Pangram records hold as read High. Text that reads Human High can still be AI slop; from these records the editor learns to see it before he does. An edit is put down to "what only he could add" only for the fact or story itself; whatever else the edit fixed is recorded as a fault the editor could have seen.
- **Why:** Joel, 2026-11-28: "i also want you to keep track of whenever i edit a section because it doesn't get my points across, try to develop some understanding of which sections might be ai slop even if they pass pangram high conf. you surely already have many of my edits like this saved but probably you haven't been using them if they didn't directly help with pangram, you prob just tagged them as "only author could do this" but should have tagged as "pangram passed ai slop" or whatever else you can figure out more specifically about why i might have edited it."
- **Checked by:** a fresh reader tags each edit; Joel confirms or corrects the reasons.
- **Stages:** sense, record
- **Links:** builds on R-learn-from-his-changes; goes with R-read-against-his-fixes; goes with R-fixes-searchable; goes with R-model-text-is-mine
- **Replaces:** the "only he could have known" tag in the old gate and the lessons (re-tagged 2026-11-28)
- **Status:** active
- **Record:** 2026-11-28, his note on the open questions (15:23 UTC); the record starts with his edit of the romance guide's "Things get tricky fast" and the re-tag of 27 places. Then 2026-11-28 18:52 UTC: he confirmed the reading of his romance rewrite ("your reading of romance rewrite is right"); he named a gray area, prose that "lacks character, it's in there to tick some boxes, handle edge cases, etc as a formality almost" (the inner child guide has a lot of it), now a kind in the record; the edits he made to text that already read High are to be found by comparing his versions and published posts with the High versions in the records; and practice at making generic prose sound human, without adding lived experience, comes "at some point after you have collected enough samples (or i guess categorized the ones you have)".

#### R-approved-goes-in | What he approved or agreed to is made at once
- **Rule:** A content change Joel approved goes into the article at once; humanizing the paragraph around it follows as its own work. A cut he agreed to is made.
- **Why:** Joel (old gate, no date recorded): "it made no difference taking those exclamation phrases out for pangram"
- **Checked by:** judgment.
- **Stages:** show, record
- **Links:** goes with R-change-what-he-named; goes with R-every-window-high
- **Replaces:** audit cards C04, OLD-GATE (cluster C34); gate E343; lesson neuro-2026-11-14 ("can't go in"); the apply step's refusal of approved content
- **Status:** active
- **Record:** 2026-11-28, audit cards C04 and OLD-GATE, approved.

## 3 Passing Pangram

Rules for getting the editor's text to read Human, after it reads well.

### 3.1 Order of work

What comes first when a text has to pass.

#### R-reads-well-first | Sense first, then make it read well, then see whether Pangram agrees
- **Rule:** Fix the sense before humanizing. Before composing a repair or filling in sentence-connection notes, read the unedited natural paragraph with its neighbors as one thought. State the reader's question or purpose, what the words do in order, which exact spans tell them the same thing, and what they would lose if a span were omitted or moved. Where two sentences share a job, try saying it once in the place where the reader needs it, carrying every unique point and qualification. Rebuild the sequence from that purpose if local edits keep missing the problem. Read the revision as continuous prose and try the same omission or move test before justifying individual joins. A sentence may have a plausible purpose in isolation and still be pointless in that paragraph. Only then fill the existing R-payoff-first review; a generic assurance that the joins or repeats were checked is not a review. Write until the passage reads well, then check Pangram. On a difficult full formal explanation, draft the whole page from its source and protected wording before fine editing. The camera retest worked by letting a new reader encounter the literal page without its source or the writer's explanation and separately checking source fidelity. Weigh the exact concerns and repair the explanation itself, including the joins and practical consequences in the latter half; reread changed passages in context and keep earlier concerns until the wording resolves them. When the ordinary read has missed the same kind of problem in repeated repairs or Joel has had to correct it again, stop repeating the self-review: use a fresh reader of the original natural passage without the proposed fix, detector result, or writer's justifications when that route is available. Ask that reader for literal redundancy, order and missing-connection findings before writing. This is a change in method for a recurring failure, not an additional standing panel or a fixed number of rounds. Treat a source-only read as independent of the owner's wording, not proof of detector transfer. If it is unavailable, explicitly compare a whole-thought reconstruction with the local edit and label the review non-isolated. Once the faithful text reads well, carry out a requested Pangram check even if the forecast is uncertain; fix real reader problems first, not predictions alone. Pay particular attention where a list grew into prose. Keep the voice, the precise claim, its qualifications and every needed step. Merge model repeats where it reads better (R-cut-repeats). Leave approved wording alone. Length points to places to look, never a target. Read for sense before each try and keep a short note for the passage. No tool refuses a small change or content Joel gave for lacking that general note. The narrower R-payoff-first check is required for model prose, even small edits and new joins. Unaltered source material checked as received needs no such record. Where the reading and Pangram disagree, the reader decides (R-never-cut-important).
- **Why:** Joel, saved preference: "in general humanization should happen after the article makes sense, because otherwise we have to fix the sense and then depending how large that fix is, potentially re-humanize again" Joel, 2026-11-21: "my approach requires not even thinking about pangram at first ... once i fully make it look right, then i can chheck if pangram agrees" and "pangram can be fickle so when you're not fully fixed yet you might go back and forth on pangram results" Joel, 2026-11-04: "do we need to devise some kind of making sense protocol rather than attacking this problem case by case perhaps?"
- **Checked by:** judgment, then the Pangram check; the note of the sense read is kept with the record of Pangram checks.
- **Stages:** start, sense, humanize, check
- **Links:** builds on R-payoff-first; goes with R-connect; comes before R-hacks-last; goes with R-keep-strategy; goes with R-cut-repeats; goes with R-unpack-lists
- **Replaces:** audit cards C02, C31; gates E360, E365, E368, E369; the per-sentence receipt in MAKING-SENSE.md; "Each gap gets answered in the draft"; the receipt requirement in the ledger's predict step and on the marking page; "What reads as human to Pangram is what reads easily to his readers" in SKILL.md; his saved preferences
- **Status:** active
- **Record:** 2026-11-28, audit cards C02 and C31, approved, with his notes: C02 "something like this already exists maybe merge"; C31 "can merge with some other rules". The read for sense, sense before humanizing, and reading well before Pangram made one rule. See [the Hearthwork comparison](../docs/lessons/2026-12-16-0119-humanize.md) (humanize-2026-12-16a). 2026-12-21: [the full camera retest](../docs/lessons/2026-12-21-0453-camera-sustained-read.md) (owner-checked and verified, 448 words Human High; distinct from the failed complete-exemplar experiment).

#### R-most-ai-first | Start with the parts that read most AI
- **Rule:** Work first on the sentences and parts that read most AI, then the Low windows, then the Medium ones. Keep in mind that fixing one sentence can make another part read better to Pangram.
- **Why:** Joel, 2026-11-28: "usually it makes sense to focus on the most AI sentences first, altho also keeping in mind that fixing one sentence can make a different sentence/part look better to pangram sometimes." Joel, 2026-11-04: "low windows can easily flip to AI in different segmentations"
- **Checked by:** judgment; the record of Pangram checks lists the windows.
- **Stages:** humanize, check
- **Links:** goes with R-every-window-high; goes with R-keep-strategy
- **Replaces:** audit cards C01, C04 (his notes)
- **Status:** active
- **Record:** 2026-11-28, audit card C04, approved, with his note: "yes you start working on the parts that are most AI as i mentioned"

### 3.2 Windows and confidence

How a Pangram result is read and what counts as done.

#### R-record-confidence | Every Pangram result is recorded with each window's confidence
- **Rule:** Each window's confidence (High, Medium or Low) is recorded and shown to him ("Human (Low)", not "Human"), read from the result's details and not from the page's colours.
- **Why:** Joel, 2026-10-26: "always we should be marking down the confidence if we have it, because less than high confidence means it's likely next pangram version will mark it ai (that happened in pangram 4.1 update)"
- **Checked by:** the record of Pangram checks.
- **Stages:** check, record
- **Links:** comes before R-every-window-high; goes with R-clickable-links
- **Replaces:** gate E278; his saved preferences (first half)
- **Status:** active
- **Record:** his saved preference.

#### R-every-window-high | Every window of the editor's text is aimed at Human High
- **Rule:** A window that reads AI, or Human at Low or Medium confidence, is work to do and doesn't count as done; one such reading is enough, with no second check to confirm it. The editor keeps fixing while it is on track. A paragraph of the editor's that is still short of High when its tries are spent stays out of the article and is reported as open work with its link, never as passed; a window reading Medium that is only a heading, a word or a phrase doesn't hold it out, while one with a whole sentence does. A window of one word or one number (a list numeral like "2.", a lone "Why?") is ignored whatever it reads: it is not work to do, it holds nothing out, and a report says what it is in passing, not as a window below High. Content he approved still goes in at once (R-approved-goes-in), and its paragraph is then open work. Some pieces aren't worth fixing, because Pangram has bugs: a short "Why?" often reads Medium, and such pieces are left. A split at "Dr." may be closed by dropping the title, especially where the person was already introduced with it; that is a hack, so it comes last (R-hacks-last).
- **Why:** Joel, 2026-11-23: "actually i don't like the medium windows ... i often find the medium windows indicate other issues also" Joel (old gate, no date recorded): "if a section reads ai or human low, we don't need to check it again to verify that, we need to fix it" Joel, 2026-11-06: "some things are not worth fixing, pangram has some bugs, like "Why?" often reads as medium, etc." Joel, 2026-11-28: "unless it's just a heading or a word or phrase, but a whole sentence at least yeah that's more important to fix" Joel, 2026-12-06 20:52 local: "pangram has a bug where it treats 1 word or 1 number as a whole section, ignore that. There's no way human vs ai can be differentiated when it's one word or number, that's logically impossible."
- **Also:** A window that is a sentence of two or three words is not one of the windows to pass over: Pangram reads a very short sentence low, and joining it to the sentence beside it fixes it. A numeral or a lone word is still passed over. I reported "Medium on the quote's first two words" for "Missing hurts." and left it. Joel, 2026-12-08 13:54: "pangram doesn't like super short sentences like 2-3 words or so. fixed:", with the quote as "Missing hurts, but sending love feels good." and the section Human, High 168 in one window (https://www.pangram.com/history/2343e6fd-a389-4762-8a48-390b829f0d14). The same fix took the five quoted questions of What to Do and Say ("Music or quiet?" "Water?") from Medium and Low windows to Human, High 183 in one window (https://www.pangram.com/history/62c17224-4648-4605-9a26-5d29084f9743) as one sentence of indirect questions; with commas between them and their quotes kept they read AI 40% (https://www.pangram.com/history/b11dc9cf-5ead-4699-b4a9-0c3ba9f89f15), so joining means making one sentence (lesson bad-trips-2026-12-08j). The linter flags them (`tools/humanization/tells_lint.py`, O87; `tests/test_short_sentence.py`).
- **Also:** A window that seems to sit on a split (an initial, a short quote, a title) is no reason to pass the paragraph: fix the split the way a reader would (the name, or a pronoun once the person is known), and if the paragraph then reads worse, the split was hiding something, so look for what repeats. I suggested passing Hearthwork's B069 because its Medium window was the two words after "H."; with "her" it read Medium whole. Joel, 2026-12-17 04:04 UTC: "GPT was right to change H. to her but that exposed the redundancy that made the whole thing medium"; his fix said "hostility against hostility, and the fight just feeds itself" once, as "hostility feeds on the hostility that tries to vanquish it" (Human High 65, https://www.pangram.com/history/f78a1274-7350-4100-ab85-1133c1352ed8; lesson hearthwork-2026-12-17a).
- **Checked by:** the record of Pangram checks; the apply gate holds out a paragraph short of High, but for a Medium window that is only a heading, a word or a phrase, and for a window of one word or one number whatever it reads (apply_gate.py, one_word); judgment on what is still open.
- **Stages:** humanize, check, show
- **Links:** builds on R-record-confidence; goes with R-budget; goes with R-approved-goes-in; goes with R-hacks-last
- **Replaces:** audit card C04; his saved preferences; the apply step's absolute refusal; "put it on the article's later list" in SKILL.md; lessons gut-2026-11-06a, neuro-2026-11-06c, romance-2026-11-23i; audit card OLD-GATE; gates E306, E324
- **Status:** active
- **Record:** 2026-11-28, audit cards C04 and OLD-GATE, approved. The card's "splits at "Dr." are left" (a bare approval) is read with his typed note on C28, which holds over it: the title may be dropped, as a hack, last. Then 2026-11-28, his answers on the open questions (15:23 UTC): approved (it stays out until High), with his note on headings, words and phrases.

#### R-no-hiding-paragraphs | A paragraph that reads AI alone isn't hidden inside a section that passes
- **Rule:** A paragraph that fails Pangram by itself doesn't count as passed because the section around it passes. Nor is a fix checked only beside text that carries it: when a sentence reads below High beside one neighbour and High beside another, its fix is checked beside the neighbour it read weak with, then in its section. Once a paragraph reads High alone, check the actual section, preserving the natural neighbouring paragraphs and order where available; keep the whole-delivery reading separate. A matched window made of unrelated excerpts is not an actual section. Where that context is missing, label the limitation rather than claiming the section passed.
- **Why:** Joel, saved preference: "i think we already have a rule that you can't hide AI paras inside other stuff to get it to pass right?" The second half, where a fix is checked, is the editor's own reading of its record (lesson bad-trips-2026-11-28i), not his words; it adds no check, it says which neighbour the fix's check has.
- **Example:** The bad trips guide's B176 line read High beside the paragraph after it in four checks of four, whatever its wording, and below High beside the paragraph before it in three of three; a fix checked beside the first was called done and read Medium again in the section; checked after the second and in the section, the next fix read High in both, one check each so far; a later check that reads it below High reopens it (lesson bad-trips-2026-11-28i).
- **Example (2026-12-07):** The bad trips guide's "Get One Human Anchor", in my sixth wording, read Human with every window High but one Medium sentence when his "Alone at 3 in the Morning" came after it (https://www.pangram.com/history/9d330ba2-2dd5-44c9-bb28-b9c86833f93b), and AI 100% by itself, every window (https://www.pangram.com/history/3d94dfab-74df-495f-9e7e-2b391ece72bb); split, its script read AI 100% and its two paragraphs AI 81% (https://www.pangram.com/history/f86da45b-ccc3-4450-a4ea-c9e9055d2a66, https://www.pangram.com/history/023b3f86-ab6d-4251-a1be-bf795b98c4ba). His 180 words carried the reading. It went to him as not done, with both readings on the card (lesson bad-trips-2026-12-07p). His own version of the section, the next day, reads High 288 by itself (https://www.pangram.com/history/7369e921-150f-4383-a64f-d1a917a95984).
- **Example (2026-12-18):** every paragraph of Hearthwork read Human High alone, and his extension read the whole article Mostly Human, 5% AI (https://www.pangram.com/feed/a5eaa3b9-7dfc-46a9-99c8-db858dd12935). Most of the AI windows fell in a run of short paragraphs of claims about what therapy can't do, several opening on "But" or "And" and built the same way, and in the opening scene. GPT 6.3 Astra, given the windows mapped to their paragraphs, rewrote the twelve paragraphs around them in nine minutes, each Human High alone and in sections of five or six paragraphs read as his extension reads them (paragraphs only, no headings); the opening section needed its two neighbours rewritten too (articles/hearthwork/checks/RESULTS-20261210.md; lesson hearthwork-2026-12-18a).
- **Example (2026-12-19):** the other way round. Every unit of the Hearthwork group manual's forms read Human High alone, and read top to bottom the participant agreement still came out AI Detected. A round that evened the units out made it AI in every window, even on its unchanged opening (https://www.pangram.com/history/b4dfb010-d37c-4152-bd9b-43f5fa728d79), so its units went back. Giving each unit the reason the person signing has for it, from inside and from what the manual already says, made the whole read Human, 708 words in a row High (https://www.pangram.com/history/db07d833-6324-4d54-99e3-292a90a8279c); a later unit that read High 209 alone turned the end of the whole AI again and went back too. A form or template is checked as a whole after its units pass alone, and a round is kept only where the whole reads no worse (lesson hearthwork-2026-12-19a, the editor's reading of its record).
- **Example (2026-12-28):** His connection-and-clarity revision of the same subsection changed 409 detector words (303 Low/Medium) to 423 words (17 Low/Medium), both 100% Human. Much unchanged text was then High. Two other rewrites read High alone without improving a mixed neighbouring-excerpt window. [Evidence and limits](../docs/lessons/2026-12-28-2140-context.md). The section check locates context-sensitive flags; it does not establish the effect of any particular change.
- **Checked by:** the record of Pangram checks, which holds each paragraph's own check, and which neighbours each check had.
- **Stages:** check
- **Links:** goes with R-every-window-high; goes with R-stuck-paragraph
- **Replaces:** his saved preferences (first half)
- **Status:** active
- **Also (the editor's reading of its record, 2026-12-05 18:37, lesson bad-trips-2026-12-05d):** where two or more paragraphs that read AI sit together, each one's winner alone tends to fail beside the others (B408 y3, Human High 97 alone, read AI High in its section; B406, in on its own checks, read AI beside it). Such a stretch is written and checked as one piece, each paragraph also alone; the gate is unchanged.
- **Record:** his saved preference. Then 2026-11-28, turn 78: where a fix is checked (lesson bad-trips-2026-11-28i, the editor's reading of its own record).

### 3.3 Strategy

How to choose the next try when a text still reads AI.

#### R-check-block-not-section | Check the block's own last reading before rewriting it
- **Rule:** Before writing a word for a block, regenerate the article's coverage list in the turn you are working in and check that the block is on it, then grep the block's words against `OWNER-EDITS.json`. A section's reading, or a lineage's last result, says nothing about the block's current words. A block whose own last check is Human High in every window is done; a block whose words are his approved wording is not mine to rewrite whatever Pangram says about it.
- **Why:** 2026-12-02, turn 92: I rewrote B255 of the bad trips guide twice from a stale coverage list and the section's h42 lineage reading, and tripped the two-miss stop. The paragraph was already Human High 70w by itself (36cf33c5, turn 57) and its first two sentences are his round-13 approved wording (OWNER-EDITS r13-anchor-backup).
- **Also:** A section is checked whole whoever wrote it. "When Talk Turns to Harm" in the bad trips guide is four paragraphs of Joel's own, each Human High by itself in his own checks, and reads AI 100% in one window as a section (https://www.pangram.com/history/149a9d0e-793f-477c-a678-9f1bdb632d57); it was found only when a stretch check took it whole after the section before it (lesson bad-trips-2026-12-08l).
- **Checked by:** `articles/<article>/humanize/h73-20261124/coverage.py --md LEFT.md` in the working turn, then `grep` of the block's words in `OWNER-EDITS.json`.
- **Stages:** humanize
- **Links:** comes before R-start-from-near-miss; goes with R-keep-strategy
- **Replaces:** nothing
- **Status:** active
- **Record:** 2026-12-02, lesson bad-trips-2026-12-02-1930, my own error; on his questions page for turn 92.

#### R-start-from-near-miss | After a near miss, start from it and clear up everything unclear
- **Rule:** After a near miss, the next try starts from it and fixes everything in it that a reader could take two ways, however many words that takes. Checking one change at a time is a useful habit for seeing which change moved the reading; no limit on changed words applies.
- **Why:** Joel, 2026-11-19: "i made 2 changes, and i checked each one. each was necessary to get to fully high conf human. first i clarified what "it" was referring to, then i clarified what "too weak" meant" and "i keep giving you the same lessons each time: clarify and make sure everything is explained as soon as possible so that reading more makes sense to do" Joel, 2026-12-15 15:48 UTC, after fixing card T13 "on 1st try, just needed some disambiguation": "the way a human does it, we give the task to the writer, then we look at it, then we fix the problems we find. sounds obvious. are you doing that?"
- **Checked by:** `pangram_ledger.py predict`: a try after a checked try of its lineage is refused without `--reader`, saying what a reader of that try found and how this try fixes each (from 2026-12-15; lesson hearthwork-2026-12-15b). The same retry evidence is rechecked at the actual submission boundary, rather than relying on an old pending prediction.
- **Stages:** humanize, check
- **Links:** goes with R-keep-strategy; builds on R-clear-it
- **Replaces:** audit card C01; lesson bad-trips-2026-11-19b; the 20% and 40% refusals in the ledger; "a word or two per check" in AGENTS.md
- **Status:** active
- **Record:** 2026-11-28, audit card C01, approved.

#### R-edit-search | On trial: a near miss gets an edit search first, many single edits read for sense, then checked at once
- **Rule:** On trial in the bad trips and neuro de-armoring lanes: when a paragraph reads Human with some window below High, the first try is an edit search. Codex proposes about eight single edits (one place each, a word to about eight words, of the kinds that turned such paragraphs High), the editor may add its own, a fresh reader judges whether each keeps the meaning and reads right, only the edits the reader keeps are checked in Pangram, each by itself and all in one round, and the editor takes one that reads Human High. When none does, the next try starts from the near miss (R-start-from-near-miss). A paragraph that reads AI, and his own words, are outside it. Before an edit search, and whatever Pangram says, the paragraph is read for what the reader can lose, the point first and each sentence in its place, and those are fixed first (R-cut-repeats, R-payoff-first): an edit search can't cut or move a sentence. Each search is recorded (paragraph, edits proposed, kept and checked, found or not) so that the trial can be compared with the usual way before it becomes the default in every lane. `tools/humanization/edit_search.py` runs it.
- **Why:** Joel, 2026-12-02: "yes try the faster way", answering whether the two articles he is on should check several single edits at once instead of one rewrite per try; and, on the order: "isn't it pointless to test pangram before the sense check tho?" Replayed on 20 past near misses, one round found an edit reading Human High that a reader kept for 11, among them 10 that the lanes had needed 2 to 4 more tries to fix (research/pangram-data-20261202/t5-fast-loop).
- **Also:** the author's locked words in a paragraph (an applied owner edit's `must_contain_exact` and `must_contain` strings, a keep-as-is quote) go in the search's `LOCKS.json`, and the tool drops any edit that changes them before the reader sees it. Bad trips, 2026-12-02: a reader kept an edit that rewrote "the other on your solar plexus just under your chest", his wording on the keep-as-is list, because nothing told the search it was his; it was caught only when it was about to start round 2. And a winner gets a second check before it goes in (B165's read High 26, then Medium 23).
- **Checked by:** tools/humanization/edit_search.py (digits, links and the locked words by code; the sense by a fresh reader, before any check).
- **Stages:** humanize, check
- **Links:** comes before R-start-from-near-miss; builds on R-reads-well-first
- **Replaces:** nothing.
- **Status:** active (on trial in two lanes)
- **Record:** 2026-12-02, lessons pangram-credits-2026-12-02a and b; a fresh reader's flag (made the default before the live trial) answered by scoping it to the trial he approved; his question on the order answered by putting the sense check first. 2026-12-03, lesson neuro-2026-12-03b: rounds of single edits on two paragraphs never reached High, and his own fixes were for bloat, flow and a sentence in the wrong place; reworded after the rules check (rules-check-1203) so that Pangram is not what starts the read.

#### R-keep-strategy | Make the next obvious fix, and keep a strategy that is good for the reader
- **Rule:** Work from the faithful near miss when there is one. Look for the next real fix. Who is doing what, what follows from it, and where might the article already have made the connection? If a targeted repair leaves the same structural problem, tell Joel and compare the attempts. What did every version keep, even in different words? Before trying the same approach again, compare a different structure, such as starting from what the reader would have to do. Keep a clear gain for the reader even if Pangram gets worse. Stay with a good strategy while another problem is clear. Switch when the benefit is doubtful or you can find nothing else to fix that way. No count forces a panel. Changes only to move a window boundary come last (R-hacks-last). With no worthwhile try left, follow R-stuck-paragraph.
- **Why:** Joel, 2026-11-05: "I do what i know works, and if it doesn't fix it, I just try to find the next obvious thing that shoudl work, and nearly every single time, that leads to passing pangram." Joel, 2026-11-28: "occasionally as you see in how i do it, pangram gets worse, but i only change strategy if i feel unsure that my fix was realyl good for the reader. if i'm sure it wa sgood, i keep going on that same strategy and try to find other things that are tripping pangram up before  i re-assess if i should change strat"
- **Checked by:** judgment.
- **Stages:** humanize, check
- **Links:** builds on R-reads-well-first; goes with R-budget; comes before R-stuck-paragraph; goes with R-start-from-near-miss; comes before R-hacks-last
- **Replaces:** audit cards C01, C07 (the "latest score is the best" test), C20; gates E346, E361; the panel refusal in the ledger's predict step; for Pangram tries, the switch after tries "fail the same way" in AGENTS.md "Method fit and switching"
- **Status:** active
- **Record:** 2026-11-28, audit cards C01 and C20, approved, with his notes: C01 (quoted above); C20 "this sounds like some other rule you can merge". 2026-12-16 (humanize-2026-12-16a). Compare structures when the same problem survives. A lower score alone still decides nothing.

#### R-flags-are-leads | A reader's flag is a lead to weigh
- **Rule:** What a fresh reader or reviewer flags is weighed on its merits; making sense and Pangram decide. No flag is applied to text that reads Human only because readers agreed on it.
- **Why:** Joel (old gate, no date recorded): "so your readers were all wrong, you don't need any lived experience, you just need it to MAKE SENSE"
- **Checked by:** judgment.
- **Stages:** sense, humanize
- **Links:** goes with R-read-against-his-fixes; goes with R-keep-strategy
- **Replaces:** audit cards C20, OLD-GATE (cluster C32); "Fix every sentence two of them flag"; "Every flag gets fixed, or answered in the record" in the old gate
- **Status:** active
- **Record:** 2026-11-28, audit cards C20 and OLD-GATE, approved.

#### R-one-paragraph-for-strategy | Try a new strategy on one paragraph
- **Rule:** A new strategy is tried on one paragraph checked alone, so it is clear whether the strategy works.
- **Why:** Joel, 2026-11-04: "just work on one paragraph at a time so you can see whether your strat is working"
- **Checked by:** judgment.
- **Stages:** humanize, check
- **Links:** goes with R-budget
- **Replaces:** audit card C07 (kept part); FIXING-AN-ARTICLE.md on single-paragraph checks
- **Status:** active
- **Record:** 2026-11-28, audit card C07, approved.

#### R-predict-before-recheck | Before a recheck, say which parts are likely to come back AI
- **Rule:** Before a text is rechecked, the editor names the few stretches most likely to come back AI.
- **Why:** Joel (old gate, no date recorded): "i was thinking you should predict which part comes back as AI?"
- **Checked by:** the record of Pangram checks holds the prediction beside the result.
- **Stages:** check, record
- **Links:** goes with R-budget
- **Replaces:** audit card OLD-GATE (cluster C32); "every whole-article check now comes with a part forecast"
- **Status:** active
- **Record:** 2026-11-28, audit card OLD-GATE, approved.

#### R-mimic-pangram | Work out how to mimic the way Pangram reads text
- **Rule:** Train a small stand-in on the record of Pangram checks (hundreds of texts with how each read), test it on checks it hasn't seen, and report how well it predicts Pangram. If it predicts well, it helps choose what to fix before a check is spent; it never takes Pangram's place.
- **Why:** Joel, 2026-11-28: "i'm curious how we can mimic the way pangram analyzes text statistically."
- **Checked by:** nothing yet.
- **Stages:** check, record
- **Links:** goes with R-fixes-searchable; goes with R-predict-before-recheck
- **Replaces:** audit card C17 (his note)
- **Status:** to build (the way he approved)
- **Record:** 2026-11-28, audit card C17, to revise, from his note; then 2026-11-28, his answers on the open questions (15:23 UTC): approved (the stand-in).

#### R-no-lived-experience-needed | Passing Pangram never needs his lived experience
- **Rule:** No card asks Joel for his experience to get a text past Pangram. His experience goes in where it would really help the reader.
- **Why:** Joel, 2026-11-27: "there's no need for me to give you some kind of human experience, that's not what pangram requires ... human experience is good to put in where it would genuinely be helpful for the reader"
- **Checked by:** judgment.
- **Stages:** humanize, show
- **Links:** goes with R-no-invented-life; goes with R-stuck-paragraph
- **Replaces:** lesson somatic-2026-11-27a; way 28's explanation of a miss
- **Status:** active
- **Record:** unchanged.

### 3.4 AI tells

Words and shapes that read as AI, each read by a person before anything changes.

#### R-counts-send-to-read | A count sends the editor to read; it fails nothing
- **Rule:** A list of three, a short plain statement, a run of questions and a contrast frame can each read as AI. Seeing one sends the editor to read, and the fix is by meaning: an item is cut only where it overlaps or is vague, a short line is joined to its sentence, questions are reordered until they flow. Nothing important is cut and no detail is invented to settle a count.
- **Why:** Joel (old gate, no date recorded): "it wasn't just the rule of 3 items in a sentence that mattered, tho it was also the vagueness of that "not now."" Joel, 2026-11-22: "the ai tell is the short plain statements. feels robotic"
- **Checked by:** the linter warns; judgment decides.
- **Stages:** humanize
- **Links:** goes with R-phrase-tells; goes with R-never-cut-important; goes with R-rules-fit-capability
- **Replaces:** audit card C22; gate E125; tell W124; the word and frame counts in the fixes brief, the tells list and the cold-audit gate
- **Status:** active
- **Record:** 2026-11-28, audit card C22, approved.

#### R-phrase-tells | A phrase is a tell for what it does
- **Rule:** A phrase tell is recorded as what the phrase does (a tidy closer, a line that could go anywhere, a pointer with nothing before it), with the phrase as its example. Entries with no words of his and no result behind them are dropped or demoted; the tells he named himself stay as he said them; "for the thing" is one he named.
- **Why:** Joel, 2026-11-02: "Ai is always saying this portable stuff that could go anywhere" Joel, 2026-11-28: "and btw "for the thing" is an ai tell"
- **Checked by:** judgment; the linter warns.
- **Stages:** humanize, record
- **Links:** goes with R-counts-send-to-read; goes with R-overused-words
- **Replaces:** audit card C23; tells W07, W08, W41, W60, W105 to W112, J90; audit card C14 (his note)
- **Status:** active
- **Record:** 2026-11-28, audit card C23, approved. 2026-11-28, audit card C14, approved, with his note (quoted above).

#### R-overused-words | Overused AI words are read, not banned
- **Rule:** "Honestly", "matters", "isn't proof of" and "doesn't prove", "I want", a "not Y" tail ("that's X, not Y") and "not X, but Y", and a negation in a heading are patterns AI overuses. Each is reported for a reader to judge: where a more specific word or a real synonym fits, use it, and where the word is the one meant, it stays. Nothing is reworded in a way that changes the meaning to avoid one. "Quietly" goes unless it says how something sounds.
- **Why:** Joel, 2026-11-23: "you can't just switch honestly for compassionately always that's working sometimes, but like authentically, genuinely, those are more real synonyms, and honestly is also ok sometimes just it's overused" Joel, saved preference: "Ai is always saying stuff "MATTERS" ... not saying never to use it but don't use it if a more specific word would give more sense" Joel, 2026-11-04: "there's also the Not X, but Y. pattern with AI, so we shouldn't overuse that either, but sometimes it is the most clear and natural way to phrase it" Joel (old gate, no date recorded): "remove "quietly" that's an ai tell"
- **Checked by:** the linter warns; judgment decides.
- **Stages:** humanize
- **Links:** goes with R-phrase-tells; goes with R-accurate-word; goes with R-one-for-a
- **Replaces:** audit cards C11, OLD-GATE ("quietly"); gate E259; tells W96, O9, O77; his saved preferences; AGENTS.md on "honestly" ("the only one nearby")
- **Status:** active
- **Record:** 2026-11-28, audit card C11, to revise: this part is the card's proposal (he approved the card's direction); his note was on "one" plus a noun, now R-one-for-a.

#### R-emphasis-only-where-called-for | Emphasis only where the context calls for it
- **Rule:** Emphasis added to sound human reads as AI. "Straight into" is a frequent one: it is emphatic, and it doesn't mean "converted into". An emphatic word goes in only where the context calls for more emphasis; otherwise the plain accurate word does the work (R-accurate-word).
- **Why:** Joel, 2026-11-28: "btw"straight into" is a high freq ai tell, sounds often like you're trying to sound human but straight into is emphatic, don't overuse emphasis to sound more human unless the context calls for more emphasis. it's not synonymous with "converted into""
- **Example:** before "turned straight into" / after "converted into"
- **Checked by:** the linter notes "straight into"; judgment decides.
- **Stages:** humanize
- **Links:** goes with R-accurate-word; goes with R-overused-words
- **Status:** active
- **Record:** 2026-11-28, his message of 15:23 UTC.

#### R-one-ordinary | "One ordinary" and "one honest action" go wherever they appear
- **Rule:** These two phrases are removed wherever they appear.
- **Why:** Joel, 2026-11-03: "we gotta remove "one ordinary" anywhere lol so ai"
- **Checked by:** the linter blocks.
- **Stages:** humanize
- **Links:** goes with R-one-for-a
- **Replaces:** audit card C11; his saved preferences
- **Status:** active
- **Record:** 2026-11-28, audit card C11, to revise (this part kept).

#### R-one-for-a | "A" where a person would say "a", not "one"
- **Rule:** AI often writes "one" where a person would write "a". Where "a" sounds better, use it; "one" stays where the number is the point.
- **Why:** Joel, 2026-11-28: "i often find AI using "one" where a human would use "a" so if it sounds better to use "a" than "one" do that. "one time is too many" would still be "one time is too many" of course."
- **Checked by:** judgment.
- **Stages:** humanize
- **Links:** goes with R-one-ordinary
- **Replaces:** audit card C11 ("one" plus a noun)
- **Status:** active
- **Record:** 2026-11-28, audit card C11, to revise, written as his note says.

#### R-x-does-not-y | Rework "X does not Y" statements, keeping what they deny
- **Rule:** The abstract kind of "X does not Y" (""I saw it" does not create a duty to act") is reworked by default, in any wording that keeps what it denies, and kept where it is the clearest way to say the thing; a plain negative is judged case by case. A denial of fact or of safety is not softened into a "might" for the detector.
- **Why:** Joel, saved preference: "let's make sure "X does not Y" is changed in general that's super ai, humans don't use that so much"
- **Checked by:** the linter warns; judgment decides.
- **Stages:** humanize
- **Links:** goes with R-overused-words; goes with R-keep-what-he-meant
- **Replaces:** audit cards C11, C21; his saved preferences; lesson bad-trips-2026-11-07d
- **Status:** active
- **Record:** 2026-11-28, audit cards C11 (to revise) and C21 (approved); then 2026-11-28, his answers on the open questions (15:23 UTC): approved (the abstract kind by default, a plain negative case by case).

#### R-kitchen-and-weekdays | Kitchen details and added weekdays are AI signs
- **Rule:** A kitchen detail reads as AI, and adding a day of the week to it makes two signs. A weekday the editor added goes; a real day in one of his own stories stays. A date range is not a human tell.
- **Why:** Joel, saved preference: ""in the kitchen" is what AI always says. kitchen this, kitchen that... how is a date range a human tell?"
- **Checked by:** the linter warns; judgment decides.
- **Stages:** humanize
- **Links:** goes with R-no-invented-life; goes with R-phrase-tells
- **Replaces:** his saved preferences; audit card C23
- **Status:** active
- **Record:** his saved preference; 2026-11-28, audit card C23, approved; then 2026-11-28, his answers on the open questions (15:23 UTC): approved.

#### R-dashes-and-quotes | Two hyphens for every dash, straight quotes and apostrophes
- **Rule:** In all his articles every dash becomes his two hyphens "--", with no spaces around them, as he types them, and curly quote marks and apostrophes are straightened.
- **Why:** Joel, 2026-11-04: "no everything should be the 2 dashes not em-dash, em-dash is ai" Joel, saved preference: "yes the curly apostrophes are an AI tell i know that"
- **Example:** his own: "handling--we see"
- **Checked by:** the linter blocks an em dash or a curly mark.
- **Stages:** humanize, show
- **Replaces:** audit card C12; his saved preferences; tell O15
- **Status:** active
- **Record:** 2026-11-28, audit card C12, approved; then 2026-11-28, his answers on the open questions (15:23 UTC): approved (no spaces).

### 3.5 Budget and routes

How many Pangram checks to spend and which way to run them.

#### R-budget | About ten tries a paragraph, with reasons, and more when it pays
- **Rule:** The try limit is there to stop blind tests. A paragraph gets up to about ten tries, each after the first with a named reason; a worse reading alone doesn't end it. Don't spend a try with no idea what to change. When hot on the trail, or when extra checks would teach something (his own fine-grained checks make the best paired examples), the budget stretches.
- **Why:** Joel, 2026-11-20: "so we shoudl raise the limit to 10 then? it seems like the point of the limit was to stop you from doing blind tests, but if your'e on the right track you should keep going" Joel, 2026-11-28: "don't even try if you have no idea what you're doing, but if you're hot on the trail and just need more budget then the budget should be flexible. sometimes i will spend more than 10 pangram calls myself because i'm trying to be granular enough to give you excellent minimal pair lessons, you can also use more pangram calls if that would help you learn"
- **Also:** A section that reads AI in one window is located before it is reworded: its halves and its pairs are checked first, and the changes go where the reading turns. On the bad trips guide's "When Talk Turns to Harm", ten checks that each changed one thing in the whole section all read AI 100% and said nothing; two checks of its halves showed the first two paragraphs reading Human and the last two AI (https://www.pangram.com/history/bfa7aad5-f5e1-492a-9504-4ed30ce322ab, https://www.pangram.com/history/6a91be3b-5ffb-4eec-bf27-98d796e8537d). Twenty-four checks went on that one section in a turn, past this rule's ten, and it still reads AI whole (lesson bad-trips-2026-12-08m).
- **Checked by:** the record of Pangram checks warns when a try has no reason; judgment on going past ten.
- **Stages:** check, record
- **Links:** goes with R-keep-strategy; comes before R-stuck-paragraph
- **Replaces:** audit cards C05, C07; the budget file's six and ten; "six is a hard maximum"; the ledger's "right track" score test; the old gate's two-call budget; his saved preferences
- **Status:** active
- **Record:** 2026-11-28, audit cards C05 and C07, approved, with his notes: C05 quoted above; C07: "maybe merge this with previous? in general merge any rules that could be merged" 2026-12-08, lesson bad-trips-2026-12-08m (halves and pairs before one-change checks).

#### R-free-route-for-big-checks | A whole or half article is checked the free way
- **Rule:** A whole article, or half of one, is checked through a temporary Substack draft that he runs his Pangram extension on. The paid routes take sections of about five or six paragraphs at most. Since about 2026-12-20 his extension reads only a post that's published, so for each free check he publishes the temporary posts himself, without emailing anyone; a lane never publishes one. Each whole check costs him that work, so ask for one only when the round's fixes have passed their own checks, all parts at once.
- **Why:** Joel, 2026-12-22 15:12 UTC, with five results: "btw substack changed pangram interface policy so now you have to actually publish the drafts to get a free pangram read. so i publish them (without emailing anyone)." Joel, saved preference: "that should be done the free way to not waste my pangram credits" and "we don't do whole article checks with pangram GUI ... you can do a section check in the GUI tho, like 5-6 paragraphs or so"
- **Also:** Sections checked one after another add up to the article. A sweep whose words together come to half the article or more is told to him first with its cost in credits, and he picks the route: the free one, or the web app. The bad trips guide has 46 sections with no check of them whole, about 13,000 words and so about 130 credits (lesson bad-trips-2026-12-08o).
- **Also:** The free whole check finds the passages to work on; it does not clear them. Its windows run to hundreds or thousands of words, so a few AI sentences inside one barely move it: draft B read Human 100% with my "Who to Contact" rewrites inside Human High windows of 213 and 1,739 words, and the web app read the same section by itself AI 84% (https://www.pangram.com/history/dbeafade-91cd-48b8-8a05-cbae68964041). A change goes in only after its own check, High alone and in its section (lesson bad-trips-2026-12-08v).
- **Also:** This holds for the live post too. On 2026-12-09 I put the triage router into his post while its check was still running, and it read AI 100% in every row (https://www.pangram.com/history/b37b664e-0174-4b9e-bfb4-88279957f728). It was live for about 90 seconds before I took it out. Text goes into a live post only after its result is read (lesson bad-trips-2026-12-09k).
- **Also:** In the other direction, the web app agreed with a free check that read the guide Human 100% (draft C). The 41 sections never checked whole, about 13,100 words and 131 credits, each read Human Written, 0% AI, by itself. Their few Medium windows were list numbers, headings and three sentences (lesson bad-trips-2026-12-09e).
- **Checked by:** the record of Pangram checks warns just over that size and blocks half an article or more.
- **Stages:** check
- **Links:** goes with R-preview-link; goes with R-run-own-checks
- **Replaces:** audit card C07; gate E218; his saved preferences; the 1,200-word refusal
- **Status:** active
- **Record:** 2026-11-28, audit card C07, approved. 2026-12-08, lesson bad-trips-2026-12-08o. 2026-12-08, lesson bad-trips-2026-12-08v (a free whole check finds, it does not clear). 2026-12-22, lesson hearthwork-2026-12-22a (he has to publish the drafts now).

#### R-preview-link | For a Substack check, he gets a link he only has to open
- **Rule:** The lane makes the temporary draft's secret preview link itself and gives it to him with whatever he needs to use it, so all he does is open it and run the check. The extension now needs the post published (R-free-route-for-big-checks), so he gets each draft's editor link as well, to publish it without emailing. Once the results are recorded, the lane deletes the drafts it made and says so; a post he has published is his to delete, and the lane tells him it's done with it.
- **Why:** Joel, 2026-10-26: "why is it that you know how to make the preview, while inner child lane only makews a draft without making a preview of it? make sure that's a durable instruction to save me some steps" Joel, 2026-10-21: "and yes delete the drafts once definitely done with them add taht to the rules."
- **Checked by:** judgment.
- **Stages:** check, show, record
- **Links:** builds on R-free-route-for-big-checks
- **Replaces:** audit card C30; gate E277; his saved preferences; "what goes to Joel is that link and nothing else"; "leaves the delete click to Joel" in the budget file
- **Status:** active
- **Record:** 2026-11-28, audit card C30, approved.

#### R-run-own-checks | The lane runs its own Pangram checks in the web app
- **Rule:** Paragraph and section checks are run by the lane itself in Pangram's web app with his account, without asking his OK each time and without handing them to him. The paid interface for programs isn't topped up unless a lane shows it really matters.
- **Why:** Joel, saved preference: "you don't need my ok each time to run the GUI pangram checks" Joel, 2026-11-04: "i'm not topping up the api unless you think it's really important because we have tons of gui credits still"
- **Also:** The checks spend his credits, one for every hundred words, and the lane counts them: `gui.py texts` prints what a batch will cost, `gui.py spent` what the day's recorded checks came to, and the reply says the day's spend and what is left. On 2026-12-08 the bad trips lane found it had run 91 checks that day, about 20,500 words and so about 205 credits, and 91 the day before, with 984 credits left, and had never said a number to him (lesson bad-trips-2026-12-08o).
- **Also:** When his side panel shows something other than the Browser pane, the Pangram page is a background page and its timers fire about once a minute. Checks are then started with `__runNet` (waits paced by small requests for the site's icon) without waiting on the call, and read back with plain reads. Waits are never paced on Pangram's own API: it answered 429, "Request was throttled". The page can fetch a batch's texts from the repository's raw files on main, so they need not be pasted (lesson bad-trips-2026-12-08n).
- **Checked by:** `articles/bad-trips/humanize/h91-20261201/gui.py texts BATCH` prints the batch's words and credits and `gui.py spent [DAY]` the day's; `tools/humanization/pangram_page_helpers.js` holds `__runNet`. Saying the spend in the reply is judgment.
- **Stages:** check
- **Links:** goes with R-free-route-for-big-checks; goes with R-record-confidence
- **Replaces:** gate E356; his saved preferences
- **Status:** active
- **Record:** his saved preference. 2026-12-08, lessons bad-trips-2026-12-08n and o.

### 3.6 Hacks, last

Changes that move Pangram without helping the reader; allowed when needed, and only after everything above.

#### R-hacks-last | A Pangram hack comes after every rule that helps the reader
- **Rule:** A change made only because it moves Pangram is a hack. Hacks are allowed when needed, and they come last. A hack keeps every point and the meaning: it never cuts something important or leaves the text harder to follow (R-never-cut-important), never swaps the accurate word for a paraphrase (R-accurate-word), never softens a denial into a "might" (R-x-does-not-y) and never invents anything about his life (R-no-invented-life). Dropping "Dr." from a name, especially one already introduced with the title, is one.
- **Why:** Joel, 2026-11-28: "Dr. could be dropped especially if they were already introduced as such i suppose but this is a real hack and pangram hacks are ok if we need to use them, but i'd put this very much last as a rule, we want to have the rules that help the reader up front before the hacks"
- **Checked by:** judgment; the turn's report says which changes were hacks.
- **Stages:** humanize, check
- **Links:** builds on R-reads-well-first; goes with R-never-cut-important; goes with R-no-invented-life; goes with R-cut-repeats; goes with R-every-window-high
- **Replaces:** audit card C28; lesson neuro-2026-11-27 ("Dr." off)
- **Status:** active
- **Record:** 2026-11-28, audit card C28, approved, with his note (quoted above). The limits named here are the rules above it, after the rules check found the hack rule set none.

## 4 Working with Joel

Rules for what goes to Joel, how, and when.

### 4.1 When to ask

Which things need Joel and which the editor settles itself.

#### R-ask-when-needed | Ask only where his opinion is really needed
- **Rule:** Joel is asked where the meaning might change, where there is a downside to weigh, where the words are ones he wrote himself, or where only he knows the fact. The card says why in plain words. Look in the article and his earlier answers before asking, and settle disagreements between reviewers first. Rewording is the job and needs no question.
- **Why:** Joel, 2026-11-07: "you're asking me to approve things that are clearly good / you should be learning what you actually need to ask my opinion on, like if meaning might have changed or there's a downside to consider" Joel, 2026-10-25: "i have not really read yours or GPT's yet because it's a lot of reading and prob no point until you can agree"
- **Checked by:** judgment; no fixed labels and no count.
- **Stages:** show
- **Links:** goes with R-tested-change-goes-in; goes with R-stuck-paragraph
- **Replaces:** audit cards C18, OLD-GATE (cluster C34); the "ask_because" labels and their refusal; the five-approvals count in lesson bad-trips-2026-11-07; "only what both recommend"; his saved preferences
- **Status:** active
- **Record:** 2026-11-28, audit card C18, approved.

#### R-tested-change-goes-in | A tested change that keeps the meaning goes in and is reported
- **Rule:** A tested change that keeps the meaning, a bridge sentence or a structure change included, goes into the article without a card and is named in the turn's report. A fix to wording Joel humanized himself goes to him on a card only where it could change something he decided (R-model-text-is-mine).
- **Why:** Joel, 2026-11-07: "you're asking me to approve things that are clearly good"
- **Checked by:** judgment.
- **Stages:** show, record
- **Links:** builds on R-ask-when-needed; goes with R-clickable-links; goes with R-model-text-is-mine
- **Replaces:** audit card C18; gates gut-2026-11-07b, bad-trips-2026-11-07a; "New wording in his article ... is his call" in FIXING-AN-ARTICLE.md
- **Status:** active
- **Record:** 2026-11-28, audit card C18, approved.

#### R-stuck-paragraph | Fix what can be fixed before asking, then ask in his words
- **Rule:** A paragraph with AI tells the editor can see is fixed, not shown to him. When no next fix is left and no other strategy is worth a try (R-keep-strategy), one or two paragraphs he could teach the most from go to him, each as the best faithful version with what was tried, naming the AI tells it fixed and saying plainly that it can't find more: "I can't find any more AI tells here; these are the ones I fixed: ... can you help show me the tells I'm missing?". It names no human tells: a phrase the editor wrote is never one (R-human-tell). The card shows one best try (R-marking-page).
- **Why:** Joel, saved preference: "why can't you fix them? why did you even show me these if you see AI tells in them? what is it you need help with?" and "for each thing you need help with, you always need to tell me" Joel, 2026-12-07, after an ask that named my own phrases as human tells: "if you don't know what a human tell is then stop pretending that you do, just focus on what the ai tells are."
- **Also:** The ask is compared with the editor's own records before it goes. A phrase that the forecasts of the card's tries named as an AI tell, and that is still in the text the card shows, is fixed, or it is named on the card as a tell the editor still sees, with what its fix of it read. A card doesn't say it can find no more while one stands. Round 69's card on the bad trips guide's "Get One Human Anchor" said "I can't find any more AI tells here" about a try whose forecasts named seven of its phrases; his version cut or replaced four of them, among them "Just keep in mind that one person can only handle so much", which I had called "a reminder any guide has" and kept (lesson bad-trips-2026-12-08a).
- **Also:** Naming a tell on the card is not enough: a named tell has a tried fix, a check of the text without it, and the cut is one of the fixes to try. A sentence the editor says reads AI wherever it is put is tried without. And the try that goes on a card is run through the linter first; each kind of flag is fixed or answered on the card. Round 70's card on the bad trips guide's helper section named two tells "I still see", had tried a fix for one, said of its second sentence that it "reads AI, whatever I put around it", and kept it; the try held a list of three and an "X does not Y" that `tells_lint.py` flags and that I had not run it on. Joel, 2026-12-08 01:00: "so you didn't see the tells? overcompletion, list of 3... you said u did see some tells and you didn't bother with them tho?" His version cut that sentence and made the three two; it reads Human, High 119 in one window (https://www.pangram.com/history/60e3e2b3-74ba-43fc-8b30-1a77d4ce8606) (lesson bad-trips-2026-12-08e).
- **Also:** A lint flag on a try that already has a High reading is answered with that reading (`lint_ok`); if the text is changed for the flag, the changed text is checked again before it goes anywhere. On "When Talk Turns to Harm" the linter asked for the advice first (O65); the pair that read Human, High 181 (https://www.pangram.com/history/6ca6b96a-3b67-4d23-9ac7-aaf81c3e7651) read AI 98% with its first sentence turned round (https://www.pangram.com/history/1f3ab4c7-4bf0-4745-a5ba-151006d2e71c). The flag says where to look, and the check decides (lesson bad-trips-2026-12-08m).
- **Also:** A section that still reads AI after its wording has been changed is read for whether any line in it says why, before another wording try. Where none does, the next try adds the why where the reader would ask it, most often at the top, beside the first instruction. On "When Talk Turns to Harm" 24 wording tries of mine left it at AI 100%; his version, with two sentences saying why, read Human, High 275 (https://www.pangram.com/history/1d85f85a-5548-4205-b989-aded18f4d914) (lesson bad-trips-2026-12-08p).
- **Also:** Before a paragraph goes to him, GPT 6.3 Astra (Maximum) is asked in ChatGPT, at chatgpt.com on his account in a browser, what to do with it, and the card says what it answered, with the chat's link. Joel, 2026-12-15 23:42 UTC, after Astra passed card T15's paragraph on its first try where ten of mine stalled at Human Medium: "i would like you to open up \"Humanize Text\" chat ... so you can talk to it and learn how it knew what to do when you didn't. and next time you can't understand, open up chatgpt.com and ask gpt 6.3 astra to help". Asked how, Astra said it entered the story through what the narrator was doing and that, for repeated Medium results, "compare your attempts and identify what you've never changed" (lesson hearthwork-2026-12-15d).
- **Checked by:** `tools/humanization/named_tells.py LEDGER --text FILE` (exit 1 while a named tell is still in the text); the bad trips lane's page builder refuses a teaching card when a tell its tries' forecasts named is still in the card's text and no try made after it was first named is without it, and lints every paragraph of mine a card proposes, a teaching card's try included (`tools/humanization/tells_lint.py`; each kind of flag fixed or answered in `lint_ok`). Elsewhere, judgment.; `tools/humanization/suggestion_review.py` refuses a teaching card on my text from pages built 2026-12-16 without "astra" (what Astra answered, with the ChatGPT chat's link) or "astra_unavailable"; `pangram_ledger.py predict` notes what every checked try of a lineage kept once there are four (`never_changed`)
- **Stages:** humanize, show
- **Links:** builds on R-keep-strategy; builds on R-budget; goes with R-never-cut-important; goes with R-human-tell
- **Replaces:** audit cards C05, C15, C20; AGENTS.md "Ask him as soon as the first method is spent"; gate E373; lesson bad-trips-2026-11-07c; his saved preferences (second half), 10
- **Status:** active
- **Record:** 2026-11-28, audit card C05, approved. "Changes approach when tries fail the same way" is gone, after the rules check found it against his note on C01 (R-keep-strategy). 2026-12-03: "the best faithful version" is one try (R-marking-page, lesson neuro-2026-12-03a). 2026-12-08, lesson bad-trips-2026-12-08m (a lint flag against a High reading; the page builder counts a tried fix from the first time the tell was named). 2026-12-08, lesson bad-trips-2026-12-08p (a stuck section is read for whether it says why).

#### R-examples-to-score | When unsure how a rule applies, give him examples to score
- **Rule:** When it is unclear how a rule applies to his writing, the editor may give him a list of examples he can score; his scores become the rule's worked examples.
- **Why:** Joel, 2026-10-12: "if you're not clear about how to apply rules you can give me a list of examples i can score. put that in the joel-articles rules"
- **Checked by:** judgment.
- **Stages:** show, record
- **Links:** goes with R-ask-when-needed
- **Replaces:** AGENTS.md on examples to score; audit card OLD-GATE (cluster C34)
- **Status:** active
- **Record:** unchanged.

#### R-keep-working | A turn doesn't stop while there is work the editor can do
- **Rule:** A turn doesn't end with work the editor could still do and nothing for Joel to act on. When tries are spent, he gets a card the same turn.
- **Why:** Joel, 2026-11-14: "didn't understand why you gave me no cards and quit working tho" Joel, 2026-12-10 14:49 UTC, after the Hearthwork lane ended two turns on a pushed save and a paragraph that had just passed: "why do you keep stopping, don't stop until you need me"
- **Checked by:** judgment; the push tool warns when a turn ends on open windows. A push, a "mid-turn save", or a paragraph that just read High is not a place to stop: the turn goes on to the next paragraph until he is needed (a card he must answer, a decision that is his, or a blocker only he can clear).
- **Stages:** show
- **Links:** goes with R-stuck-paragraph; goes with R-every-window-high
- **Replaces:** lesson bad-trips-2026-11-14b; audit card C30 (kept part); lesson hearthwork-2026-12-10a
- **Status:** active
- **Record:** 2026-11-28, audit card C30, approved.

### 4.2 Cards and pages

How suggestions are put in front of Joel.

#### R-card-shows-before | Every card shows the exact previous wording in full
- **Rule:** A card about a change to his text shows the exact previous wording in full (his original paragraph, or the current text it would replace) beside the wording it proposes or keeps, never only a paraphrase of it or fragments in quotes. Where a model rewrote his original before the card, the card shows all three: his original, the current text and the proposal.
- **Why:** Joel, 2026-12-18 22:35 UTC, on card M5: "as for p22, make sure you always give me the exact previous wording to compare with." On M6: "i need to see the original text of the manual, not even sure where to find it now." On M9: "i'd liek to see what it was originally saying in july".
- **Checked by:** judgment when writing the card; the page builder puts the original in each card.
- **Stages:** show
- **Links:** goes with R-marking-page; goes with R-claims-stay
- **Replaces:** nothing
- **Status:** active
- **Record:** 2026-12-18, his answers to the group manual pages, lesson hearthwork-2026-12-18b.

#### R-asked-cards-show | A card that needs his answer is never hidden
- **Rule:** A card he has to answer shows on the page without his ticking anything. "Leave" is only for a reader's suggestion the editor would leave and he may skip; a question he left open on an earlier page, a teaching card, or anything else that waits on him goes as "ask" or "approve".
- **Why:** Joel, 2026-12-19 20:18 UTC, answering the restore page: "i saw only 10 cards not 13". The page had re-asked the three cards he had left open (M1, M4, M12) as leave cards, which it hides behind a checkbox. Joel, 2026-11-27 17:21 UTC, when three teaching cards built the same way never showed: "your cards have no card in them btw".
- **Checked by:** `suggestion_review.py` refuses a "leave" card that is a teaching card (lesson neuro-2026-11-27f) or that says it asks again what he left open: "(again)" in its title, or "left open" or "card M1 on page G1" in its why or found_by (lesson hearthwork-2026-12-19c; `tests/test_suggestion_review.py`). Anything else that waits on him is judgment.
- **Stages:** show
- **Links:** goes with R-marking-page; goes with R-card-shows-before
- **Replaces:** lesson neuro-2026-11-27f; lesson hearthwork-2026-12-19c
- **Status:** active
- **Record:** 2026-12-19, his answers to the restore page.

#### R-marking-page | Suggestions go to him on a marking page
- **Rule:** Editing suggestions go to Joel as the article itself, each suggestion highlighted where it applies and coloured by kind, with the suggestion, Approve, Reject and Revise, and a comment box. The page shows the whole article, not only the paragraphs asked about: a stretch is left out only when it would take a lot of space, never a single paragraph, and any cut is clearly marked. Lists of suggestions out of context are not the way, and he is never sent a data file to read. A question about the article's text is a suggestion too: it goes on the page as a card where its words are, the turn it is asked, never as a numbered item on the questions page alone. And every turn that changes the article or asks him about it gives him the page of the whole article as it stands, so he can read what he is deciding on. A card that rests on text somewhere else in the article shows that text on the card, in full, or shows the stretch as it would read; it never sends him to find it. Every card with a suggestion shows one version, my best try, and its "Pangram on the suggestion" line is that version's reading alone, said first in plain words ("Human High, one window"), with one reading for each part of a split; what else was tried is a sentence, never a list of every version.
- **Also:** a question about the article's text is a card on the marking page too, in the whole article, never only an item on the questions page, which is the record. Joel, 2026-12-07: "i also don't know why you aren't showing me the cards in context of the whole article, i was telling same thing to bad trips lane. it used to do that." The push gate missed the neuro lane's questions 80 to 87: it read only articles/X/OWNER-QUESTIONS.md and the "**12a**" form, and this lane keeps its page in humanize/ with "- a)" choices (lesson neuro-2026-12-07b).
- **Why:** Joel, 2026-10-25: "that was a good marking page save that so it's how we work in future editing work" Joel, 2026-11-22: "it would have helped if you just had the whole page so i could see the whole context, make that a rule from now on" Joel, 2026-12-03, on a card whose reading line listed nine checks: "it should tell me "the suggestion is Human high" because that's what pangram says about it to me", and on another: "you're supposed to say, "Here's my best try: ... " instead you give me a whole bunch of versions and i don't know what to click" Joel, 2026-12-06 23:15 local, after 34 turns of numbered questions and no page: "can you give me cards like you used to in context? what happened to that rule?"; "you used to give me on each turn the latest version to read, now you don't, why?"; "pls show me things in context as before" Joel, 2026-12-07 18:46 local, on a card under a section's opening that spoke of "step 1", thirteen blocks below: "i don't see step 1, where is that? why is everything so disorganized?"
- **Checked by:** the marking-page tool blocks a page that doesn't name the whole article it shows; from 2026-12-08 (generator 1.17) a card's Revise box and its "before" also hold any paragraph that stands between two the card edits, in its place, after round 71's card NORASH left his own list of don'ts out of the box he rewrote the section in (lesson bad-trips-2026-12-08i; `tests/test_between_edits.py`); from generator 1.18 the bar says how many cards the page has and how many are answered, the cards are listed by name under the introduction with a jump to each and the unanswered ones in the save panel, links in a plain-text introduction are links, and cards are numbered in the page's order, after round 72's bar read "0 of 1 decided · 1 of 1 questions answered" for two cards (Joel, 2026-12-08: "the cards page said 1 card but it must have had 2"; lesson bad-trips-2026-12-08k; `tests/test_title_length_marker.py`); from 2026-12-06 `lane_push.py` refuses a push that adds lettered choices to an article's OWNER-QUESTIONS.md with no marking page of that article in the same push (`page_gate`; `--no-page "why"` for a question that is not about the text); from 2026-12-03 `suggestion_review.py` refuses a "Pangram on the suggestion" line with more links than two for each part of the suggestion (a part's check and its second check)
- **Stages:** show
- **Links:** goes with R-after-shows-result
- **Replaces:** his saved preferences; gates E265, E280 to E282; audit card LEFTOVERS (the numbered list in CLARITY-READ.md); lesson romance-2026-11-22a
- **Status:** active
- **Record:** his saved preference. 2026-12-03, lesson neuro-2026-12-03a (placed here, not only in R-stuck-paragraph, after the rules check rules-check-1203). 2026-12-06, lesson bad-trips-2026-12-06l (the bad trips lane had stopped building the page after round 63; the push gate).

#### R-after-shows-result | The "after" shows the result, with follow-on fixes already made
- **Rule:** When a cut or change is proposed, its "after" version shows the text as it would read, with any follow-on fix (a capital letter, a changed word) already made, not described.
- **Why:** Joel, saved preference: "instead of telling me "the sentence then starts with.." you actually make that change in the "after" version"
- **Checked by:** judgment.
- **Stages:** show
- **Links:** goes with R-cuts-shown; builds on R-marking-page
- **Replaces:** his saved preferences
- **Status:** active
- **Record:** his saved preference.

#### R-read-page-before-sending | Read every paragraph and card before a page goes
- **Rule:** Before a page goes to him, every paragraph on it is read in its section. What doesn't make sense or follow is fixed first in model text; what is left (his words, or what the editor can't fix) is named on its card with the best fix. Every text written for him (a card, a page, a message, and text a script put together) is also read for wrong, missing or garbled words before it goes.
- **Why:** Joel, 2026-11-22: "you should have alerted me to those if you codln't fix them" Joel, 2026-11-28: "ok i notice you have been making some typos, "fix of your(s) did", that's weird for ai to make typos..." and ""your(s)" again..."
- **Checked by:** judgment; a script that rewrites text for him is checked on what it writes.
- **Stages:** sense, show
- **Links:** goes with R-reads-well-first; goes with R-marking-page; goes with R-close-read
- **Replaces:** lesson romance-2026-11-22b
- **Status:** active
- **Record:** 2026-11-28: his notes on audit cards C21 and C28 added the read for typos; the rest unchanged.

#### R-test-copy-openable | A test copy of a page goes out only where it can be opened
- **Rule:** Before publishing a test copy of a picks page, open any claude.ai artifact in the browser pane. When it asks to sign in, make no copy: run the page headless from its file, read his page's store with the artifact tools, and say in the reply that the save itself wasn't tried.
- **Checked by:** judgment.
- **Stages:** show
- **Links:** goes with R-marking-page; goes with R-no-tabs
- **Replaces:** lesson romance-2026-11-28b; part of lesson toc-2026-11-24c
- **Status:** active
- **Record:** 2026-11-28, lesson romance-2026-11-28b, the romance lane's own: its test copy couldn't be opened (the pane wasn't signed in, which is his to do) and now sits unused among his artifacts.

#### R-title-length-marker | Where he writes his own title, show how long it can be
- **Rule:** A box where he can write his own title shows the length at which the contents sidebar cuts it off, and whether what he types fits.
- **Why:** Joel, saved preference: "I told you before but i'd still like to have some visible maker for "your own words" where it would show me how long it can be"
- **Checked by:** the marking page (`tools/humanization/suggestion_review_template.html`, generator 1.16): under every "Your version" box it measures each heading line typed there, a line starting with "#", and says whether it fits the contents sidebar or how many characters too long it is (`tests/test_title_length_marker.py` guards that the template keeps it). Until 2026-12-08 the page had no marker: his heading "Help by Anchoring, Not Guruing" (226px of 205) went in from a box that could not tell him (lesson bad-trips-2026-12-08g).
- **Stages:** show
- **Links:** goes with R-marking-page; goes with R-headings-answer-reader
- **Replaces:** his saved preferences
- **Status:** active
- **Record:** his saved preference.

### 4.3 Links and reports

How Joel is pointed to things.

#### R-clickable-links | A link he can click or a file, never a path
- **Rule:** Every document Joel is pointed to is a link he can click, to a page he can read, or a file sent to him. Each Pangram result the editor reports comes with the link to that result.
- **Why:** Joel, saved preference: "can you stop giving me paths to files that are relative to something? ... always give me a link to click or a file to look at" and "why are you not giving me the pangram link so i can see? always give me the links"
- **Checked by:** the link check warns about a path or a folder link in a message for him.
- **Stages:** show
- **Links:** goes with R-no-tabs
- **Replaces:** his saved preferences
- **Status:** active
- **Record:** his saved preferences.

#### R-real-links | A Pangram link is copied from the check, never completed from a fragment
- **Rule:** A Pangram history link in a record or a message is copied whole from the check's own output or the ledger. A shortened id printed for reading (the last characters of a link) is never completed into a full link from memory; to report a check, read its full link back first. `tools/humanization/pangram_links_real.py` checks every link in a page against the ledger, the lane's results files and his own messages, and names the real check when only the first characters match.
- **Why:** 2026-12-02, turn 94 of the bad trips lane: the laptop runs printed the last 12 characters of each link, and I wrote full links into his questions page, the results page, the handoff, a lesson and a message to him by completing those fragments. Eleven pointed to no check; two more from turn 92 had a real check's first 8 characters and an invented rest. A link that opens nothing, or the wrong check, breaks R-clickable-links while looking like it keeps it.
- **Checked by:** `tools/humanization/pangram_links_real.py --ledger LEDGER FILE...` (tests/test_pangram_links_real.py).
- **Stages:** show
- **Links:** narrows R-clickable-links
- **Replaces:** nothing
- **Status:** active
- **Record:** 2026-12-02, lesson bad-trips-2026-12-02-2030 (turn 94), my own error.

#### R-references-explained | A reference he reads comes with what it is
- **Rule:** In anything written for Joel, a reference he can't be expected to know (a gate number, a card, rule or lesson code, a file) comes with what it is, in plain words, where it appears, or it isn't used. In the tree's human view, rules point to each other by name, and each code a rule replaces says what it is.
- **Why:** Joel, 2026-11-28: "many of these are referencing other things that iw asn't clear on, but hopefully clear for you, altho there should be a human view of the rule tree where everything makes sense, maybe with graphical links"
- **Checked by:** judgment; the human view names each linked rule and explains each code it shows.
- **Stages:** show
- **Links:** goes with R-clickable-links; goes with R-tree-is-home
- **Status:** active
- **Record:** 2026-11-28, his message asking for the tree.

#### R-no-tabs | Give him links; don't open tabs in his browser
- **Rule:** Nothing is opened in his browser for him to find later; he gets the links to click.
- **Why:** Joel, saved preference: "for future just give me the links to click because what happens is you open tabs then i'm not here then someone else opens tabs etc and it gets lost. only takes me a second"
- **Checked by:** judgment.
- **Stages:** show
- **Links:** goes with R-clickable-links
- **Replaces:** his saved preferences
- **Status:** active
- **Record:** his saved preference.

#### R-update-date | Updating a post updates its date
- **Rule:** Whenever one of his posts is updated, its "Last update" date is updated too, without asking.
- **Why:** Joel, saved preference: "you can always update that date when updating a post of course"
- **Checked by:** judgment.
- **Stages:** record
- **Replaces:** his saved preferences
- **Status:** active
- **Record:** his saved preference.

## 5 How the lanes work

Rules for the parallel work sessions, their shared repository, and the rules themselves.

### 5.1 Lanes and the repository

How lanes share one place and keep it working.

#### R-one-shared-place | Every lane reads from and feeds into the same place
- **Rule:** Each lane starts from the shared main copy, takes in what others changed every turn, and builds on another lane's change to a shared file, so no work is done twice.
- **Why:** Joel, saved preference: "i want to make sure each lane is feeding into and reading from the same place so i don't duplicate work" Joel, 2026-11-04: "make sure no other lane can make the same mistake you made next time"
- **Checked by:** the push tool blocks a push when the shared copy isn't merged in.
- **Stages:** start, record
- **Links:** goes with R-lessons-to-main; goes with R-lane-changes-merge-themselves
- **Replaces:** his saved preferences; gate E339
- **Status:** active
- **Record:** his saved preference.

#### R-lane-changes-merge-themselves | A lane's changes merge on their own
- **Rule:** A lane's proposed change merges itself once its checks pass, tools included, and doesn't wait for his click.
- **Why:** Joel, 2026-11-14: "that should happen automatically"
- **Checked by:** the repository's automatic merge.
- **Stages:** record
- **Links:** builds on R-one-shared-place
- **Replaces:** audit card C30; gate E379; lesson bad-trips-2026-11-14a
- **Status:** active
- **Record:** 2026-11-28, audit card C30, approved.

#### R-mailbox-check | Each turn starts by reading what is addressed to the lane
- **Rule:** At the start of every turn the lane checks what has been addressed to it.
- **Why:** Joel, 2026-10-31: "can we make sure you always check what is addressed to you in each turn?"
- **Checked by:** the push tool blocks a push with no record of the turn's check.
- **Stages:** start
- **Links:** goes with R-one-shared-place
- **Replaces:** audit card C30; AGENTS.md "Suggested fixes from other projects"
- **Status:** active
- **Record:** 2026-11-28, audit card C30, approved.

#### R-debug | Anything that isn't working as intended is debugged
- **Rule:** When a rule, tool or check isn't doing what it was meant to, it is debugged, not worked around.
- **Why:** Joel, saved preference: "any time something is not executing as intended it should be debugged"
- **Checked by:** judgment.
- **Stages:** record
- **Links:** goes with R-quicker-not-slower
- **Replaces:** his saved preferences; AGENTS.md on tells and their checks
- **Status:** active
- **Record:** his saved preference.

#### R-quicker-not-slower | The work is meant to get quicker as well as better
- **Rule:** The work should get quicker as the editor learns. A step that slows it has to earn its place. When comparing passes, use existing records. For like scopes, compare the share that read Human High throughout on the first check, credits per 1,000 words kept (count each passage once), and credits spent after each passage first read all High. Show starting length too. Keep section and paragraph checks separate. Look at why a passage was reopened before calling the cost waste. Leave gaps in the record visible. No extra checks for these figures.
- **Why:** Joel, saved preference: "the point of this was that you would learn to do this better and quicker but it seems like it's getting slower"
- **Checked by:** judgment; the periodic review of lessons.
- **Stages:** record
- **Links:** goes with R-review-lessons; goes with R-check-rewrite-once
- **Replaces:** his saved preferences
- **Status:** active
- **Record:** his saved preference. Revised 2026-12-16 (humanize-2026-12-16a).

#### R-push-access | Lanes may push to any of his repositories
- **Rule:** A lane may push to any of Joel's repositories.
- **Why:** Joel, saved preference: "i allow push access to any repos"
- **Checked by:** nothing; it is a permission.
- **Stages:** record
- **Replaces:** his saved preferences
- **Status:** active
- **Record:** his saved preference.

#### R-dead-embeds | Instagram embeds in a post are checked whenever a lane works on it
- **Rule:** Whenever a lane works on a post, and whenever Joel asks, each Instagram embed in it is checked on Instagram. A dead one goes to him with its post and the saved snapshot to offer in its place.
- **Why:** Joel, 2026-11-21: "add that the joel-articles rules to do that"
- **Checked by:** the embeds tool lists them; the check is made on Instagram.
- **Stages:** start, show
- **Replaces:** gates E341, embeds-2026-11-21a
- **Status:** active
- **Record:** unchanged.

### 5.2 Lessons and this tree

How a rule is made, checked, and kept in one place.

#### R-tree-is-home | Every rule lives once, in this tree
- **Rule:** This tree is the first rule file every lane reads. Rules that say the same thing are merged into one, and each old place points to the rule here that replaces it. A merged rule keeps every clause of the rules it joins, qualifiers included ("especially", "sometimes"), or its record says why one went.
- **Why:** Joel, 2026-11-28: "i also feel like there are a lot of rules that are overlapping and there's not very good organization of the rules like you should have some kind of rule tree or something" and "in general merge any rules that could be merged"
- **Checked by:** the tree's build blocks a rule id used twice or a link to an id that isn't here.
- **Stages:** start, record
- **Links:** goes with R-lessons-to-main; goes with R-lesson-checked
- **Replaces:** AGENTS.md "One set of humanization rules for every article"; the rule copies in AGENTS.md, SKILL.md, the briefs, the lessons and the old gate
- **Status:** active
- **Record:** 2026-11-28, his request for the tree; audit card C07, approved, with his note (quoted above).

#### R-replies-read | His replies on the tree are read and answered every turn
- **Rule:** The tree's human view has a reply box under every rule. The lane that keeps the tree reads his replies at the start of every turn, with the mailbox check, and each reply gets its fate in the tree the turn it is read: the rule changed, a question back to him, or the reason it stays. The replies and their fates are kept in Git.
- **Why:** Joel, 2026-11-28: "make the rule tree something i can reply to."
- **Checked by:** the reply record in Git (rules/replies/).
- **Stages:** start, record
- **Links:** goes with R-tree-is-home; goes with R-mailbox-check; goes with R-git-is-the-record
- **Status:** active
- **Record:** 2026-11-28, his message of 15:23 UTC.

#### R-lessons-to-main | A lesson is shared the turn it is made
- **Rule:** A new lesson goes into the shared copy, and into this tree as a new rule or a change to one, the turn it is made.
- **Why:** Joel, 2026-11-05: "make sure you merge lessons with main branch so everyone is sharing always"
- **Checked by:** the push tool merges a lesson once its checks pass.
- **Stages:** record
- **Links:** builds on R-one-shared-place; comes before R-lesson-checked
- **Replaces:** gates E367, gut-2026-11-06d
- **Status:** active
- **Record:** unchanged.

#### R-lesson-checked | Every new lesson is checked against his words
- **Rule:** Before a lesson is shared, a fresh reader checks it against what Joel actually said. A flag about his meaning goes to him; the rest are fixed, or the lesson says why they stand. It is also checked against the rules near it for overlap, interaction and contradiction. Two rules that contradict are settled by his words: what he typed holds over a bare approval of a card, his later typed words over his earlier ones, and where two bare approvals differ, the question goes to him. It takes about a minute and doesn't hold up article work.
- **Why:** Joel, 2026-11-27: "i often assume you're understanding the lessons" Joel, 2026-11-28: "we should also be checking if lessons interact or contradict each other"
- **Checked by:** a fresh reader with the rules-check brief; the tree's build blocks a "conflicts with" link.
- **Stages:** record
- **Links:** builds on R-lessons-to-main; goes with R-lesson-reason-not-feature
- **Replaces:** audit card S3; lesson bad-trips-2026-11-27n
- **Status:** active
- **Record:** 2026-11-28, audit card S3, approved, with his note: "we should also be checking if lessons interact or contradict each other, and we should do periodic reviews to see which lessons are overall helping vs which aren't"

#### R-lesson-reason-not-feature | A lesson's method is the reason he gave; one fix's shape is only an example
- **Rule:** A lesson's method is the reason Joel gave for his fix. Something that merely happened to be true of the fix becomes the method only where his words or the case show it is why the fix works. What one passing fix did is recorded as something to try where it fits, under that reason; one swap is not applied everywhere.
- **Why:** Joel, 2026-11-27: "it's not about using the same word. it's about using a word that's accurate. didn't i explain that?" Joel, 2026-11-23: "you can't just switch honestly for compassionately always that's working sometimes"
- **Checked by:** the fresh reader's check of each new lesson.
- **Stages:** humanize, record
- **Links:** builds on R-lesson-checked; goes with R-accurate-word; goes with R-learn-from-his-changes
- **Replaces:** audit cards S1, S3, C21; the checker's brief; lessons bad-trips-2026-11-07d ("It might feel like X. But more likely Y"), bad-trips-2026-11-23i; gate E366; the one-fix instructions in the fixes brief
- **Status:** active
- **Record:** 2026-11-28, audit cards S3 and C21, approved; the two rules made one (his note on C07: "in general merge any rules that could be merged").

#### R-review-lessons | Lessons are reviewed from time to time for whether they help
- **Rule:** From time to time the lessons are reviewed to see which are helping overall and which aren't, from his checks and from Pangram before and after.
- **Why:** Joel, 2026-11-28: "we should do periodic reviews to see which lessons are overall helping vs which aren't"
- **Checked by:** nothing yet.
- **Stages:** record
- **Links:** goes with R-lesson-tested; goes with R-quicker-not-slower
- **Replaces:** audit card S3 (his note)
- **Status:** to build
- **Record:** 2026-11-28, audit card S3, approved, with his note (quoted above).

#### R-lesson-tested | A lesson from his fixes is tested on the paragraphs he fixed
- **Rule:** The turn a lesson is drawn from his fixes, a fresh writer who hasn't seen his versions rewrites those paragraphs from the lessons alone, each rewrite is checked in Pangram, and what the rewrites miss becomes the next lesson.
- **Why:** Joel, 2026-11-22: "make sure whenever you learn lessons in this repo you see if you can apply them to pass pangram on the paragraphs that i fixed yourself without seeing my fixes exactly"
- **Checked by:** the Pangram checks of the rewrites, kept in the record.
- **Stages:** record, check
- **Links:** builds on R-learn-from-his-changes; goes with R-review-lessons
- **Replaces:** lessons romance-2026-11-22h, romance-2026-11-23e
- **Status:** active
- **Record:** unchanged.

#### R-rules-fit-capability | Meaning is judged by a reader; a list or pattern only finds candidates
- **Rule:** A question about meaning goes to a model or a person reading. A word list, a count or a pattern fits exact questions, and for meaning it only lists candidates for a reader to judge.
- **Why:** Joel, 2026-10-07: "why can't you simply look at a word and know it's an abstract concept, isn't that what LLMs are great at?"
- **Checked by:** the fresh reader's check of each new lesson.
- **Stages:** record
- **Links:** goes with R-counts-send-to-read; goes with R-lesson-checked
- **Replaces:** AGENTS.md "Method fit and switching"; audit cards C10, C22, C25
- **Status:** active
- **Record:** unchanged.

### 5.3 Handoffs and records

Where things are kept so any lane or account can pick them up.

#### R-git-is-the-record | What he comes back to lives in the repository, readable on GitHub
- **Rule:** Anything Joel will come back to (a scorecard, a questions page, his answers) lives in the repository as a page GitHub renders, with its numbers computed by code there. A published page is only a view of that file and is never the only place something can be read.
- **Why:** Joel, 2026-10-20: "i agree the scorecards should be on github, that should have been obvious ... we can't keep having misses like this where i'm lost when i move from one acct to the other."
- **Checked by:** judgment.
- **Stages:** record
- **Links:** goes with R-clickable-links; goes with R-one-shared-place
- **Replaces:** AGENTS.md on scorecards and artifacts
- **Status:** active
- **Record:** unchanged.

### 5.4 Retired

Old rules that no longer hold, kept here so no lane follows them.

#### R-emulate-retired | Emulate is no longer used on his writing
- **Rule:** Emulate writes no new text for his articles, its shape rules leave the writers' briefs, and his published words are never replaced by Emulate's. One thing stays: Emulate text already in an article gets the strict check for errors it brought in (typos, scare quotes, damaged citations).
- **Why:** Joel, 2026-11-03: "emulate doens't even pass pangram 4.1 very well anymore so that's pointless and emulate has done so much damage to my guides" Joel, 2026-10-25: "make those emulate checks more strict pls for future also"
- **Checked by:** the Emulate check, for text already in his articles.
- **Stages:** start, sense
- **Links:** goes with R-old-gate-historical
- **Replaces:** audit card EMULATE; gate E333; EMULATE-FALLBACK.md; his saved preferences
- **Status:** active
- **Record:** 2026-11-28, audit card EMULATE, approved.

#### R-old-gate-historical | The old gate is history
- **Rule:** The humanization gate written from September to early November is historical: each of its sections points to the rule here that covers its topic, and nothing in it blocks work. Three leftovers go with it: a lesson's headline says its correction, not the instruction he corrected; the numbered list of suggestions is replaced by the marking page; the August lesson contract for the somatic lane is historical.
- **Why:** Joel, 2026-11-21: "my approach requires not even thinking about pangram at first" Joel, 2026-10-25: "way too dificult, you're giving me half suggestion that are out of context"
- **Checked by:** judgment.
- **Stages:** start
- **Links:** goes with R-tree-is-home; goes with R-check-rewrite-once; goes with R-emulate-retired
- **Replaces:** audit cards OLD-GATE (clusters C32 to C34 and the stale list), C27; HUMANIZATION-GATE.md "Status: ACTIVE"; "the working humanization gate" in docs/INDEX.md; audit card LEFTOVERS; lesson gut-2026-11-06f's headline; the numbered list in CLARITY-READ.md; the task-time lesson contract in docs/INDEX.md
- **Status:** active
- **Record:** 2026-11-28, audit cards OLD-GATE and LEFTOVERS, approved, with his note on OLD-GATE: "can merge with some other rules"

## Words

What each term the rules use means.

- **lane:** one working session on one article or task, with its own branch of the repository.
- **main, the shared copy:** the one version of the repository that every lane starts from and feeds back into.
- **card:** one suggestion or question put to Joel, with Approve, Reject and Revise and a comment box.
- **round:** one marking page sent to Joel and his answers coming back.
- **marking page:** the whole article as a page, each suggestion highlighted where it applies, with its card under the paragraph.
- **Pangram:** the AI-text detector his articles have to pass.
- **window:** a stretch of text that Pangram scores on its own; one check returns a result for each window.
- **confidence:** how sure Pangram says it is about a window: High, Medium or Low.
- **Human High:** a window Pangram reads as human-written with High confidence; the aim for every window.
- **try:** one version of a paragraph sent to Pangram.
- **near miss:** a try in which at least one window read Human.
- **lineage:** one paragraph's tries in order, from the first version to the latest.
- **budget:** how many tries a paragraph gets before the editor stops and asks.
- **the ledger:** the record of Pangram checks: every text checked, what was predicted, and each window's result.
- **receipt:** the short note of the sense read made before a Pangram try.
- **fresh reader:** a model given only the text and a brief, with nothing from the conversation, so it reads as a new reader would.
- **tell:** a word or shape that makes text read as AI-written.
- **human tell:** something a model tends not to write, taken from real human writing.
- **human tell attempt:** a human tell the editor wrote in the author's style, waiting for the author to approve, reject or change it.
- **the linter:** the program that scans a text for known tells and warns or blocks.
- **keep-as-is list:** each article's lasting list of what Joel said stays exactly as it is.
- **fidelity keys:** the facts in a passage that must survive a rewrite (a number, a name, a condition, a citation), and the check that they did.
- **gate:** an older rule that blocked work until a check passed; also a numbered entry in the old gate.
- **the old gate:** the long humanization rule file written from September to early November, now historical.
- **lesson:** a rule learned from one of Joel's fixes or corrections, with his words and the date.
- **way:** one of the ways his fixes read differently from the drafts he fixed.
- **Substack draft route:** the free way to check a long text: a temporary draft, opened through a preview link, on which Joel runs his Pangram extension.
- **preview link:** the secret link that opens a Substack draft as a paying subscriber would see it.
- **API:** the paid interface through which a program sends text to Pangram.
- **GUI, web app:** Pangram's own website, where checks use his account's credits.
- **hack:** a change made only because it moves Pangram, with no gain for the reader.
- **gloss:** a short explanation of a term.
- **payoff:** what the reader gets from a sentence or paragraph, the reason to read it.
- **overcompletion:** explaining again something that is already explained.
- **anchor link:** a link to one section of an article.
- **contents:** an article's table of contents.
- **model text:** words a model drafted, including ones Joel later humanized.
- **Emulate:** a rewriting tool used earlier on his articles, now retired.
- **mailbox:** the places where messages and suggestions for a lane wait.
- **minimal pair:** two versions of a text that differ in one change, checked one after the other to show what that change does.
- **harm reduction:** advice that warns against a dangerous way of doing something people may do anyway.
