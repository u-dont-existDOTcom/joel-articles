"""Hearthwork manuals, the pairs manual's first marking page (2026-12-22): the whole pairs manual, humanized, with the two
places where I'd change what it tells people to do.

Every card shows the exact wording before and after (R-card-shows-before). I read the whole manual against July's first
(manuals/review/PAIRS-READ-20261222.md). Run from the repo root once the candidate's checks are done:

  python3 articles/hearthwork/work/build_review_pairs1.py
"""
import hashlib, json, re, sys
sys.path.insert(0, "tools/humanization")
sys.path.insert(0, "articles/hearthwork/work")
import suggestion_review as sr
import pairs_checks as pc

A = "articles/hearthwork/"; M = A + "manuals/"
JULY = open(M + "PAIRS-ORIGINAL-20260722.md", encoding="utf-8").read().split("\n")
blocks = pc.parse(open(A + "checks/pairs/CANDIDATE.md", encoding="utf-8").read())
NOW = {p: b for p, _, b in blocks}
PAGE = M + "review/PAGE-PAIRS1.md"
page = re.sub(r"<!-- P\d{3}[a-z]{0,2}[^>]*-->\n", "", open(A + "checks/pairs/CANDIDATE.md", encoding="utf-8").read())
page = re.sub(r'\n<a name="[^"]*"></a>', "", page).lstrip("\n")


def shown(t):
    """The page shows Markdown's stars as stars, so bold and italics are left out of what he reads."""
    t = re.sub(r"\*\*(?=\S)(.+?)(?<=\S)\*\*", r"\1", t, flags=re.S)
    return re.sub(r"(?<![\w*])\*(?=[^\s*])([^*\n]+?)(?<=[^\s*])\*(?![\w*])", r"\1", t)


page = shown(page)
open(PAGE, "w", encoding="utf-8").write(page)
bl = sr.blocks(page, whole=True)
CARDS = json.load(open(A + "checks/whole-manuals/CARDS-PAIRS1.json", encoding="utf-8"))  # the wording that was checked
CARDS = {k: shown(v) for k, v in CARDS.items()}


def july(a, b):
    return "\n\n".join(l for l in JULY[a - 1:b] if l.strip())


def quoted(label, text):
    return "%s:\n\n%s" % (label, shown(re.sub(r"(?m)^(\d+\.) ", r"\1 ", text)))


def span(q):
    i, a, b = sr.find_quote(bl, q)
    return i, {"block": i, "start": a, "end": b}


cards = []
i1, sp1 = span("Not everybody trusts the police to make things safer, and often they can make things more dangerous.")
b1 = sr.block_text(bl, i1)
add = CARDS["P432"].split("\n\n")[-1]
cards.append({"id": "P1", "type": "meaning", "title": "On the phone, do you each say where you are?", "advice": "approve",
              "approve_label": "add it", "spans": [sp1],
              "inserts": [{"before": i1 + 1, "kind": "p", "text": add}],
              "what": quoted("July's pairs manual, in full (lines 874–884)", july(874, 884)) + "\n\n" +
                      quoted("The passage now, in full", NOW["P432"]),
              "why": "Your R7 answer has partners agree ahead of time whether they'd want emergency services called where "
                     "they are. In the pairs manual nobody ever finds out where that is. The group manual has the "
                     "coordinator ask everybody at the start of every remote session; this gives partners the same "
                     "habit in the group manual's own words.",
              "stays": "the passage as it now reads, with nothing about where each of you is",
              "deciding": "whether partners who meet by phone or video tell each other where they are at the start of every session",
              "advice_note": "I'd add it: if a call drops in the middle of a crisis, you can't send help to somebody "
                             "you can't find.",
              "ask_because": "July's pairs manual doesn't ask for it, and it's a rule for people to follow",
              "found_by": "comparing the pairs manual with your page 7 answers"})

old = "For texts or email the keeper checks a separate service such as Google Voice or an anonymous email account."
i2, sp2 = span("the keeper checks a separate service such as Google Voice or an anonymous email account")
b2 = sr.block_text(bl, i2)
assert old in b2, b2
new = CARDS["P473b"].split("\n\n")
edits2 = [{"block": i2, "before": b2, "after": b2.replace(" " + old, "")}]
for q, n in (("An Anonymous Form or Message Service", new[0]), ("Suppose the complaint’s about the keeper.", new[2])):
    k, _ = span(q)
    edits2.append({"block": k, "before": sr.block_text(bl, k), "after": n})
