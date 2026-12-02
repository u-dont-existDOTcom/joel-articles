# Humanize 20 draft paragraphs under Joel's rules

You are the writer in Joel's article lanes. Below are 20 draft paragraphs for explanatory guides on his Substack (Buddhism, parenting, health, psychology, getting along with people). Each of them read as AI-generated when Pangram checked it by itself, so each needs humanizing. Rewrite each one following his rules, which come after this note: it has to make sense and read well for the reader first, and then read as human-written at High confidence when Pangram checks the paragraph by itself.

- Keep every point, fact, example and qualification of the paragraph; add no facts, studies, numbers or personal experience.
- Each paragraph stands alone (no heading, no neighbours); keep it one paragraph.
- Answer briefly: write `rewrites.json` in this folder, a JSON object mapping each id (S01 to S20) to your rewrite, and reply with one line saying it is written. No commentary.

The paragraphs are in `paragraphs.json` (id to text).

# His rules: the rule tree, branch 1 (For the reader) and branch 3 (Passing Pangram)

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
- **Rule:** At each sentence and paragraph, ask whether the reader knows early why they are reading it, without having to reach the end. The ways he has done it (opening on the reader's own case, the deciding limit first, the purpose before the means) are examples to consider, not forms to require. He is not asked again what "payoff first" means.
- **Why:** Joel, 2026-11-04: "the fix was to give the reader payoff sooner so they understand why they should read ... we have to read all the way to the end of the sentence before we understand why we were reading the sentence ... how come i keep explaining this and you keep forgetting?" Joel, 2026-11-21: "my goal is to make it read well and lead on so i'm not wondering all the time why i am reading this"
- **Checked by:** judgment; the linter only points at candidates.
- **Stages:** sense, humanize
- **Links:** goes with R-connect; comes before R-reads-well-first
- **Replaces:** audit card C03; gates E357, E368, E369, E374; the receipt's "opens" refusal; lesson bad-trips-2026-11-19 (limit first); "The means before the payoff" in the fixes brief; AGENTS.md "The point comes first in every sentence and paragraph"; his saved preferences
- **Status:** active
- **Record:** 2026-11-28, audit card C03, approved, with his note: "yes and this also has to do usually with connections between sentences, paragraphs, ideas."

#### R-connect | Each sentence, paragraph and idea shows how it follows
- **Rule:** The reader sees early how a sentence follows from the one before, and how paragraphs and ideas connect; this is judged by reading, not by where a link word sits. A sentence that starts "In one trial on..." out of nowhere is the failure he keeps finding.
- **Why:** Joel, 2026-11-22: "S2 doesn't follow from S1 ... what's connecting them? even "So" would connect" Joel, 2026-11-28: "one classic fail eexample you keep making for some reason is a sentence that begins, "In one trial on.." like out of nowhere, totally unexpected. whenever i read AI articles people publish it always takes like so long for me to understand anything becauuse of how disconnected it all is"
- **Checked by:** judgment.
- **Stages:** sense, humanize
- **Links:** builds on R-payoff-first; goes with R-reads-well-first
- **Replaces:** audit cards C02, C03; the "first five words" test in the receipt tool; lesson bad-trips-2026-11-22 (ties)
- **Status:** active
- **Record:** 2026-11-28, audit card C03, approved, with his note (quoted above).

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
- **Why:** Joel, 2026-11-27: "it's not about using the same word. it's about using a word that's accurate. didn't i explain that? "change" doesn't mean much. "improves" is not what smoothes means, it's more vague." Joel, 2026-11-05: "i felt the first way you statted it sounded like ai trying to bypass pangram with a paraphrase that looked strangely out of place"
- **Example:** before "improves the trip" / after "smooth the trip"; before "turned straight into" / after "converted into"; before "tone" / after "receptors"
- **Checked by:** judgment.
- **Stages:** sense, humanize
- **Links:** goes with R-clear-it; goes with R-lesson-reason-not-feature; goes with R-emphasis-only-where-called-for
- **Replaces:** audit cards S1, C14, C21; ways 10 and 30 of the fixes brief; "The plain word" in SKILL.md and AGENTS.md; the three-part first-fix declaration; lessons bad-trips-2026-11-27j and l, neuro-2026-11-26 (plain word)
- **Status:** active
- **Record:** 2026-11-28, audit cards S1 and C14, approved.

#### R-clear-it | "It" where it is clear, the name where it isn't
- **Rule:** Whether to keep "it" or name what it stands for depends on the context. Name it when the thing it stands for is too far back, or when something in between could be taken for it; otherwise "it" is fine.
- **Why:** Joel, 2026-11-28: "it's not that we always want to name what it stands for, it depends on the context. sometimes you want "it" and sometimes it's unclear what exactly it stands for either bc it was too late after the rferent or there were other things between the referent and it that it could stand for"
- **Example:** before "it" / after "honesty"; before "won't look" / after "won't look at the truth"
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
- **Rule:** In every article a fresh reader lists the statements that contradict each other. Each one the text doesn't explain goes to Joel as a question.
- **Why:** Joel, 2026-11-20: "let's make the contradictions check a standard step in joel-articles (especially for clearly contradictory statements that aren't explained)"
- **Checked by:** a fresh reader, then judgment.
- **Stages:** sense
- **Links:** goes with R-ask-when-needed
- **Replaces:** gate neuro-2026-11-20a; FIXING-AN-ARTICLE.md section 5 item 5
- **Status:** active
- **Record:** unchanged.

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
- **Rule:** A repeat, a second explanation of something already explained, or filler that a model drafted is cut when the article reads better without it, whatever Pangram says, and anything only that copy said moves to the place that stays. An example, a term's explanation or a reason that adds understanding stays, and so does a qualifier the claim needs. A sentence that seems to restate or reassure is read for what it does before it is called a repeat. A cut is made only when no important meaning is lost; a sentence that implies something the reader should do is completed, not cut. A Pangram result is never the reason for a cut; the one exception he allowed is a title like "Dr." dropped as a hack, last (R-hacks-last).
- **Why:** Joel, 2026-11-06: "make the cuts regardless of pangram if it makes the guide read better, that was what we were supposed to do already prior" Joel (old gate, no date recorded): "overcompletion is when you already have it explained and then you explain it again." and "as much as possible we should be deduplicating because i feel the article is really too redundant" Joel, 2026-10-17: "you can only cut if it isn't losing important meaning or there's no good way to merge"
- **Checked by:** judgment.
- **Stages:** sense, humanize
- **Links:** goes with R-cuts-shown; goes with R-never-cut-important; goes with R-link-not-repeat
- **Replaces:** audit cards C06, C29; gates E209, E210, E257, E260, E328, E378; lessons bad-trips-2026-11-06a, bad-trips-2026-11-11 (every other place goes); "each sentence they can lose goes" in AGENTS.md; "Cut a sentence that restates, sums up or reassures" in the old gate; "Cut the hedge or the filler sentence" in EMULATE-FALLBACK.md; the two "My pick" lines in CLARITY-READ.md; his saved preferences
- **Status:** active
- **Record:** 2026-11-28, audit cards C06 and C29, approved; the repeat rule and the overcompletion rule made one, as his note on C07 asks ("in general merge any rules that could be merged").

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
- **Rule:** While working, look for places where a section should call out and link to another one, so the article doesn't repeat itself. A subject already covered is not brought back needlessly: where it fits, what is said about it stays with its first mention.
- **Why:** Joel, saved preference: "you should always be looking to see whether a section should be calling out and linking to another one to avoid duplication, redundancy etc." Joel, 2026-11-23: "didn't you already mention magnesium? is there no way to keep it with the previous mention?"
- **Checked by:** judgment.
- **Stages:** sense
- **Links:** goes with R-anchor-links; goes with R-shared-links-and-passages
- **Replaces:** his saved preferences (second half); audit card C21; "everything about it goes with its first mention" in the fixes brief; lesson bad-trips-2026-11-23i
- **Status:** active
- **Record:** his saved preference; 2026-11-28, audit card C21, approved.

#### R-shared-links-and-passages | Across his Substack, one link per thing and one copy per shared passage
- **Rule:** Whenever an article mentions something he has a reference link for, it links that link; an article that mentions another of his articles links it, and where it speaks of one part of that article, it links that part (the section's anchor), asking him when unsure which part; a passage several articles share is kept once.
- **Why:** Joel, 2026-11-20: "anytime i mention it in any article you already know to link that one, or if any article mentions another, it links that, or if there are things that should be like snippets that are the same in different articles we can store them once rather than twice" Joel, 2026-11-28: "for linking to other substack posts, if i'm specifcally talkinbg about one part of it, link to that part that's relevant (ask if unsure)"
- **Checked by:** judgment.
- **Stages:** sense, record
- **Links:** goes with R-link-not-repeat; goes with R-anchor-links
- **Replaces:** his saved preferences
- **Status:** open question: he is still deciding on a system to track this across the Substack. Until then, the links he has named are used wherever their subject comes up.
- **Record:** his saved preference; 2026-11-28, links to the part meant (his message of 15:23 UTC).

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
- **Rule:** Whether a list stays a list depends on its audience (R-gauge-audience). Where the reader needs to know how to act on each item, or may not know what an item means, each item is unpacked into a particular thing said to this reader. Where they only need the names (fifteen medicines to avoid), it stays a list; don't unpack every list as a routine. His two list paragraphs are examples, not a form.
- **Why:** Joel, 2026-11-07: "high conf human on first try. seems like you didn't even try to make it less like a massive robotic compressed list." Joel, 2026-11-28: "i wouldn't necessarily unpack every list robotically, that could be bloating things obviously like say we have a list of contraindications, we can list 15 meds and pangram is fine with that, no need to unpack each one, but if the list contains things that aren't so obvious and could use explaining, then that's part of the clarifying rule" and "re: compressed, that rule looks too general. it depends on the audience. does the audience need to know how to act on each item? then you can't just use a compressed list. do they know what the items mean? etc."
- **Checked by:** judgment.
- **Stages:** sense, humanize
- **Links:** builds on R-gauge-audience; builds on R-explain-hidden-links; goes with R-lists-not-overfull
- **Replaces:** audit card C13; lessons bad-trips-2026-11-07j, bad-trips-2026-11-12a and f; the list frames in SKILL.md and AGENTS.md; "these six come before any other rewrite"
- **Status:** active
- **Record:** 2026-11-28, audit card C13, approved, with his note (quoted above); made to depend on the audience by his message of 15:23 UTC.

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
- **Checked by:** the linter points at the word; judgment decides.
- **Stages:** sense, humanize
- **Links:** goes with R-few-cautions
- **Replaces:** his saved preferences; tell W127
- **Status:** active
- **Record:** his saved preference.

#### R-model-cautions-checked | A model's caution is checked against his words and its source
- **Rule:** A caution a model wrote is also checked against what Joel himself has said on the subject and against its source. He is asked only when it contradicts those; whether it could hurt someone is not the test (R-few-cautions).
- **Why:** Joel, 2026-11-25: "i do not recommend calling poison control to see about giving charcoal" Joel, 2026-11-28: "there's always something that could hurt a reader."
- **Checked by:** judgment.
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
- **Rule:** Before a science article is humanized, its claims are checked, so the wording isn't worked on twice.
- **Why:** Joel (no date recorded): "the first thing before humanizing a science article is to make sure the science is right"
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
- **Rule:** To reorder an article, first read the contents alone, then the guide and his answers for what each part holds. Ask him, in one message before sorting, only what those leave open. Sort with his heuristics and put the whole proposed order to him once, with a reason for each move and a pick. A section that moves gets its own Pangram check. Fresh readers are tested on the contents ("where would you look first?") only when he asks.
- **Why:** Joel, 2026-11-20: "i want to save those instructions in joel-articles repo so that next time you can do most of the work for me ... if unsure why i picked something you can ask me" Joel, 2026-11-21: "send me any qeustions that you can't find answered in the article"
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
- **Checked by:** the link tools warn about a broken section link.
- **Stages:** sense, record
- **Links:** goes with R-link-not-repeat
- **Replaces:** his saved preferences (first half); lesson toc-2026-11-23
- **Status:** active
- **Record:** his saved preference.

### 1.8 How his fixes differ from my drafts

The ways Joel's fixes read differently from the drafts he fixed, and how the editor uses them.

<!-- include: his_fixes_ways -->

#### R-read-against-his-fixes | The editor reads its own text against his fixes
- **Rule:** Before any check, the editor itself reads its text against his fixes: the ones in this article and any in the repository that could help in this context. A fresh reader before a text's first check is a help whose marks are each judged; it is not a gate rerun on every version. Any such reader runs on the lead's own model. A reading quiz without Pangram is offered only when the editor thinks it would help more than trying first through Pangram.
- **Why:** Joel, 2026-11-12: "have you systematically looked at all of the fixes i've shown you and what are the idfferences in how you write vs how i fix?" Joel, 2026-11-28: "and not just against my own fixes in that article of course but any fixes in the repo that could be useful for that context" and "and quizzes are only offered if you think they would be more helpful than trying first thru pangram"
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

## 3 Passing Pangram

Rules for getting the editor's text to read Human, after it reads well.

### 3.1 Order of work

What comes first when a text has to pass.

#### R-reads-well-first | Sense first, then make it read well, then see whether Pangram agrees
- **Rule:** An article is made to make sense before it is humanized, so a later sense fix doesn't force the humanizing to be done again. To humanize a passage, don't think about Pangram at first: fix it until it reads well and leads the reader on, then check. Before each Pangram try the editor reads its text for sense; a short note of that read for the passage is the record, and no tool refuses a small change, or content Joel gave, for lacking one. Sense and Pangram often agree; where they part, the reader decides (R-never-cut-important).
- **Why:** Joel, saved preference: "in general humanization should happen after the article makes sense, because otherwise we have to fix the sense and then depending how large that fix is, potentially re-humanize again" Joel, 2026-11-21: "my approach requires not even thinking about pangram at first ... once i fully make it look right, then i can chheck if pangram agrees" and "pangram can be fickle so when you're not fully fixed yet you might go back and forth on pangram results" Joel, 2026-11-04: "do we need to devise some kind of making sense protocol rather than attacking this problem case by case perhaps?"
- **Checked by:** judgment, then the Pangram check; the note of the sense read is kept with the record of Pangram checks.
- **Stages:** start, sense, humanize, check
- **Links:** builds on R-payoff-first; goes with R-connect; comes before R-hacks-last; goes with R-keep-strategy
- **Replaces:** audit cards C02, C31; gates E360, E365, E368, E369; the per-sentence receipt in MAKING-SENSE.md; "Each gap gets answered in the draft"; the receipt requirement in the ledger's predict step and on the marking page; "What reads as human to Pangram is what reads easily to his readers" in SKILL.md; his saved preferences
- **Status:** active
- **Record:** 2026-11-28, audit cards C02 and C31, approved, with his notes: C02 "something like this already exists maybe merge"; C31 "can merge with some other rules". The read for sense, sense before humanizing, and reading well before Pangram made one rule.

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
- **Rule:** A window that reads AI, or Human at Low or Medium confidence, is work to do and doesn't count as done; one such reading is enough, with no second check to confirm it. The editor keeps fixing while it is on track. A paragraph of the editor's that is still short of High when its tries are spent stays out of the article and is reported as open work with its link, never as passed; a window reading Medium that is only a heading, a word or a phrase doesn't hold it out, while one with a whole sentence does. Content he approved still goes in at once (R-approved-goes-in), and its paragraph is then open work. Some pieces aren't worth fixing, because Pangram has bugs: a short "Why?" often reads Medium, and such pieces are left. A split at "Dr." may be closed by dropping the title, especially where the person was already introduced with it; that is a hack, so it comes last (R-hacks-last).
- **Why:** Joel, 2026-11-23: "actually i don't like the medium windows ... i often find the medium windows indicate other issues also" Joel (old gate, no date recorded): "if a section reads ai or human low, we don't need to check it again to verify that, we need to fix it" Joel, 2026-11-06: "some things are not worth fixing, pangram has some bugs, like "Why?" often reads as medium, etc." Joel, 2026-11-28: "unless it's just a heading or a word or phrase, but a whole sentence at least yeah that's more important to fix"
- **Checked by:** the record of Pangram checks; the apply gate holds out a paragraph short of High, but for a Medium window that is only a heading, a word or a phrase; judgment on what is still open.
- **Stages:** humanize, check, show
- **Links:** builds on R-record-confidence; goes with R-budget; goes with R-approved-goes-in; goes with R-hacks-last
- **Replaces:** audit card C04; his saved preferences; the apply step's absolute refusal; "put it on the article's later list" in SKILL.md; lessons gut-2026-11-06a, neuro-2026-11-06c, romance-2026-11-23i; audit card OLD-GATE; gates E306, E324
- **Status:** active
- **Record:** 2026-11-28, audit cards C04 and OLD-GATE, approved. The card's "splits at "Dr." are left" (a bare approval) is read with his typed note on C28, which holds over it: the title may be dropped, as a hack, last. Then 2026-11-28, his answers on the open questions (15:23 UTC): approved (it stays out until High), with his note on headings, words and phrases.

#### R-no-hiding-paragraphs | A paragraph that reads AI alone isn't hidden inside a section that passes
- **Rule:** A paragraph that fails Pangram by itself doesn't count as passed because the section around it passes. Nor is a fix checked only beside text that carries it: when a sentence reads below High beside one neighbour and High beside another, its fix is checked beside the neighbour it read weak with, then in its section.
- **Why:** Joel, saved preference: "i think we already have a rule that you can't hide AI paras inside other stuff to get it to pass right?" The second half, where a fix is checked, is the editor's own reading of its record (lesson bad-trips-2026-11-28i), not his words; it adds no check, it says which neighbour the fix's check has.
- **Example:** The bad trips guide's B176 line read High beside the paragraph after it in four checks of four, whatever its wording, and below High beside the paragraph before it in three of three; a fix checked beside the first was called done and read Medium again in the section; checked after the second and in the section, the next fix read High in both, one check each so far; a later check that reads it below High reopens it (lesson bad-trips-2026-11-28i).
- **Checked by:** the record of Pangram checks, which holds each paragraph's own check, and which neighbours each check had.
- **Stages:** check
- **Links:** goes with R-every-window-high; goes with R-stuck-paragraph
- **Replaces:** his saved preferences (first half)
- **Status:** active
- **Record:** his saved preference. Then 2026-11-28, turn 78: where a fix is checked (lesson bad-trips-2026-11-28i, the editor's reading of its own record).

### 3.3 Strategy

How to choose the next try when a text still reads AI.

#### R-start-from-near-miss | After a near miss, start from it and clear up everything unclear
- **Rule:** After a near miss, the next try starts from it and fixes everything in it that a reader could take two ways, however many words that takes. Checking one change at a time is a useful habit for seeing which change moved the reading; no limit on changed words applies.
- **Why:** Joel, 2026-11-19: "i made 2 changes, and i checked each one. each was necessary to get to fully high conf human. first i clarified what "it" was referring to, then i clarified what "too weak" meant" and "i keep giving you the same lessons each time: clarify and make sure everything is explained as soon as possible so that reading more makes sense to do"
- **Checked by:** judgment.
- **Stages:** humanize, check
- **Links:** goes with R-keep-strategy; builds on R-clear-it
- **Replaces:** audit card C01; lesson bad-trips-2026-11-19b; the 20% and 40% refusals in the ledger; "a word or two per check" in AGENTS.md
- **Status:** active
- **Record:** 2026-11-28, audit card C01, approved.

#### R-keep-strategy | Make the next obvious fix, and keep a strategy that is good for the reader
- **Rule:** After an AI read, make the next obvious fix while one exists, whatever the count of reads; nothing forces a panel of readers after a set number of reads. When a fix was clearly good for the reader and Pangram reads worse, keep the same strategy and look for what else is tripping Pangram up. Change strategy when unsure the fix really was good for the reader, or when nothing else tripping Pangram can be found. When no strategy worth a try is left, the paragraph goes to him (R-stuck-paragraph).
- **Why:** Joel, 2026-11-05: "I do what i know works, and if it doesn't fix it, I just try to find the next obvious thing that shoudl work, and nearly every single time, that leads to passing pangram." Joel, 2026-11-28: "occasionally as you see in how i do it, pangram gets worse, but i only change strategy if i feel unsure that my fix was realyl good for the reader. if i'm sure it wa sgood, i keep going on that same strategy and try to find other things that are tripping pangram up before  i re-assess if i should change strat"
- **Checked by:** judgment.
- **Stages:** humanize, check
- **Links:** builds on R-reads-well-first; goes with R-budget; comes before R-stuck-paragraph
- **Replaces:** audit cards C01, C07 (the "latest score is the best" test), C20; gates E346, E361; the panel refusal in the ledger's predict step; for Pangram tries, the switch after tries "fail the same way" in AGENTS.md "Method fit and switching"
- **Status:** active
- **Record:** 2026-11-28, audit cards C01 and C20, approved, with his notes: C01 (quoted above); C20 "this sounds like some other rule you can merge".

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
- **Checked by:** the record of Pangram checks warns when a try has no reason; judgment on going past ten.
- **Stages:** check, record
- **Links:** goes with R-keep-strategy; comes before R-stuck-paragraph
- **Replaces:** audit cards C05, C07; the budget file's six and ten; "six is a hard maximum"; the ledger's "right track" score test; the old gate's two-call budget; his saved preferences
- **Status:** active
- **Record:** 2026-11-28, audit cards C05 and C07, approved, with his notes: C05 quoted above; C07: "maybe merge this with previous? in general merge any rules that could be merged"

#### R-free-route-for-big-checks | A whole or half article is checked the free way
- **Rule:** A whole article, or half of one, is checked through a temporary Substack draft that he runs his Pangram extension on. The paid routes take sections of about five or six paragraphs at most.
- **Why:** Joel, saved preference: "that should be done the free way to not waste my pangram credits" and "we don't do whole article checks with pangram GUI ... you can do a section check in the GUI tho, like 5-6 paragraphs or so"
- **Checked by:** the record of Pangram checks warns just over that size and blocks half an article or more.
- **Stages:** check
- **Links:** goes with R-preview-link; goes with R-run-own-checks
- **Replaces:** audit card C07; gate E218; his saved preferences; the 1,200-word refusal
- **Status:** active
- **Record:** 2026-11-28, audit card C07, approved.

#### R-preview-link | For a Substack check, he gets a link he only has to open
- **Rule:** The lane makes the temporary draft's secret preview link itself and gives it to him with whatever he needs to use it, so all he does is open it and run the check. Once the results are recorded, the lane deletes the drafts it made and says so.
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
- **Checked by:** judgment.
- **Stages:** check
- **Links:** goes with R-free-route-for-big-checks; goes with R-record-confidence
- **Replaces:** gate E356; his saved preferences
- **Status:** active
- **Record:** his saved preference.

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

# From his skill file

## Writing for Pangram: his fixes come first

**Owner rule (Joel, 2026-11-05 23:00 UTC).** After the gut article's term notes and Phase 2 read Human, High once they were written the way he fixes his own windows: "awesome i'm glad you're understanding how to write for pangram finally, make sure that's in the repo for all lanes". What reads as human to Pangram is what reads easily to his readers. Write every new sentence this way, in any lane. On any window below High, make these fixes before any other rewrite (gates E368, E369; the fifth, bad-trips-2026-11-07j; the sixth, bad-trips-2026-11-12a):

1. **The point first.** Each sentence and each paragraph gives its point before anything the reader has to work through: what to do before the study behind it, what a thing does before the details, a section's aim before whose advice it is. A note never sits between a verb and what it acts on. For instructions, the point is the reader's reason in plain words, and then each act is named exactly (E371, the bad trips lane): "They're feeling overwhelmed, so dim the lights, and clear out the extra people around them", not a bare "Dim the lights."; "Ask if they'd like a hand on the shoulder.", not "Ask before touching." A list of signs or checks gets its action before it, in the lead-in, and the paragraph is built around that: his "For the following more serious signs (or if unsure), I'd also call medics:" alone took my Chest Pain list from AI to Human, while the action moved onto checks that already read AI left them AI (bad-trips-2026-11-12h; the linter's O71). Each line of a list is the kind of thing its lead-in says it holds: his one-line fix of a sign of health in my list of warning signs ("are they awake and breathing normally?") took it from AI to mostly Human; and "safe" says how ("If you can safely hold them as they try" for "If it's safe") (bad-trips-2026-11-12i; O72, O73). And every line makes sense to a real reader who knows what they are reading and why, in any article: nothing true anyway of their situation ("Check if their vision has changed" in a guide for someone tripping), nothing they can't tell ("Another seizure starts before they've recovered from the last one"), nothing carried over from another setting or subject ("It's their first seizure"; "kills brain cells after a stroke" in a guide about overdoses), nothing that reads as its opposite at a glance ("it shrank the area of the brain that died" needed "(which is a good thing)"), each checked by a fresh reader with tools/humanization/fit_read_brief.md, told what the text is and who reads it (bad-trips-2026-11-12j, k).
2. **A term is explained once, where it is first used.** Picture a high-school graduate. Enterocytes, zonulin, BPC-157 and FODMAPs get explained; a vitamin doesn't. The explanation goes inside the sentence that first names the term (an appositive, "called X", or a "which" clause). Never a bare "(X)" (E342), and never a sentence after. Make these changes without asking him. Ask only when you can't tell whether such a reader knows the term, or can't explain it without guessing.
3. **Join what belongs together.** Short sentences that carry one thought become one sentence, the way he writes: "it gets converted into alpha-ketoglutarate, or α-KG, which then goes into the citric acid cycle, which is how the mitochondria make their energy."
4. **The plain word.** Never a paraphrase to get past the detector: "converted into", not "turned straight into". His words: "it sounded like ai trying to bypass pangram with a paraphrase that looked strangely out of place."
5. **A long list taken apart.** A sentence that strings category words together ("give away possessions, make a grand purchase, call your ex") reads AI however the words around it change. His fix (bad-trips-2026-11-07j, J69): a condition and a hedged don't ("Until you have slept and eaten, maybe don't ...") over a short list of plain verbs that ends on something from the reader's own life, with a trailing "..." ("confront or accuse that list of people you've been meaning to..."); then "Think twice before ..." with items said the same way ("whatever ridiculous message you're planning on sending", "that revelation you'll forget tomorrow"); and an ending that gives the reader slack ("you can still change your mind the next day"). Measured on his own paragraph: without its jokes (Judge Amos, the BMWs, the 42 seconds) it still reads Human, and with them but in the old one-sentence form it reads AI, so the frame carries it, not the jokes. A firm don't stays firm where someone could get hurt. Every item keeps what the list meant. His words on my tries, which changed everything but the list: "seems like you didn't even try to make it less like a massive robotic compressed list." The same frame with my words, or Codex's, read AI in 13 tries of 13 (`articles/bad-trips/humanize/h31-20261107/RESULTS.md`), and his round-24 frames with my words in 3 of 3, the last written from a fresh reader's list of how his sentences differ from mine (`articles/bad-trips/humanize/h33-20261108/RESULTS.md`), so the frame is necessary, not enough: when it doesn't carry, the stretch goes to him as gate bad-trips-2026-11-07c says.

6. **A firm call-for-help list, his way** (bad-trips-2026-11-12a). The bar first, low, as the reader's own thought ("the moment you think they might hurt themselves or anybody else, get urgent help"); the hesitation that stops people acting, answered in a short line ("It doesn't have to be a proven death wish."); what can actually happen, pictured, ending "etc." ("get lost, hit by a car, drown, fall off a cliff, etc."), not categories ("roads, water, or heights"); one plain word for a cluster ("acting delusional"); the line between normal and danger in an aside ("severe overheating (not just regular sweating)"); the catch-all as the reader's judgment ("if for whatever reason you feel like this is more than you can handle, reach out"); and no reason another one already covers. His version of Risk of Harm read Human, High ([aa15e193](https://www.pangram.com/history/aa15e193-4ea0-43f9-b851-a8aee94d62cc)) where the nine-reason sentence and my three wordings of it, the last after a tell panel, read AI. A diagnostic list (what to check in a medical moment) he says as questions the reader asks of the body, each state with the signs that show it, and what is normal up to a point and when it stops being; every state stays, since "etc." only ends a run of examples of one thing (bad-trips-2026-11-12e). Two small changes of his took it the last steps: "X is a different problem from Y, and both are different from Z" said as what the difference means ("requires different treatment from ..., as would ..."), Mixed to Human; "Slow, shallow breathing" said as "Slow and shallow breathing", Human to High ([his five tries](articles/bad-trips/experiments/t35-answers/JOEL-TRIES-TEACH-ORAL.md); his final, [7e898f05](https://www.pangram.com/history/7e898f05-9c97-4f23-9513-cfca78be8905)). Carried in my words, both shapes read AI in all eight tries in the bad-trips medical part, second tries made from his tries' differences included (`articles/bad-trips/humanize/h44-20261112/RESULTS.md`, `articles/bad-trips/humanize/h45-20261112/RESULTS.md`; bad-trips-2026-11-12f): as with the fifth fix, the frame is necessary, not enough.

**Nothing of mine goes in below Human High, checked by itself** (bad-trips-2026-11-12l; Joel, 2026-11-12 22:34 UTC: "the rule says we can't pass paragraphs that read AI on their own, even if they read well in the section ... i guess you need to stop passing over anything that's not human high because you're not learning"). A paragraph of mine goes into an article only when a check of it by itself (with a neighbour if under 50 words) read Human High in every window; a section check counts only when the paragraph points to something only its section has. A Medium or Low window is mine to fix, not to hand him. `tools/humanization/apply_gate.py` checks it from the ledger, and every apply script calls it.

**Before any check of a text of mine: the read against his fixes** (bad-trips-2026-11-12g; Joel, 2026-11-12 14:45 UTC: "have you systematically looked at all of the fixes i've shown you and what are the idfferences in how you write vs how i fix?"). Read on that day: 112 of his fixes in six lanes, each against the text it replaced, and his teaching tries step by step ([HOW-HE-FIXES.md](articles/bad-trips/humanize/h46-20261112/his-fixes/HOW-HE-FIXES.md)). Eight differences: my drafts compress where he unpacks; build every item the same way where he builds each one differently; correct and contrast where he says the thing; leave who, what and what counts vague (his most common change, 67 of 112); open on a rule or an authority where he opens on what the reader gets, with the reader in it; end on a summing-up where he ends on what to do; keep what is true and useless; join and word the way a model does. Copying what his fixes look like (his questions, his brackets) into sentences that keep these is what failed in my carries, eight tries of eight. So a fresh reader given `tools/humanization/his_fixes_brief.md` marks every sentence of my text that still reads one of these ways, and each mark is a lead the editor judges before the check (rules audit 2026-11-28, card C17: R-read-against-his-fixes, R-flags-are-leads; no receipt is required); the linter fails "different from" said twice in a paragraph (O70) and two correction or contrast frames in one paragraph (O69). His opinions are extra ("you shouldn't need my opinions on stuff in order to pass"): none of the changes his comments say flipped a reading is one.

**Sense first, then Pangram** (bad-trips-2026-11-21d and e; Joel, 2026-11-21 15:57 UTC, after fixing my third try of the serotonin steps himself: "my approach requires not even thinking about pangram at first. i made many attempts that didn't help with pangram, and i kept going in the same direction. my goal is to make it read well and lead on so i'm not wondering all the time why i am reading this. once i fully make it look right, then i can chheck if pangram agrees", and "pangram can be fickle so when you're not fully fixed yet you might go back and forth on pangram results"). Fix a text of mine until it reads right: every sentence says why the reader is reading it, follows from the one before, can be done, is said once, and is right for the case. The fresh reads (needed, against his fixes, fit) run again on each new version, and the check waits until they mark nothing the text hasn't answered. A result on a text that is still being fixed decides nothing. When a text that reads right still reads AI, the next change is what in it still doesn't connect, repeats or isn't right, in the same direction, never a new form for the detector: my three forms of the steps (sentences, a list, first person) read AI nine times of nine, and his one direction read Human High. Ways 13 to 17 of `tools/humanization/his_fixes_brief.md` are what his fix of those steps showed, and the last of them, advice that isn't right here, is one Pangram can't see.

What these fixes did (Pangram 4.1, the web app):

| Before | After |
|---|---|
| The fuels stretch with his joins and payoffs moved up, but still my "turned straight into": [his check "without that change"](https://www.pangram.com/history/4f7cd93f-1216-4535-84ab-db7fc2d4a8b6) | His final version, with "converted into" and the last span's payoff moved up: ["now it's all high conf human"](https://www.pangram.com/history/07ad8c5f-c603-4c23-8577-92c69846e869) |
| "Liposomal first-milking colostrum (esp. ...). Colostrum is the first milk a cow makes after giving birth, and liposomal means it comes in tiny fat bubbles that help you absorb it." [AI-Generated, Medium](https://www.pangram.com/history/02aaf3fa-f757-426f-a6c9-0ee74b8ad0fb) | "Liposomal first-milking colostrum, the first milk a cow makes after giving birth, wrapped in tiny fat bubbles that help you absorb it (esp. ...)" [Human, High](https://www.pangram.com/history/7218250e-561f-4d94-bc78-cbeb42cc7b97) |
| "Zonulin is the molecule released to signal your intestinal tight junctions, the seals between the cells of your gut lining, to open." Human, Medium (same check) | "It's associated clinically with increased levels of zonulin, the molecule released to open your intestinal tight junctions, the seals between the cells of your gut lining." Human, High (same check) |
| "This is Dr. Michael Ruscio (...) and Dr. Mark Pimentel (...): calm the inflammation down and starve the overgrowths, no harsh chemicals." Phase 2: [AI Detected, 65%](https://www.pangram.com/history/de89477f-ceb5-4762-b6d7-87601979e4d7) | "Once the mechanics work, calm the inflammation down and starve the overgrowths, without any harsh chemicals. This one's from Dr. Michael Ruscio (...) and Dr. Mark Pimentel (...)." [Human, High](https://www.pangram.com/history/c7517cd3-0b56-4a28-b2d0-b8c2de287a48) |
| Bad trips guide, his room fixes: "Dim the lights. Clear out the extra people. ..." [read AI](https://www.pangram.com/history/b8ea86d0-bb4f-4b12-a89e-d5e236f2fd0b) | "They're feeling overwhelmed, so dim the lights, and clear out the extra people around them ..." [read Human](https://www.pangram.com/history/26e9138d-9b91-44e0-bb5c-7a21a7e4dddc) |
| Bad trips guide: "Ask before touching." [AI, Medium in its own window](https://www.pangram.com/history/56966df2-d865-4d11-9d6b-cc462568730f) | "Ask if they'd like a hand on the shoulder." [Human, High](https://www.pangram.com/history/a58f9e1b-84a8-4dcb-839b-4eb025987756) |
| Bad trips guide: "Until you have slept and eaten, don't drive, travel, break up, quit your job, confess everything, confront anybody, accuse anybody, send the message, post the revelation, give away possessions, make a grand purchase, call your ex, ..." [AI, 100% after the Human base](https://www.pangram.com/history/173cdc51-97bf-4765-ba5a-87b141a65ca8) | His version: "Until you have slept and eaten, maybe don't drive, travel, break up, make up, quit your job, ... Think twice before sending whatever ridiculous message you're planning on to Judge Amos, ... giving away your BMW, buying a new BMW. ... you can still change your mind the next day." [Human, High](https://www.pangram.com/history/e1537940-bdb9-4b2e-9220-141df65fb47a) |

Which windows to fix (Joel, 2026-11-06, gut-2026-11-06a): a Low window always; a Medium one, try, and if the fixes don't bring it to High, put it on the article's later list with its check, to learn from; Pangram's bugs not at all (a short "Why?" reading Medium, the 1- to 5-word pieces it splits off at "Dr." or "For H."). Before rewriting a window an old check showed, look for a later check of the same words: one that read them Human at Medium or High clears it, and rewriting words that already read High made them read worse in the gut article (gut-2026-11-06c).

Only after these four, rewrite for a missing link (E355), one small fix at a time (E361). When a stretch fails, narrow it to its paragraphs (E343). Check a paragraph with the one it leans on (E349). The tools hold you to it:
- `pangram_ledger.py predict` refuses a text of mine that reworks a sentence which read below High until `--first-fix "payoff: ...; join: ...; plain: ..."` says what each fix did.
- `sense_receipt.py check` refuses a sentence of mine that explains a term after the text has already used it.

## Relational-thought generation for humanization

For Joel humanization generation, do **not** preallocate one sentence per protected function or assign fixed sentence jobs such as `S1=function A, S2=function B...`. That representation itself can create the model-shaped instructional sequence later criticized as one-function-per-sentence marching.

Hold preservation functions outside the prose outline. Give the writer a small interacting thought-world instead: a concrete or playful example, a consequence, self-talk, a parenthetical realization, an ordinary reaction, or another source-grounded move that can carry several functions together. Let later thoughts grow out of, answer, or reinterpret earlier ones. Uneven cadence, parenthetical realizations, cute/interesting examples, and self-talk are available compositional affordances when they arise naturally from the thought; do not require one of each as a checklist.

If owner-help escalation later requires a contemporaneous map, preserve the **actual generative substrate** used while writing. Do not convert that requirement into a pre-writing sentence-job plan. If multiple sentences emerged from one shared example/thought-field, record that shared substrate and each sentence's actual emergence; never fabricate a sentence-specific job after failure.

## Post-generation tell ledger and repair

For humanization work, the Human-facing tell catalog is a **post-generation diagnostic/repair layer**, not a composition checklist.

After literal candidate prose exists and before final detector admission:
1. inspect each material span for current AI-shaped operation/tell risk;
2. record which source-earned Human-facing relations already work and which are missing or misapplied;
3. assign a concrete disposition: KEEP / DELETE / REWRITE / MERGE / SUBORDINATE / MOVE;
4. state the exact positive structural repair while protecting source meaning;
5. execute the repair in Chat;
6. rerun all affected downstream gates because the prose changed.

Do not skip this layer merely because relational-thought generation or independent-reader review already passed. Conversely, do not move the tell ledger upstream into the writer prompt.

A completed tell ledger is **not** a completeness certificate. `No AI-shaped operation identified` means only that the current ledger/reviewer did not identify one.

### Owner-calibrated fresh-context tell loop

During Joel tell calibration, repair already-definite defects before owner QA and do not self-approve from the saturated drafting context.

Before using fresh-model evidence pre-Pangram, apply **`docs/HUMANIZATION-FRESH-CRITIC-GATE.md`**. **This does not replace or shorten the full post-generation tell ledger above.** The complete current tell catalog remains the master checklist: every applicable AI-shaped tell/operation must still be dispositioned on the literal candidate. Follow UDA provider routing: prefer an already-authenticated **provider-native Claude CLI** when it can supply the required Opus model, effort, structured output, freshness, and isolation; otherwise use the authorized OpenRouter fallback. Return one PRESENT / ABSENT / UNCERTAIN row per tell and **no global Human/AI verdict**. Treat PRESENT and UNCERTAIN as unresolved. Do not transfer OpenRouter effort calibration to Claude CLI: calibrate CLI effort separately on the CLI route. Current OpenRouter-only evidence supports xhigh as the API fallback default and max only for decision-changing unresolved/disputed tells. Then use narrow calibrated auditors or direct editorial review to resolve disputed/high-risk tells. A narrow PASS clears only that axis; it cannot clear untested tells elsewhere in the catalog.

After Joel corrects a diagnosis, persist it, update any failed axis control, repair internally, and use a new fresh request on changed bytes. Final unpaid admission remains the complete editorial/cold audit, separately from preservation, architecture, final preservation, and Pangram.

The Inner Child checking RT2 re-audit on 2026-09-21 showed a more basic failure: a paragraph can contain concrete examples, self-talk, fragments, and other Human-looking forms while the **mesoscale semantic staircase remains intact**. The supposed tell-clean diagnostic still had obvious AI-shaped operations: one source function per scene beat, synthetic didactic prop selection, fake-spontaneity markers, generic therapeutic abstraction, and concrete image followed by explanatory aftercare.

Therefore the tell ledger must audit both:
- **local realization** — sentence/phrase tells;
- **paragraph-level function topology** — whether one coherent/cute scene merely skins the same preservation-ledger order.

Do not call a candidate tell-clean merely because Human-facing devices are present. Ask whether the details are causally load-bearing or interchangeable props, whether filler/hesitation is earned or stage-managed, and whether the paragraph still advances each protected function with suspiciously efficient equality.

The current catalog may still be incomplete, but RT2 does **not** establish that; its `tell-clean` premise was false. Keep the paid detector gate separate.

### Fake personal stake and instruction-manual accumulation

Direct owner correction, 2026-09-21:

- In explanatory or therapeutic guide prose, first person is **not** Human-facing merely because it sounds personal. Phrases such as `I care about...`, `I want...`, `I don't want...`, `I'd want to see...`, `that tells me...`, and close variants are AI-shaped when the author's personal preference is not itself relevant to the reader's decision. Ask: **why should the reader care what Joel personally cares/wants here?** If there is no real answer, state the substantive judgment directly.
- This failure can sound oddly arrogant or performatively intimate: the prose inserts the author as an authority/personality where the section is actually giving general guidance.
- A clear direct sentence may be acceptable once. The tell emerges cumulatively when repeated compressed commands, verdicts, questions, or short lessons create an **instruction-manual/listicle cadence**. Audit the passage as a sequence, not merely sentence by sentence.
- `Optimal efficiency` is itself a risk pattern when nearly every sentence cleanly performs one teaching job and then hands off to the next. Humanization must not replace an explicit source checklist with a smoother sequence of maximally efficient mini-lessons.
- Abrupt complication is another risk: a sentence can be substantively correct but still feel model-written when it introduces a new concern with no reader-visible reason for why the topic just changed.
- When a clear AI-written source is better than a supposedly humanized rewrite, **rollback toward the clear source**. Do not preserve a fake-personal, cute, colloquial, or self-conscious repair merely because it contains more Human-looking surface forms. Humanization must improve naturalness without sacrificing clarity, dignity, or rhetorical fit.

When Joel explicitly asks for the tell ledger or tell fixes, show both the literal ledger and the exact integrated result; do not summarize them invisibly.
