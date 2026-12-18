"""Hearthwork manuals, marking page 6 (2026-12-18): batch G6 of the group manual (Part 5, the appendices and the closing)
as Astra humanized it, with ten lists and templates still below Human High (Pangram's web credits ran out), one card
where its meaning moved and three questions only Joel can answer. Run from the repo root."""
import hashlib, json, re, sys
sys.path.insert(0, "tools/humanization")
import suggestion_review as sr
A = "articles/hearthwork/"; M = A + "manuals/"
full = open(M + "GROUPS-HUMANIZED.md", encoding="utf-8").read()
s = full.index("<!-- G534 -->")
g6 = re.sub(r"<!-- G\d{3} -->\n", "", full[s:]).strip() + "\n"
PAGE = M + "review/PAGE-G6.md"
open(PAGE, "w", encoding="utf-8").write(g6)
bl = sr.blocks(g6, whole=True)
def span(q):
    i, a, b = sr.find_quote(bl, q); return i, {"block": i, "start": a, "end": b}
cards = []
i1, sp1 = span("I can see you now, little one, and I know what you’ve been through.")
before = sr.block_text(bl, i1)
cards.append({"id": "M12", "type": "meaning", "title": "The Vow: “what happened to you” or “what you’ve been through”", "advice": "leave",
  "approve_label": "put “I know what happened to you” back", "spans": [sp1],
  "edits": [{"block": i1, "before": before, "after": before.replace("I know what you’ve been through", "I know what happened to you")}],
  "what": "Your July Vow template says “I see you. I know what happened to you.” Astra’s longer Vow says “I can see you now, little one, and I know what you’ve been through.” Approving puts the July line back.",
  "why": "Astra’s reason: the Memory section (G421–G427) asks counselors not to settle what happened, and “I know what happened to you” could be read as the adult vouching for a particular memory, where “what you’ve been through” speaks to the suffering without naming an event. Your template also says “Adapt the words. The form matters more than the wording.” Either way the Vow keeps all its promises: seeing, not your fault, staying, protecting, guiding, rest, love and coming back.",
  "stays": "Astra’s line; this whole Vow still reads below Human High, so it gets another try when Pangram credits are back",
  "deciding": "which words the adult uses about the past in the longer Vow",
  "advice_note": "I’d keep Astra’s: it fits the Memory section, and it’s your template’s own invitation to adapt the words.",
  "found_by": "Astra’s G6 review; Claude checked it against July line 2072",
  "ask_because": "it changes a line of the Vow template in the July manual, which may be words you chose"})
j1, tp1 = span("I’d also want to know about Spirit Rock’s decision that year")
cards.append({"id": "M13", "type": "research", "title": "Refuge Recovery, Recovery Dharma and Noah Levine", "advice": "ask",
  "question": "The recovery resources now say what happened between Refuge Recovery, Recovery Dharma and Noah Levine, with sources, instead of July’s “successor to Refuge Recovery” and “founder misconduct issues”. Keep it this way?",
  "why": "July listed Recovery Dharma as the “successor to Refuge Recovery” and mentioned “founder misconduct issues”. Astra wrote that both still hold meetings, that they went their separate ways in 2019 with Recovery Dharma run by its peers, and that Spirit Rock withdrew Noah Levine’s authorization to teach that year after looking into allegations of sexual misconduct, which he denied. I checked each: Spirit Rock’s Ethics and Reconciliation Council withdrew his authorization on 20 February 2019 after its own investigation (https://tricycle.org/article/sakyong-levine-teaching/); Levine denied the allegations (https://tricycle.org/against-the-stream-closes-doors/); and Refuge Recovery’s board and Levine settled in July 2019, Refuge Recovery World Services continuing with Levine and Recovery Dharma forming as a peer-led organization (https://recoverydharma.org/joint-statement-july-2019/).",
  "stays": "the entry as it now reads",
  "advice_note": "I’d keep it: it’s accurate, it names both groups fairly, and it tells a reader what they’d want to know before choosing.",
  "spans": [tp1], "card_after": j1})
