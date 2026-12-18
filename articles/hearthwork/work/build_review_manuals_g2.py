"""Hearthwork manuals, marking page 2 (2026-12-18): batch G2 of the group manual (Part 1 and Sessions 1-5) as Astra
humanized it, with my reader fix in, and two cards where its meaning moved from the July manual. Run from the repo root."""
import hashlib, json, re, sys
sys.path.insert(0, "tools/humanization")
import suggestion_review as sr
A = "articles/hearthwork/"; M = A + "manuals/"
full = open(M + "GROUPS-HUMANIZED.md", encoding="utf-8").read()
s = full.index("<!-- G111 -->"); e = full.index("### Session 6")
g2 = re.sub(r"<!-- G\d{3} -->\n", "", full[s:e]).strip() + "\n"
PAGE = M + "review/PAGE-G2.md"
open(PAGE, "w", encoding="utf-8").write(g2)
bl = sr.blocks(g2, whole=True)
H = "https://www.pangram.com/history/"
def span(q):
    i, a, b = sr.find_quote(bl, q); return i, {"block": i, "start": a, "end": b}
cards = []
q5 = "Make sure everybody knows what credentials you do and don’t have and that peer counseling isn’t therapy, psychiatric treatment, licensed health care or a substitute for professional mental health care."
i, sp = span(q5); before = sr.block_text(bl, i)
cards.append({"id": "M4", "type": "meaning", "title": "Does the disclaimer protect the coordinator?", "advice": "leave",
  "approve_label": "put the July claim back", "spans": [sp],
  "edits": [{"block": i, "before": before, "after": before.replace(q5, q5 + " Legally, saying so protects whoever’s coordinating.")}],
  "what": "July said “Legally, the disclaimer protects the coordinator and is honest about what credentials are and aren’t held.” Astra kept the honesty about credentials and dropped the legal assurance. Approving puts it back, in the wording shown.",
  "why": "Whether a disclaimer protects anybody depends on where you live and what you’re doing, and the next paragraph already tells anyone teaching an ongoing or paid class to ask a local lawyer what’s regulated and how to adapt the agreement. A flat promise of legal protection could make a coordinator skip that step.",
  "stays": "Astra’s version, which reads Human High alone and in its section",
  "deciding": "whether the manual promises that the disclaimer protects the coordinator legally",
  "advice_note": "Keep it out; if you approve, I’ll check the restored sentence in Pangram before it goes in.",
  "warning": "The restored sentence is my draft and isn’t checked in Pangram yet.",
  "found_by": "Claude, reading Astra’s G2 against the July manual (Astra’s review named the cut)",
  "ask_because": "it drops a claim you made about legal protection"})
i1, sp1 = span("What interests me about Bruce Ecker’s work in Coherence Therapy is the possibility of changing what I learned in the first place")
i2, sp2 = span("Under some circumstances when an old emotional memory comes up again it can change over the next several hours before it gets stored again.")
i3, sp3 = span("How would you know just from seeing somebody shake whether any of that was going on?")
cards.append({"id": "M5", "type": "research", "title": "Memory reconsolidation, claimed more carefully", "advice": "ask",
  "question": "The memory reconsolidation passage now offers it as a possibility instead of a proven mechanism. Keep it this way?",
  "why": "July said old emotional learnings “can be permanently overwritten rather than coped with”, that when one is reactivated there’s “a several-hour window” in which a contradicting experience rewrites it (“The juxtaposition does the rewriting”), that “most therapy” only helps you cope, and that several practices in the manual use the mechanism. Astra kept Bruce Ecker, Coherence Therapy, the several hours, the three steps and your unlovable and abandonment examples, but made the change something that can happen “under some circumstances”, dropped the line about most therapy, and added that you can’t tell from watching somebody shake whether it’s happening. That matches where the research is: a review in Psychological Bulletin (Elsey, van Ast and Kindt, 2018) calls reconsolidation “a viable but hotly contested explanation” for some changes in memory (https://pure.uva.nl/ws/files/46729965/Chapter_5.pdf), and the same lab later failed to replicate one of its own human results (https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8831535/).",
  "stays": "the passage as it now reads",
  "advice_note": "I’d keep it: it keeps the teaching and doesn’t promise more than the research shows.",
  "spans": [sp1, sp2, sp3], "card_after": i3})
R = {"format": "joel-suggestion-review-v1", "review_id": "hearthwork-manuals-g2",
     "title": "Hearthwork group manual, part 2: where the meaning moved",
     "intro": ["GPT 6.3 Astra humanized Part 1 and Sessions 1 to 5 of the group manual (99 blocks, about 5,800 words). I checked all 97 of its final Pangram results: every text matches its paragraph or section and every window reads Human High. I read it as a reader against the July manual and the finished article.",
               "I fixed two things myself and checked each alone and in its section, all Human High: Tier 4 now opens “That’s for when somebody’s actively considering suicide…”, so the list reads as the cases it covers (" + H + "12565b04-4226-4efd-8bb5-3a4c3c40b5d1), and in part 1 the locator question is now the one Session 5 asks, child, adult or something in between, where Astra had glossed it as asking where in your body you feel something (" + H + "2f7e723c-00a7-4f78-b67a-fc64616db628). July’s “The aim is to deny the depth of the work but to decline to claim the authority of a clinical relationship” was missing a “not”; Astra wrote what the sentence meant.",
               "Where Astra followed the finished article (borrowed adulthood, the guards, no categorical claims about big and small releases, the story optional as on card M2), there’s no card. The two cards below are where it changed what you claimed. My advice on each is to keep Astra’s version."],
     "git_file": M + "review/REVIEW-G2.html",
     "article": {"file": PAGE, "sha256": hashlib.sha256(g2.encode()).hexdigest()}, "whole": {"file": PAGE, "sha256": hashlib.sha256(g2.encode()).hexdigest()},
     "built": "2026-12-18", "links": {"guide": "https://innerself.love/blog/hearthwork-peer-counseling-manual-for-groups/",
                                      "review": "https://github.com/u-dont-existDOTcom/joel-articles/blob/main/articles/hearthwork/manuals/review/REVIEW-G2.md"},
     "types": {"meaning": {"label": "Meaning", "about": "where the humanized text claims something different from the July manual"},
               "research": {"label": "Research", "about": "a research claim, how strongly it's made and what backs it"}},
     "suggestions": cards}
json.dump(R, open(M + "review/REVIEW-G2.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
out = ["# Hearthwork group manual, part 2: where the meaning moved (2026-12-18)", "",
       "Interactive page: the artifact linked in the chat. Text: [PAGE-G2.md](PAGE-G2.md); whole manual: [GROUPS-HUMANIZED.md](../GROUPS-HUMANIZED.md).", ""] + R["intro"] + [""]
for c in cards:
    out += ["## %s: %s" % (c["id"], c["title"]), ""]
    if c["advice"] == "ask":
        out += ["- **Question:** " + c["question"], "- **Why:** " + c["why"], "- **My advice:** " + c["advice_note"], ""]
    else:
        out += ["- **What:** " + c["what"], "- **If you approve, it reads:** " + c["edits"][0]["after"], "- **Why:** " + c["why"], "- **My advice:** " + c["advice_note"], ""]
open(M + "review/REVIEW-G2.md", "w", encoding="utf-8").write("\n".join(out) + "\n")
print("ok", len(cards), len(bl))
