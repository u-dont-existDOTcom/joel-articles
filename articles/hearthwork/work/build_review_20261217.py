"""Hearthwork marking page 12 of 2026-12-17: slips the word-for-sense read found in his own words, each with the
smallest fix, tested alone in Pangram. Run from the repository root."""
import hashlib, json, sys
sys.path.insert(0, "tools/humanization")
import suggestion_review as sr
A = "articles/hearthwork/"; ART = A + "HUMANIZED-SO-FAR.md"
md = open(ART, encoding="utf-8").read(); bl = sr.blocks(md, whole=True)
H = "https://www.pangram.com/history/"
S = json.load(open(A + "checks/sense-20261217/HIS-SLIPS.json", encoding="utf-8"))
S["fixes"]["B058"] = [["Those cultures also lacked the knowledge", "Those cultures lacked the knowledge"]]
LINK = {"B015": "d126ac64-096b-4ef7-9a01-5a0b0cd9e33c", "B015c": "d7d2716c-2218-45d8-a4b7-adcbcb51f966",
        "B016": "1fa39723-41aa-4b89-b4f9-e6eb0aa22d06", "B022": "60522513-c6aa-464e-9779-b7204ec0ce94",
        "B042": "45bf78c3-5ed3-440e-8cfd-43919f7feb65", "B046": "068c58ae-42c7-4ff2-bbb4-91eadb91ba0f",
        "B058": "204d9e19-8317-402c-a523-23720ba0d722"}
READ = {"B015": "Human High 132 (the list label “1.” reads Medium, as one-word labels do)", "B015c": "Human High 76",
        "B016": "Human High 114 (the list label “2.” reads Medium)", "B022": "Human High 129", "B042": "Human High 144",
        "B046": "Human High 118", "B058": "Human High 85; dropping “as well” instead read Medium 35 (" + H + "6dc0358d-ae76-4502-b80a-e8573ddc80de)"}
WHERE = {"B015": "your answer on page 2", "B015c": "your answer on page 2", "B016": "your answer on page 2",
         "B022": "your version on card T3", "B042": "your version on card T10", "B046": "your version on card T12",
         "B058": "your version on card T13"}
TITLE = {"B015": "“recommend them to a group”", "B015c": "“generally” twice", "B016": "Where “forever” goes",
         "B022": "“as silly as”, “Kindergarten”", "B042": "“toss up”, “average similarities”", "B046": "“overarching clout”",
         "B058": "“also … as well”"}
WHY = {"B015": "the read: “recommend them to a group” reads as recommending your friend to the group, where you mean sending them there",
       "B015c": "the read: “generally” comes twice in one sentence, the first right beside “reliably”",
       "B016": "the read: “others who can take care of us forever” reads as others who care for us forever, where you mean the seeking goes on forever",
       "B022": "the read: “as silly as” has nothing to attach to without “even something”; “kindergarten” takes a small k",
       "B042": "the read: “toss-up” takes a hyphen; “those favorable yet absurd average similarities” is hard to say plainly, and one similarity (bots and human therapists coming out about the same on average) is meant",
       "B046": "the read: “overarching” means all-embracing; the sense is that the founder had too much clout",
       "B058": "the read: “also lacked … as well” does the same job twice; taking out “also” keeps your “as well”, which then means as well as reparenting"}
cards = []
for n, b in enumerate(["B015", "B015c", "B016", "B022", "B042", "B046", "B058"], 1):
    first_old = S["fixes"][b][0][0]
    i, s0, e0 = sr.find_quote(bl, first_old.replace("*", ""))
    before = sr.block_text(bl, i); after = before
    spans = []
    for old, new in S["fixes"][b]:
        o = old.replace("*", ""); nw = new.replace("*", "")
        ii, s, e = sr.find_quote(bl, o); spans.append({"block": ii, "start": s, "end": e})
        after = after.replace(o, nw)
    cards.append({"id": "S%d" % n, "type": "slip", "title": TITLE[b], "advice": "approve", "approve_label": "make this fix",
                  "spans": spans, "edits": [{"block": i, "before": before, "after": after}],
                  "what": "; ".join("“%s” → “%s”" % (o, nw) for o, nw in S["fixes"][b]),
                  "why": WHY[b][0].upper() + WHY[b][1:] + ". With the fix the paragraph reads " + READ[b] + " alone: " + H + LINK[b] + ".",
                  "stays": "everything else in the paragraph",
                  "deciding": "whether the paragraph keeps the slip or takes the smallest fix",
                  "whose": "his own: " + WHERE[b].replace("your ", "his "),
                  "advice_note": "Make the fix, or write it your way in the box.",
                  "ask_because": "the words are yours (" + WHERE[b] + "), so the fix is your call"})
R = {"format": "joel-suggestion-review-v1", "review_id": "hearthwork-20261217", "title": "Hearthwork: slips the sense read found in your words",
     "intro": ["The word-for-sense read is done: two fresh readers read every word, and they caught all six errors I had planted to test them (the record: https://github.com/u-dont-existDOTcom/joel-articles/blob/main/articles/hearthwork/checks/sense-20261217/FINDINGS.md).",
               "The slips in model-written text are fixed, each paragraph Human High alone. The seven below are in paragraphs you wrote yourself, so each card has the smallest fix, tested alone in Pangram, for you to make or change."],
     "git_file": A + "review/REVIEW-20261217.html",
     "article": {"file": ART, "sha256": hashlib.sha256(md.encode()).hexdigest()}, "whole": {"file": ART, "sha256": hashlib.sha256(md.encode()).hexdigest()},
     "built": "2026-12-17", "links": {"guide": "https://hearthwork.u-dont-exist.com", "review": "https://github.com/u-dont-existDOTcom/joel-articles/blob/main/articles/hearthwork/review/REVIEW-20261217.md"},
     "types": {"slip": {"label": "Slip", "about": "a word or phrase in your text that reads wrong"}}, "suggestions": cards}
json.dump(R, open(A + "review/REVIEW-20261217.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
out = ["# Hearthwork marking page 12, 2026-12-17: slips the sense read found in your words", "",
       "Interactive page: the artifact linked in the chat. Article: [HUMANIZED-SO-FAR.md](../HUMANIZED-SO-FAR.md).", ""] + R["intro"] + [""]
for c in cards:
    out += ["## %s: %s" % (c["id"], c["title"]), "", "- **Fix:** " + c["what"], "- **Why:** " + c["why"], ""]
open(A + "review/REVIEW-20261217.md", "w", encoding="utf-8").write("\n".join(out) + "\n")
print("ok", len(cards))
