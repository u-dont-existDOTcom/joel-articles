"""Hearthwork manuals, marking page 1 (2026-12-18): batch G1 of the group manual (opening and Preface) as Astra
humanized it, with my two reader fixes in, and three cards where its meaning moved from the July manual.
Run from the repository root."""
import hashlib, json, re, sys
sys.path.insert(0, "tools/humanization")
import suggestion_review as sr
A = "articles/hearthwork/"; M = A + "manuals/"
full = open(M + "GROUPS-HUMANIZED.md", encoding="utf-8").read()
s = full.index("<!-- G001 -->"); e = full.index("<!-- G110 -->")
g1 = re.sub(r"<!-- G\d{3} -->\n", "", full[s:e]).strip() + "\n"
PAGE = M + "review/PAGE-G1.md"
open(PAGE, "w", encoding="utf-8").write(g1)
bl = sr.blocks(g1, whole=True)
H = "https://www.pangram.com/history/"
def span(q):
    i, a, b = sr.find_quote(bl, q); return i, {"block": i, "start": a, "end": b}
cards = []
# C1: ZEGG and Tamera
q1 = "I’d be as interested in what’s gone wrong in a community as in what I could learn from it, including in ZEGG and Tamera, whose work with intimacy we’ll get to shortly."
i, sp = span(q1); before = sr.block_text(bl, i)
r1 = "ZEGG and Tamera, whose work with intimacy we’ll get to shortly, have histories of boundary violations and of too much revolving around their founders, and I’d be as interested in what’s gone wrong there as in what I could learn from them."
cards.append({"id": "M1", "type": "meaning", "title": "ZEGG and Tamera: named harms or not", "advice": "leave",
  "approve_label": "put the July claim back", "spans": [sp], "edits": [{"block": i, "before": before, "after": before.replace(q1, r1)}],
  "what": "July said “ZEGG and Tamera have histories of boundary violations and founder-centered culture.” Astra’s version names no harm for them: it says I’d be as interested in what’s gone wrong there as in what I could learn. Approving puts the July claim back, in the wording shown.",
  "why": "It’s a factual claim about two named communities, and I couldn’t find a source that shows boundary violations there. What I did find: Tamera disavowed a 1972 chapter on sadism and masochism by its founder, Dieter Duhm, after a press article in 2025 (https://www.tamera.org/disavowal-statement-1972-sadism-masochism), and ZEGG had public controversy in its early years (https://en.wikipedia.org/wiki/ZEGG_(community)). The finished article also names ZEGG and Tamera only as places we’ve learned from and keeps the harms general (“how charismatic people can take over, cults develop and people get exploited sexually”).",
  "stays": "Astra’s version, which reads Human High alone and in its section",
  "deciding": "whether the manual names boundary violations and founder-centered culture at ZEGG and Tamera",
  "advice_note": "Keep Astra’s version unless you have a source you’d link; if you approve, I’ll check the restored sentence in Pangram before it goes in.",
  "warning": "The restored wording is my draft and isn’t checked in Pangram yet.",
  "found_by": "Claude, reading Astra’s G1 against the July manual",
  "ask_because": "it changes a claim you made about two named communities"})
# C2: discharge without the story
q2 = "So if I’m your counselor and you’d like to spend your whole turn crying and never tell me why, what do I need to know that for?"
i, sp = span(q2); before = sr.block_text(bl, i)
r2 = q2 + " Crying, trembling, breathing, laughing and shaking let your body work through what it’s been holding whether or not you tell anybody the story."
cards.append({"id": "M2", "type": "meaning", "title": "Does the body release stored feeling?", "advice": "leave",
  "approve_label": "put the July claim back", "spans": [sp], "edits": [{"block": i, "before": before, "after": before.replace(q2, r2)}],
  "what": "July said “The body’s recovery processes (crying, trembling, breath, laughter, shaking) release stored emotional material whether or not the cognitive story is shared. Discharge happens through the body, not through narrative.” Astra kept the practice (you can cry your whole turn and never say why) and dropped the claim about how it works. Approving puts the claim back, in the wording shown.",
  "why": "The finished article says RC “never really explained how discharge heals” and puts the healing in how you treat your little one while you cry, so a manual that states the stored-material mechanism as fact would disagree with it. The same claim comes twice more later in the July manual (the session on discharge and the Restorative Circles section), so your answer here decides those too.",
  "stays": "Astra’s version: the practice without the mechanism",
  "deciding": "whether the manual says discharge releases emotional material stored in the body",
  "advice_note": "Keep it out, to match the article; if you approve, I’ll check the restored sentence in Pangram before it goes in.",
  "warning": "The restored sentence is my draft and isn’t checked in Pangram yet.",
  "found_by": "Claude, reading Astra’s G1 against the July manual and the finished article",
  "ask_because": "it changes what you claimed about how discharge works"})