assert edits2[0]["after"] == new[1], (edits2[0]["after"], new[1])
edits2.sort(key=lambda e: e["block"])
cards.append({"id": "P2", "type": "meaning", "title": "Do Google Voice and email keep a note anonymous?", "advice": "approve",
              "approve_label": "cut the sentence", "spans": [sp2],
              "edits": edits2,
              "what": quoted("July's pairs manual, in full (lines 990–994)", july(990, 994)) + "\n\n" +
                      quoted("The passage now, in full", NOW["P473b"]) + "\n\n" +
                      quoted("If you approve, the whole passage reads", CARDS["P473b"]),
              "why": "A text arrives with the sender's phone number and an email with the sender's address, so the keeper "
                     "sees who wrote it, even when the complaint is about the keeper. Google also gives free Google Voice "
                     "numbers only in the US (https://support.google.com/voice/answer/9249103). The form, the shared "
                     "document and the keeper who takes unsigned messages stay. A Google Form doesn't record who filled "
                     "it in unless you turn on collecting email addresses "
                     "(https://support.google.com/docs/answer/2839588?hl=en).",
              "stays": "Google Voice and an anonymous email account as two of the ways to leave a note",
              "deciding": "whether the manual offers texts and email as anonymous ways to leave a note",
              "advice_note": "I'd cut it. The passage already tells people to test whether the keeper can see who wrote, "
                             "and these two would fail that test.",
              "ask_because": "it takes out an option you gave in July",
              "found_by": "GPT 6.3 Astra's review of the pairs manual"})

R = {"format": "joel-suggestion-review-v1", "review_id": "hearthwork-manuals-pairs1",
     "title": "Hearthwork for Pairs: the whole manual, humanized, and two questions",
     "intro": ["This is your July pairs manual humanized, with your answers on the group manual's pages applied wherever "
               "the two share a passage. I read it start to finish against July. The one rule that changed is yours "
               "from page M14 (recordings by written agreement instead of never), along with your page 7 answers on "
               "crises, recordings and anonymous notes.",
               "It's about twice as long as July's, as the group manual is, mostly because the short lists became "
               "sentences that say when and why.",
               "The two cards are places where I'd change what the manual tells people to do. You can also mark "
               "anything else in the text. Bold and italics are left out on this page; the manual keeps them."],
     "git_file": "articles/hearthwork/manuals/review/REVIEW-PAIRS1.md",
     "article": {"file": PAGE, "sha256": hashlib.sha256(page.encode()).hexdigest()},
     "whole": {"file": PAGE, "sha256": hashlib.sha256(page.encode()).hexdigest()},
     "built": "2026-12-22",
     "links": {"review": "https://github.com/u-dont-existDOTcom/joel-articles/blob/main/articles/hearthwork/manuals/review/REVIEW-PAIRS1.md"},
     "types": {"meaning": {"label": "Meaning", "about": "where I'd change what the manual tells people to do"}},
     "suggestions": cards}
import early_read  # noqa: E402  (the final reading each changed passage needs, R-payoff-first)
READS = json.load(open(A + "checks/whole-manuals/CARDS-PAIRS1-READ.json", encoding="utf-8"))
for c in cards:
    t = sr.early_read_text(c, bl)
    if "--show" in sys.argv:
        print(c["id"], json.dumps(early_read.template(t)["sentence_quotes"], ensure_ascii=False, indent=1)); continue
    c["early_read"] = dict(early_read.template(t), status="PASS", links=READS[c["id"]]["links"], cuts=READS[c["id"]]["cuts"])
if "--show" in sys.argv:
    sys.exit()
probs = sr.check(R, bl)
assert not probs, probs
json.dump(R, open(M + "review/REVIEW-PAIRS1.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
out = ["# " + R["title"] + " (2026-12-22)", "",
       "Interactive page: the artifact linked in the chat. Text: [PAGE-PAIRS1.md](PAGE-PAIRS1.md). July original: "
       "[PAIRS-ORIGINAL-20260722.md](../PAIRS-ORIGINAL-20260722.md).", ""] + R["intro"] + [""]
for c in cards:
    out += ["## %s: %s" % (c["id"], c["title"]), "", "- **If you approve, it reads:** " + (c.get("inserts") or [{}])[0].get("text", "\n\n".join(e["after"] for e in c.get("edits", []))), "", c["what"],
            "", "- **Why:** " + c["why"], "- **My advice:** " + c["advice_note"], ""]
open(M + "review/REVIEW-PAIRS1.md", "w", encoding="utf-8").write("\n".join(out) + "\n")
print("ok", len(cards), len(bl))
