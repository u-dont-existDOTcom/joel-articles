"""Hearthwork manuals, marking page 3 (2026-12-18): batch G3 of the group manual (Sessions 6-8) as Astra humanized it,
with my reader fixes in, and two cards where its meaning moved from the July manual. Run from the repo root."""
import hashlib, json, re, sys
sys.path.insert(0, "tools/humanization")
import suggestion_review as sr
A = "articles/hearthwork/"; M = A + "manuals/"
full = open(M + "GROUPS-HUMANIZED.md", encoding="utf-8").read()
s = full.index("<!-- G210 -->"); e = full.index("### Session 9")
g3 = re.sub(r"<!-- G\d{3} -->\n", "", full[s:e]).strip() + "\n"
PAGE = M + "review/PAGE-G3.md"
open(PAGE, "w", encoding="utf-8").write(g3)
bl = sr.blocks(g3, whole=True)
H = "https://www.pangram.com/history/"
def span(q):
    i, a, b = sr.find_quote(bl, q); return i, {"block": i, "start": a, "end": b}
cards = []
i1, sp1 = span("If nobody did you might still have a hard time feeling safe in your body.")
i2, sp2 = span("The research on anxiety and avoidance in couples is about romantic partners. Here’s how I’d apply some of it to reparenting.")
i3, sp3 = span("I imagine you’d have a much easier time giving your little one the kind of attention you’d gotten used to getting from a partner or a therapist or maybe even from years of taking turns with a good peer counselor.")
cards.append({"id": "M6", "type": "research", "title": "The four ages and attachment styles, claimed more carefully", "advice": "ask",
  "question": "The four ages and the attachment styles now read as possibilities and as your way of applying couples research, instead of findings. Keep it this way?",
  "why": "July said “The infant who wasn’t held learns the body isn’t safe” and gave each of the four ages a lesson it learns, said “Attachment research maps this fairly well” and that an intervention that helps one type “retraumatizes another”, and called earned security “the attachment style that makes reparenting easiest”. Astra made the ages things that might happen (“If nobody did you might still have a hard time feeling safe in your body”), said the research it links is about couples and that applying it to reparenting is yours, and made the earned-security line “I imagine”. I checked the three sources: the anxiety-and-avoidance paper is about romantic partners (“Partner Buffering of Attachment Insecurity”, 2014, https://pmc.ncbi.nlm.nih.gov/articles/PMC4157676/); the disorganized-attachment paper warns against misreading the classification (https://pmc.ncbi.nlm.nih.gov/articles/PMC5641982/); and the earned-security study interviewed 15 women and 5 men about how they got there and pointed to a trauma-trained clinician as a surrogate attachment figure, so taking turns with a peer counselor is your extension of it (https://scholarsarchive.byu.edu/facpub/4181).",
  "stays": "the passage as it now reads",
  "advice_note": "I’d keep it: the teaching and your examples stay, and nothing claims more than the studies found.",
  "spans": [sp1, sp2, sp3], "card_after": i3})
j1, tp1 = span("Sometimes what looks like anger is the beginning of seeing clearly how much harm somebody did you and grieving over it.")
j2, tp2 = span("In the course of grieving for your little one you may find yourself understanding quite a bit about how people pass on what was done to them.")
cards.append({"id": "M7", "type": "meaning", "title": "Grief under the anger, and where forgiveness comes from", "advice": "ask",
  "question": "The grief section now says anger is sometimes the start of grief, without July’s claims about the nervous system or forgiveness coming naturally. Keep it this way?",
  "why": "July said “When clear-seeing is allowed, what comes up is usually not sustained anger. It’s grief”, that “the nervous system softens after this in a way it doesn’t soften after anger”, and that the wisdom left afterward “naturally produces the forgiveness described in the next section”. Astra kept the point that working yourself into a rage or making anger your identity isn’t the aim, and the grief that can take many sessions, but made it “Sometimes what looks like anger is the beginning of seeing clearly…”, dropped the nervous-system comparison (the same kind of physiological claim as card M2), and said you may come to understand how people pass on what was done to them. Your forgiveness section, from the article, still says you’ll eventually have to forgive to heal and that nobody can do it on a schedule.",
  "stays": "the passage as it now reads",
  "advice_note": "I’d keep it, to match the article and card M2; if you’d rather keep July’s “usually not sustained anger. It’s grief”, say so and I’ll put that back without the nervous-system line.",
  "spans": [tp1, tp2], "card_after": j2})
R = {"format": "joel-suggestion-review-v1", "review_id": "hearthwork-manuals-g3",
     "title": "Hearthwork group manual, part 3: where the meaning moved",
     "intro": ["GPT 6.3 Astra humanized Sessions 6 to 8 of the group manual (97 blocks, about 6,000 words): meeting your little one, borrowed adulthood, the four ages, attachment, identity and differentiation, the Guide, play, grief and forgiveness, Focusing and the Clearness Committee. I checked all 94 of its final Pangram results: every text matches and every window reads Human High. I read it against the July manual and the finished article.",
               "I fixed four things myself, each Human High alone and in its section: “till you were blue in the face” (already in Session 4) is now “all day long”; the locator and four-ages paragraph no longer uses “three” for both the three jobs and the three ages (" + H + "cd57b829-2352-4349-b4c0-bc436820ea8f); “they still have to answer for it, legally too” is now “in court if it comes to that”, as July had legal consequences only as a possibility (" + H + "cd5b370a-7795-4c9c-8af3-446095b6e718); and the Clearness Committee paragraph now says who thanks whom (" + H + "a608dcb5-57e4-4fae-9f8d-624e3793518d).",
               "Where Astra followed the article (the Guide for “Leader, Guide or Guru”, the guards, forgiveness as the finished article has it), there’s no card. The two cards below are where it changed what you claimed. My advice on each is to keep Astra’s version."],
     "git_file": M + "review/REVIEW-G3.html",
     "article": {"file": PAGE, "sha256": hashlib.sha256(g3.encode()).hexdigest()}, "whole": {"file": PAGE, "sha256": hashlib.sha256(g3.encode()).hexdigest()},
     "built": "2026-12-18", "links": {"guide": "https://innerself.love/blog/hearthwork-peer-counseling-manual-for-groups/",
                                      "review": "https://github.com/u-dont-existDOTcom/joel-articles/blob/main/articles/hearthwork/manuals/review/REVIEW-G3.md"},
     "types": {"meaning": {"label": "Meaning", "about": "where the humanized text claims something different from the July manual"},
               "research": {"label": "Research", "about": "a research claim, how strongly it's made and what backs it"}},
     "suggestions": cards}
json.dump(R, open(M + "review/REVIEW-G3.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
out = ["# Hearthwork group manual, part 3: where the meaning moved (2026-12-18)", "",
       "Interactive page: the artifact linked in the chat. Text: [PAGE-G3.md](PAGE-G3.md); whole manual: [GROUPS-HUMANIZED.md](../GROUPS-HUMANIZED.md).", ""] + R["intro"] + [""]
for c in cards:
    out += ["## %s: %s" % (c["id"], c["title"]), "", "- **Question:** " + c["question"], "- **Why:** " + c["why"], "- **My advice:** " + c["advice_note"], ""]
open(M + "review/REVIEW-G3.md", "w", encoding="utf-8").write("\n".join(out) + "\n")
print("ok", len(cards), len(bl))
