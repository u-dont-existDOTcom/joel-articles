"""Hearthwork manuals, marking page 4 (2026-12-18): batch G4 of the group manual (Sessions 9-10 and Part 3 through
Digital Hygiene) as Astra humanized it, with my reader fix in, and two cards where its meaning moved from the July
manual. Run from the repo root."""
import hashlib, json, re, sys
sys.path.insert(0, "tools/humanization")
import suggestion_review as sr
A = "articles/hearthwork/"; M = A + "manuals/"
full = open(M + "GROUPS-HUMANIZED.md", encoding="utf-8").read()
s = full.index("<!-- G307 -->"); e = full.index("### Working with Difficult Patterns")
g4 = re.sub(r"<!-- G\d{3} -->\n", "", full[s:e]).strip() + "\n"
PAGE = M + "review/PAGE-G4.md"
open(PAGE, "w", encoding="utf-8").write(g4)
bl = sr.blocks(g4, whole=True)
H = "https://www.pangram.com/history/"
def span(q):
    i, a, b = sr.find_quote(bl, q); return i, {"block": i, "start": a, "end": b}
cards = []
i1, sp1 = span("Of 400 circles surveyed in São Paulo, 93% ended in an agreement.")
i2, sp2 = span("In 2009 when the schools adopted Restorative Circles there was one such arrest, a drop the report puts at 98%.")
i3, sp3 = span("which Mikhail Lyubansky and Dominic Barter published in *Peace Review* in 2011".replace("*", ""))
cards.append({"id": "M8", "type": "research", "title": "The Restorative Circles figures, corrected", "advice": "ask",
  "question": "The Restorative Circles figures now say what the Nesta report counted, and Lyubansky’s first name is corrected. Keep it this way?",
  "why": "July said participants in 400 São Paulo circles “reported 93% satisfaction with outcomes”, that one São Paulo school district saw “a 98% reduction in police visits to schools”, that the work was “rigorously documented and refined over three decades”, that the figures show “what mature implementation produces”, and it named the paper’s author “Marcelo Lyubansky”. I checked the report and the paper. Nesta’s Radical Efficiency (2010) presents ten of the more than 100 cases it examined, Restorative Circles among them, as you said; what it counted was agreements, not satisfaction (“A survey of 400 Restorative Circles in Sao Paulo showed that 93 per cent ended in agreement”), and the 98% was in Campinas, not São Paulo: police visits ending in a student’s arrest and court appearance went from 71 in 2008 to one in 2009 (https://we.riseup.net/assets/139701/NESTA%201-4,%208,%2019,%2041-43.pdf). The paper’s authors are Mikhail Lyubansky and Dominic Barter (Peace Review 23:1, 2011). Astra wrote all of that in, dropped “rigorously documented” and the comparison with court outcomes, and added that the figures alone can’t say how much of the change was the circles.",
  "stays": "the passage as it now reads",
  "advice_note": "I’d keep it: the figures are the report’s own, and they’re still striking.",
  "spans": [sp3, sp1, sp2], "card_after": i2})
j1, tp1 = span("There’s quite a difference between your deciding you don’t want to tell me and my deciding I don’t want to hear it.")
j2, tp2 = span("I think patriarchy, caste and authoritarian rule are terrible answers to some real problems.")
cards.append({"id": "M9", "type": "meaning", "title": "What causes trauma, and where oppression came from", "advice": "ask",
  "question": "Session 9’s link between Restorative Circles and the rest of Hearthwork now leaves out July’s theory of what causes trauma and where oppressive institutions came from. Keep it this way?",
  "why": "July said that “blocking the body’s natural movement is what creates damage, not the original event itself”, that stopping the body “from doing what it knows produces the symptom we then call trauma”, and that “patriarchy, caste, and authoritarian governance often emerged in part as suppression-management for tensions that needed expression rather than control”. Astra kept the link between letting a conflict come out and your right to keep a secret, and your view from the article that patriarchy, caste and authoritarian rule are terrible answers to real problems, but left out the theory of trauma (the same kind of claim as card M2, and July’s line 995 that M2 said it would decide) and the history of where those institutions came from. The article’s own account of patriarchy (that unhealed women can scare men and destabilize the community) is different from July’s suppression-management history.",
  "stays": "the passage as it now reads",
  "advice_note": "I’d keep both out: the trauma theory goes with M2, and the article already gives your account of patriarchy.",
  "spans": [tp1, tp2], "card_after": j2})
R = {"format": "joel-suggestion-review-v1", "review_id": "hearthwork-manuals-g4",
     "title": "Hearthwork group manual, part 4: where the meaning moved",
     "intro": ["GPT 6.3 Astra humanized Sessions 9 and 10 and Part 3 through Digital Hygiene (99 blocks, about 6,500 words): Restorative Circles and mediation, rupture and repair, transference and power, touch, sex and romance, outside helpers, screening, self-containment and digital agreements. I checked all 101 of its final Pangram results: every text matches and every window reads Human High. I read it against the July manual and the finished article.",
               "I fixed one thing myself: in the digital agreements, “I can’t give a shared AI your part of the session and even with my own…” now reads “I can’t give an AI anybody else’s part of the session…”, Human High as a list (" + H + "36476f4c-93bc-44d1-bf87-c02bd322d9c0). Part 3 now uses the six-month gap from the Preface wherever romance comes up, as July’s Preface had it, and adds the Immediate Safety Protocol to the intake screening; neither changes what you said.",
               "The two cards below are where Astra changed what you claimed. My advice on each is to keep Astra’s version."],
     "git_file": M + "review/REVIEW-G4.html",
     "article": {"file": PAGE, "sha256": hashlib.sha256(g4.encode()).hexdigest()}, "whole": {"file": PAGE, "sha256": hashlib.sha256(g4.encode()).hexdigest()},
     "built": "2026-12-18", "links": {"guide": "https://innerself.love/blog/hearthwork-peer-counseling-manual-for-groups/",
                                      "review": "https://github.com/u-dont-existDOTcom/joel-articles/blob/main/articles/hearthwork/manuals/review/REVIEW-G4.md"},
     "types": {"meaning": {"label": "Meaning", "about": "where the humanized text claims something different from the July manual"},
               "research": {"label": "Research", "about": "a research claim, how strongly it's made and what backs it"}},
     "suggestions": cards}
json.dump(R, open(M + "review/REVIEW-G4.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
out = ["# Hearthwork group manual, part 4: where the meaning moved (2026-12-18)", "",
       "Interactive page: the artifact linked in the chat. Text: [PAGE-G4.md](PAGE-G4.md); whole manual: [GROUPS-HUMANIZED.md](../GROUPS-HUMANIZED.md).", ""] + R["intro"] + [""]
for c in cards:
    out += ["## %s: %s" % (c["id"], c["title"]), "", "- **Question:** " + c["question"], "- **Why:** " + c["why"], "- **My advice:** " + c["advice_note"], ""]
open(M + "review/REVIEW-G4.md", "w", encoding="utf-8").write("\n".join(out) + "\n")
print("ok", len(cards), len(bl))