# C3: touch research
i3, sp3 = span("There’s quite a bit of research on how much touch can help with anxiety and depression")
i4, sp4 = span("I wonder how much of the extra risk of dying that goes along with being unmarried, especially for men, has to do with missing that touch, though the marriage figures can’t tell us.")
cards.append({"id": "M3", "type": "research", "title": "The touch research, claimed more carefully", "advice": "ask",
  "question": "The touch passage now claims less than July did, and each claim links its study. Keep it this way?",
  "why": "July said “The research is consistent: touch deprivation in adults is associated with anxiety, depression, elevated cortisol, lowered oxytocin, and chronic stress”, that romantic touch “predicts neuroendocrine health” in ways friends’ touch doesn’t, and that the marriage-mortality gap “suggests men lose more health protection when lacking sustained pair-bond touch.” Astra made each of those one study, with its link, and turned the marriage point into a question, since the mortality figures can’t show that touch is the reason. I checked all five sources: the 2024 meta-analysis of touch interventions (https://pubmed.ncbi.nlm.nih.gov/38589702/); the 2023 everyday-touch study, where more touch went with less cortisol across people and more touch than usual with more oxytocin (https://pmc.ncbi.nlm.nih.gov/articles/PMC10229112/); the older adults’ study, where partner touch went with better neuroendocrine health and touch from other close adults didn’t (https://repository.essex.ac.uk/36626/); the partner massage study, which was of 67 women, so I made the sentence say so (Human High alone, " + H + "e0758b07-82e7-4499-96bf-8882e20eede1, and in its section, " + H + "a7284b63-4d9b-4490-87be-743154b40484); and the marriage meta-analysis, where the extra risk for the unmarried is larger for men (https://link.springer.com/article/10.1186/s41256-020-00133-8).",
  "stays": "the passage as it now reads",
  "advice_note": "I’d keep it: every claim in it now has its study behind it.",
  "spans": [sp3, sp4], "card_after": i4})
R = {"format": "joel-suggestion-review-v1", "review_id": "hearthwork-manuals-g1",
     "title": "Hearthwork group manual, part 1: where the meaning moved",
     "intro": ["GPT 6.3 Astra humanized the opening and Preface of the group manual (110 paragraphs, about 7,800 words). I checked all 101 of its Pangram results: every text matches its paragraph or section and every window reads Human High. I read it as a reader against the July manual and the finished article.",
               "I fixed two things myself and checked each alone and in its section, all Human High: “pretty obnoxious” went back to the July meaning, “can feel pretty forced”, and the partner massage sentence now says the study was of women.",
               "The three cards below are where Astra changed what you claimed. My advice on each is to keep Astra’s version."],
     "git_file": M + "review/REVIEW-G1.html",
     "article": {"file": PAGE, "sha256": hashlib.sha256(g1.encode()).hexdigest()}, "whole": {"file": PAGE, "sha256": hashlib.sha256(g1.encode()).hexdigest()},
     "built": "2026-12-18", "links": {"guide": "https://innerself.love/blog/hearthwork-peer-counseling-manual-for-groups/",
                                      "review": "https://github.com/u-dont-existDOTcom/joel-articles/blob/main/articles/hearthwork/manuals/review/REVIEW-G1.md"},
     "types": {"meaning": {"label": "Meaning", "about": "where the humanized text claims something different from the July manual"},
               "research": {"label": "Research", "about": "a research claim, how strongly it's made and what backs it"}},
     "suggestions": cards}
json.dump(R, open(M + "review/REVIEW-G1.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
out = ["# Hearthwork group manual, part 1: where the meaning moved (2026-12-18)", "",
       "Interactive page: the artifact linked in the chat. Text: [PAGE-G1.md](PAGE-G1.md); whole manual: [GROUPS-HUMANIZED.md](../GROUPS-HUMANIZED.md).", ""] + R["intro"] + [""]
for c in cards:
    out += ["## %s: %s" % (c["id"], c["title"]), ""]
    if c["advice"] == "ask":
        out += ["- **Question:** " + c["question"], "- **Why:** " + c["why"], "- **My advice:** " + c["advice_note"], ""]
    else:
        out += ["- **What:** " + c["what"], "- **If you approve, it reads:** " + c["edits"][0]["after"], "- **Why:** " + c["why"], "- **My advice:** " + c["advice_note"], ""]
open(M + "review/REVIEW-G1.md", "w", encoding="utf-8").write("\n".join(out) + "\n")
print("ok", len(cards), len(bl))
