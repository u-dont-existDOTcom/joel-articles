"""Hearthwork manuals, marking page 5 (2026-12-18): batch G5 of the group manual (the rest of Part 3 and Part 4) as
Astra humanized it, with my reader fix in, a card where its meaning moved and a question only Joel can answer.
Run from the repo root."""
import hashlib, json, re, sys
sys.path.insert(0, "tools/humanization")
import suggestion_review as sr
A = "articles/hearthwork/"; M = A + "manuals/"
full = open(M + "GROUPS-HUMANIZED.md", encoding="utf-8").read()
s = full.index("<!-- G406 -->"); e = full.index("## Part 5: Appendices")
g5 = re.sub(r"<!-- G\d{3} -->\n", "", full[s:e]).strip() + "\n"
PAGE = M + "review/PAGE-G5.md"
open(PAGE, "w", encoding="utf-8").write(g5)
bl = sr.blocks(g5, whole=True)
H = "https://www.pangram.com/history/"
def span(q):
    i, a, b = sr.find_quote(bl, q); return i, {"block": i, "start": a, "end": b}
cards = []
i1, sp1 = span("Two people who’ve taught Forum in the US had a disagreement worth reading")
i2, sp2 = span("they went looking into their own Celtic and Nordic ancestry. They say they deliberately avoided borrowing from particular Indigenous lineages.")
i3, sp3 = span("I’d be interested in how people at Kufunda in Zimbabwe have made use of the Art of Hosting alongside their own ways of meeting.")
cards.append({"id": "M10", "type": "research", "title": "Forum in the US, the Circle Way and Kufunda, as their own people tell it", "advice": "ask",
  "question": "What the manual says about Forum in the US, the Circle Way’s roots and Kufunda now follows those groups’ own accounts. Keep it this way?",
  "why": "July said “the American adaptation has often produced an addictive ‘workshop high’ that feels powerful in the moment but doesn’t translate into actual change”, that the Circle Way came “from North American indigenous and European threads”, and that Kufunda integrated the Art of Hosting “with indigenous African practice”. Astra checked each. The workshop-high critique comes from a published exchange between two US Forum teachers, Teryani and Sarah Taub, who disagree about how much it has to do with Forum itself (https://geo.coop/story/reflections-zegg-forum-us); the manual now points to that exchange instead of saying it as fact. The Circle Way’s own lineage page says its founders, Christina Baldwin and Ann Linnea, looked into “their own Celtic and Nordic lineages” and “didn’t draw from particular lineages from Indigenous peoples” (https://thecircleway.squarespace.com/lineage). Kufunda is described from its own page. The cautions about Forum (attachment and romance stirred up, performing vulnerability, charismatic facilitators, catharsis mistaken for change, the group claiming to know the truth about you) all stay.",
  "stays": "the passages as they now read",
  "advice_note": "I’d keep it: each group is described the way it describes itself, and your cautions about Forum are all still there.",
  "spans": [sp1, sp2, sp3], "card_after": i3})
j1, tp1 = span("Take that through the grievance protocol in Appendix I")
cards.append({"id": "M11", "type": "question", "title": "Who looks into a serious complaint about another participant?", "advice": "ask",
  "question": "When someone says another participant (not the coordinator) did them serious harm, who should receive it, look into it and see that it gets answered?",
  "why": "July sends a serious allegation against a named participant to the grievance protocol in Appendix I, but that template only says what to do about a coordinator: a small rotating committee of participants and the named outside peers, with the coordinator off the committee. Astra kept July’s route and flagged the gap; Appendix I is in the next batch, so your answer can go straight into it. My suggestion, if it fits how you see it: the same committee and outside peers handle it, the person complained about is never on it, and the coordinator can sit on it unless they’re close to either person.",
  "stays": "July’s route to Appendix I, as it reads now",
  "advice_note": "Write your answer in the box; I’ll put it into Appendix I in the next batch.",
  "spans": [tp1], "card_after": j1})
R = {"format": "joel-suggestion-review-v1", "review_id": "hearthwork-manuals-g5",
     "title": "Hearthwork group manual, part 5: where the meaning moved",
     "intro": ["GPT 6.3 Astra humanized the rest of Part 3 and all of Part 4 (128 blocks, about 7,800 words): difficult patterns, memory, substances and psychedelics, coercive control, the Immediate Safety Protocol, who can coordinate, exit rights and accountability, and the extended practices. I checked all 118 of its final Pangram results: every text matches and every window reads Human High. I read the Immediate Safety Protocol step by step against yours: all seven steps are there in order, with every condition and your four questions word for word.",
               "I fixed one thing myself: the Forum paragraph opened with “the people in the circle leave you all that room in the middle”, before saying Forum happens around an open space; it now says that first (Human High alone, " + H + "d2b0f207-7603-44d3-852e-80d6a04cb8d1, and in its section, " + H + "1f18fe5e-0395-4628-8d6e-ff7b34c9c5f4).",
               "Where Astra followed the article (RC’s concentration of power, recurring abuses in healing communities, no claims about stored material or blocked movement), there’s no card. Below are one card where it changed what you claimed and one question only you can answer."],
     "git_file": M + "review/REVIEW-G5.html",
     "article": {"file": PAGE, "sha256": hashlib.sha256(g5.encode()).hexdigest()}, "whole": {"file": PAGE, "sha256": hashlib.sha256(g5.encode()).hexdigest()},
     "built": "2026-12-18", "links": {"guide": "https://innerself.love/blog/hearthwork-peer-counseling-manual-for-groups/",
                                      "review": "https://github.com/u-dont-existDOTcom/joel-articles/blob/main/articles/hearthwork/manuals/review/REVIEW-G5.md"},
     "types": {"research": {"label": "Research", "about": "a research claim, how strongly it's made and what backs it"},
               "question": {"label": "Question", "about": "something only you can decide"}},
     "suggestions": cards}
json.dump(R, open(M + "review/REVIEW-G5.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
out = ["# Hearthwork group manual, part 5: where the meaning moved (2026-12-18)", "",
       "Interactive page: the artifact linked in the chat. Text: [PAGE-G5.md](PAGE-G5.md); whole manual: [GROUPS-HUMANIZED.md](../GROUPS-HUMANIZED.md).", ""] + R["intro"] + [""]
for c in cards:
    out += ["## %s: %s" % (c["id"], c["title"]), "", "- **Question:** " + c["question"], "- **Why:** " + c["why"], "- **My advice:** " + c["advice_note"], ""]
open(M + "review/REVIEW-G5.md", "w", encoding="utf-8").write("\n".join(out) + "\n")
print("ok", len(cards), len(bl))
