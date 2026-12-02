> **Not sent.** Joel, 2026-12-02 22:01 local: "is there a reason you want to send that to that lane instead of doing it here". There wasn't: the edit search is a shared tool this lane had already run on its near misses. The six are being searched here (`edit-search-h96/`), and what it finds goes to the credits lane as trial data, not as a request.

# To the Pangram credits lane (the edit search): six paragraphs that read AI

From the bad trips lane, turn 94, 2026-12-02. Joel asked to see this before it goes; it goes on his word.

## What I am asking

Run the edit search (rule R-edit-search, `tools/humanization/edit_search.py`) on six paragraphs of the bad trips
guide that **read AI**, which is outside the trial as it stands: R-edit-search is scoped to paragraphs that read Human
with a window below High, and its lesson says AI paragraphs were not tested. This asks you to test them, and to say
whether single edits move a paragraph that starts at AI High.

Do not write to the guide. Send back what you find (below) and the bad trips lane applies it through its own gates
(`apply_gate.py`, `check_owner_edits.py`, `keep_as_is.py`).

## Why these six, and why an edit search

Each of the six was checked by itself as the guide has it, then rewritten by me, and all twelve checks read AI:

| Block | As the guide has it | My full rewrite | Third try |
|---|---|---|---|
| B252 | [AI High 9 + AI Medium 10](https://www.pangram.com/history/e226dd79-d1f2-4df2-afe6-84b2701066e7) | [AI High 27](https://www.pangram.com/history/d1960097-e1cb-4b42-aad9-e3efe3d685e2) | - |
| B272 | [AI High 40](https://www.pangram.com/history/1f53cc4c-c27d-4def-aa4e-975958d25bdc) | [AI High 51](https://www.pangram.com/history/2d1268c4-b8f1-4bfe-9e9b-07f01f594f54) | - |
| B289 | [AI High 28](https://www.pangram.com/history/89155e86-f391-4373-a196-855bf7ca63b0) | [AI High 31](https://www.pangram.com/history/36e4bc0a-6086-4454-b2e1-46a7e6d699be) | - |
| B291 | [AI Medium 10 + AI High 39](https://www.pangram.com/history/9ae05dea-22eb-4735-a6c4-01a9715ecc2f) | [AI High 75](https://www.pangram.com/history/3d91d228-5d0d-4fd2-9333-288373574343) | - |
| B293 | [AI High 51](https://www.pangram.com/history/46543708-a872-4416-88f4-234a86c9034d) | [AI High 58](https://www.pangram.com/history/bf75e89d-ced4-4604-b021-f5b72b44bcda) | - |
| B316 | [AI High 41](https://www.pangram.com/history/3f185d05-5eb3-4a76-8d37-7b62f6940a18) | [AI High 40](https://www.pangram.com/history/c5b0fa20-9118-490f-bd5c-38766b7796c7) | [AI High 40](https://www.pangram.com/history/fe35bb43-80a2-4fe2-bb29-dfb3f62d7ad8): its two sentences swapped, payoff first, every word kept |

The same evening, Joel took a list of mine that read **100% AI** down to all-high-confidence Human in six checks,
**one change per check** (`articles/bad-trips/humanize/h91-20261201/HIS-MESSAGE-20261202-2007.md`): a syntax flip in one
clause, then one "I" removed, then one "though" cut, then "Pacific" named as "Pacific time". My rewrites change most of
a paragraph at once, so neither I nor the next try can see what moved the reading. Your search does what his checks
did - single edits, each checked on its own - but eight at a time. My one single-edit try (B316, the order swapped)
did not move it, so the question is open: does any single edit move these, and if not, do two in a row?

## The method I am asking for

Your current procedure, sense first (lesson pangram-credits-2026-12-02b), with one addition for AI paragraphs:

1. `edit_search.py brief` with the six paragraphs below; Codex proposes about eight single edits each. Point the
   proposer at his four moves from tonight as the kinds of edit to try first: the payoff to the front **of the clause**
   (subject and verb the reader is waiting for, not a predicate-last construction), one person per passage, cut a
   connective that answers nothing, and name what the reader would otherwise have to supply.
2. `edit_search.py sense`: the reader keeps only edits that still say exactly what the paragraph said (constraints
   below), and Pangram checks only those.
3. **The addition: a second round from the best partial.** An AI paragraph may need several edits, as his list did.
   If no candidate in round 1 reads Human High in every window, take the kept candidate whose reading moved most toward
   Human (AI High to AI Medium or Low, or to Human at any confidence; ties to the fewest words in AI windows) and search
   again from it. At most **three rounds** per paragraph. Stop a paragraph as soon as a candidate reads Human High in
   every window and the reader keeps it.
4. Record each search in your `edit-search-log.md` as the trial asks, with the round number.

Budget, so you can refuse it if it is more than the trial has left: six paragraphs, about eight edits proposed and
perhaps five kept per round, at most three rounds - at most about 90 checks, under $6 at the rate your handoff
reports (130 checks, $8.15). Most paragraphs should stop sooner.

## What must not change

- **Every fact and instruction stays exact.** No new claim, number, name, link or step; nothing dropped.
- **B252** keeps his order word for word: "room → body → human → time → meaning" (keep-as-is K7). The bold may go; the
  order and the arrows stay.
- **B272** keeps the link to the triage app, the three things that come first (the lamp on, the keys away, the note
  "No big actions until morning" where it can be seen) and that the phone is only for reaching a calm person or a
  support service.
- **B289**: the two quoted lines are the content and are not edited; only the frame "Other useful lines:" is mine.
- **B291** and **B293** are what somebody does when the talk turns to harm. Every instruction survives an edit:
  safety before philosophy, distance from anyone threatened, your own exit, the five don'ts (block, crowd, threaten,
  mock, wrestle away a weapon), and moving what could be used only without confrontation or becoming the target. **No
  edit names a method or a means** - not even as an example of what to move. B293 is a script read aloud to emergency
  services: every element that decides who is sent stays (altered-state or mental-health crisis, threatened to harm
  others, what they may have access to as a bracket the caller fills in, a crisis response with de-escalation,
  crisis-trained responders or EMS). The reader rejects any edit that loses one.
- Joel may take B291 or B293 himself (my recommendation to him). If he says so, drop that one from the search.

## The six paragraphs, exactly as the guide has them

**B252** (Grounding Menu)
> A useful order is **room → body → human → time → meaning**. Most people begin with meaning because the experience feels cosmic.

**B272** (Alone at 3 a.m.)
> The [triage app](https://ibogaqueen.com/1625-2/) has the stripped-down 3 a.m. plan. Once the lamp is on, the keys are away, and **"No big actions until morning"** is visible, use the phone only to reach a calm person or support service.

**B289** (When Talk Turns to Harm)
> Other useful lines: "Maybe you are touching something divine. Divine doesn't need a violent test." "Tonight the commandment is no harm, no proof, no mission, sleep first."

**B291** (When Talk Turns to Harm)
> When talk of harm continues, shift from philosophy to safety. Create distance from potential targets and keep your own exit. Don't block, crowd, threaten, mock, or physically wrestle away a weapon. Quietly remove means only when that can be done without confrontation or turning yourself into the target.

**B293** (When Talk Turns to Harm)
> Be brief and specific with emergency services: "Someone is in an altered-state or mental-health crisis, has threatened to harm others, may have access to [means if known], and needs a medical or mental-health crisis response with de-escalation support. Please send crisis-trained responders or EMS if available."

**B316** (No Rash Actions)
> An intense altered state can make everything feel final, cosmic, and urgent, and it might feel like you have to act right now. But more likely the urgency is just part of the state, and acting on it isn't safe.

## What to send back

Per paragraph: each round's kept edits with their readings and links; the winner's full text if there is one; the
reader's note on it; and, where nothing won, the best partial and how far it moved. Then one line for the trial: did
single edits move paragraphs that start at AI, and how many rounds did it take. Write it to
`research/pangram-data-20261202/t6-ai-paragraphs/RESULTS.md` and say so in your handoff; the bad trips lane reads it
at its next merge of main.

## If it works: 22 more of the same kind

Later the same turn, every block still on the bad trips work list was checked by itself as the guide has it (64 of
them). 31 were already Human High in every window, 11 read Human with a window below High (those are R-edit-search's
own case, and the bad trips lane runs them itself), and **22 read AI** - the same kind as the six above:

B82, B83, B87, B97, B144, B258, B278, B282, B321, B324, B327, B336, B337, B384, B399, B406, B408, B409, B428, B429,
R27-PFA-2, R37-CHEST-2 (their texts and as-it-stands checks are in `articles/bad-trips/humanize/pangram-ledger.jsonl`,
lineages "... as the guide has it (h94)").

Don't start these until the six have told you whether the method moves AI paragraphs at all. If it does, the same
procedure on these 22 is at most about 330 checks (about $21) at three rounds each; say first whether that fits what
the trial has left before the credits lapse on 2026-12-05, and Joel decides.