k1, up1 = span("I won’t record sessions in sound or video, take screenshots, turn on AI notes or transcription or give an AI anybody else’s part of a session.")
cards.append({"id": "M14", "type": "question", "title": "Recording: never, or only with everyone’s written yes?", "advice": "ask",
  "question": "Should the agreements forbid recording sessions outright, as your July templates do, or allow it with an explicit written yes from everyone, as the Digital Hygiene section (G402) does?",
  "why": "Your July participant agreement, the informal agreement and the remote-meeting rules all say no recording at all, and Astra kept that. The Digital Hygiene section in Part 3, from your July text too, says you need an explicit yes in writing from every one of us to record audio or video or take a screenshot of a session. The manual should say one thing. My suggestion: keep the outright ban in the agreements and change G402 to match, since a peer group has no good way to store recordings safely, unless you want the exception for a reason I don’t know.",
  "stays": "both rules, as they read now",
  "advice_note": "Write which rule you want; I’ll make the other place match.",
  "spans": [up1], "card_after": k1})
l1, vp1 = span("Anybody I’ve named, coordinator or participant, gets a chance to answer then and there, with those same protections.")
cards.append({"id": "M15", "type": "question", "title": "Answering an anonymous note without giving anyone away", "advice": "ask",
  "question": "When an anonymous note is about someone in the circle, how should they get their chance to answer in circle without the reading giving them, or the writer, away?",
  "why": "Your July feedback rules give anybody named in a note the chance to answer in the same circle. The keeper rule in Part 3 (G473) has names and identifying details taken out before a note is read. If the person’s name has been taken out, offering them the chance to answer in front of everyone can itself show who the note was about. Astra kept both rules and flagged that the manual doesn’t yet say how to do both. One way: the keeper reads the note with names removed, and afterwards tells the person privately that a note concerned them, so they can choose to answer in circle in their own words or not at all.",
  "stays": "both rules, as they read now",
  "advice_note": "Say how you’d like it handled; I’ll write it into the feedback rules.",
  "spans": [vp1], "card_after": l1})
R = {"format": "joel-suggestion-review-v1", "review_id": "hearthwork-manuals-g6",
     "title": "Hearthwork group manual, part 6: the appendices",
     "intro": ["GPT 6.3 Astra humanized Part 5, the appendices and your closing (125 blocks, about 7,000 words): the prompt cards, the Vow, schedules, resource lists, the toolkit, the skill levels, the agreements and intake form, anonymous feedback, the grievance procedure and the practice cards. I checked all 69 of its final Pangram results against their text: every one matches. 59 read Human High in every window.",
               "Ten lists and templates still read below High (G540, G586, G608, G611, G613, G618, G624, G641, G647 and the longer Vow, G651), six of them AI High: Pangram’s web app ran out of credits partway through, and it showed 0 credits left on your account when I looked at 09:33 UTC. They’re mine and Astra’s to fix once there are credits again; none of them is on a card.",
               "The grievance procedure (Appendix I) has a marked placeholder for your answer on card M11. Below are one card where Astra changed a line of the July Vow, one where it corrected a resource entry, and two questions where the manual says two different things and only you can choose."],
     "git_file": M + "review/REVIEW-G6.html",
     "article": {"file": PAGE, "sha256": hashlib.sha256(g6.encode()).hexdigest()}, "whole": {"file": PAGE, "sha256": hashlib.sha256(g6.encode()).hexdigest()},
     "built": "2026-12-18", "links": {"guide": "https://innerself.love/blog/hearthwork-peer-counseling-manual-for-groups/",
                                      "review": "https://github.com/u-dont-existDOTcom/joel-articles/blob/main/articles/hearthwork/manuals/review/REVIEW-G6.md"},
     "types": {"meaning": {"label": "Meaning", "about": "where the humanized text says something different from the July manual"},
               "research": {"label": "Research", "about": "a factual claim, how strongly it's made and what backs it"},
               "question": {"label": "Question", "about": "something only you can decide"}},
     "suggestions": cards}
json.dump(R, open(M + "review/REVIEW-G6.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
out = ["# Hearthwork group manual, part 6: the appendices (2026-12-18)", "",
       "Interactive page: the artifact linked in the chat. Text: [PAGE-G6.md](PAGE-G6.md); whole manual: [GROUPS-HUMANIZED.md](../GROUPS-HUMANIZED.md).", ""] + R["intro"] + [""]
for c in cards:
    out += ["## %s: %s" % (c["id"], c["title"]), ""]
    if c["advice"] == "ask":
        out += ["- **Question:** " + c["question"], "- **Why:** " + c["why"], "- **My advice:** " + c["advice_note"], ""]
    else:
        out += ["- **What:** " + c["what"], "- **Why:** " + c["why"], "- **My advice:** " + c["advice_note"], ""]
open(M + "review/REVIEW-G6.md", "w", encoding="utf-8").write("\n".join(out) + "\n")
print("ok", len(cards), len(bl))
