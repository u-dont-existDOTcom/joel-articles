"""Hearthwork manuals, the marking page on drugs and on the recordings exception (2026-12-23), after Joel's comment on card F2.

  python3 articles/hearthwork/work/build_review_subst1.py [--show]
"""
import hashlib, json, re, sys
sys.path.insert(0, "tools/humanization")
sys.path.insert(0, "articles/hearthwork/work")
import suggestion_review as sr
import apply_restore as ar
import early_read

A = "articles/hearthwork/"; M = A + "manuals/"; W = A + "checks/whole-manuals/"
cand = open(A + "checks/restore/CANDIDATE.md", encoding="utf-8").read()
NOW = dict(ar.parse_blocks(cand)[1])
NEW = json.load(open(W + "CARDS-SUBST.json", encoding="utf-8")); REC = json.load(open(W + "CARDS-SUBST-REC.json", encoding="utf-8"))
READS = [json.load(open(W + f, encoding="utf-8")) for f in ("CARDS-SUBST-READ.json", "CARDS-SUBST-REC-READ.json")]
OWN = json.load(open(W + "CARDS-SUBST1-NEIGHBOURS.json", encoding="utf-8"))  # a card's own reading of a sentence, over the shared one
PAGE = M + "review/PAGE-SUBST1.md"
BUILT = "2026-12-23"


def shown(t):
    """The page shows Markdown's stars as stars, so bold and italics are left out of what he reads."""
    t = re.sub(r"\*\*(?=\S)(.+?)(?<=\S)\*\*", r"\1", t, flags=re.S)
    return re.sub(r"(?<![\w*])\*(?=[^\s*])([^*\n]+?)(?<=[^\s*])\*(?![\w*])", r"\1", t)


page = re.sub(r"<!-- G\d{3}[a-z]{0,2} -->\n", "", cand[cand.index("<!-- G001 -->"):] if "<!-- G001 -->" in cand else cand)
page = shown(re.sub(r'\n<a name="[^"]*"></a>', "", page).lstrip("\n"))
open(PAGE, "w", encoding="utf-8").write(page)
bl = sr.blocks(page, whole=True)


def plain(t):
    """A paragraph as the page's blocks hold it."""
    return sr.blocks(shown(t), whole=True)


def at(key):
    """The page's block number for paragraph KEY's first block."""
    want = plain(NOW[key])[0]["text"]; hits = [i for i, b in enumerate(bl) if b["text"] == want]
    assert len(hits) == 1, (key, hits); return hits[0]


def paras(t):
    return [b["text"] for b in plain(t)]


def swap(key, new):
    """Edit KEY's block to NEW's first paragraph and insert the rest right after it."""
    i = at(key); ps = paras(new)
    assert len(paras(NOW[key])) == 1, key
    return ({"block": i, "start": 0, "end": len(bl[i]["text"])}, {"block": i, "before": bl[i]["text"], "after": ps[0]},
            [{"before": i + 1, "kind": "p", "text": p, "seq": n} for n, p in enumerate(ps[1:])])


def card(cid, title, label, what, why, stays, deciding, note, because, spans=(), edits=(), inserts=(), **more):
    c = {"id": cid, "type": "meaning", "title": title, "advice": "approve", "approve_label": label, "spans": list(spans), "edits": list(edits),
         "inserts": list(inserts), "what": what, "why": why, "stays": stays, "deciding": deciding, "advice_note": note,
         "ask_because": because, "found_by": "your comment on the card about drinking and using (2026-12-23)"}
    return dict({k: v for k, v in c.items() if v or k in ("spans",)}, **more)


s1, e1, n1 = swap("G429", NEW["G429"]); s2, e2, n2 = swap("G430", NEW["G430"])
p432 = paras(NEW["G432"]); assert len(p432) == 2; i432 = at("G432")
s4 = {"block": i432, "start": 0, "end": len(bl[i432]["text"])}; e4 = {"block": i432, "before": bl[i432]["text"], "after": p432[1]}
n4 = [{"before": i432, "kind": "p", "text": p432[0], "seq": 0}]  # the new paragraph goes above, so the old one shows its two new words
s5, e5, n5 = swap("G434", NEW["G434"])
i430, i431 = at("G430"), at("G431"); assert i431 == i430 + 1
rec = paras(REC["G402"]); i402 = at("G402")
one = [p for p in rec if "without anybody’s permission" in p]; assert len(one) == 1
j = [i for i, b in enumerate(bl) if b["text"].startswith(one[0][:60])]; assert len(j) == 1, j
s6 = {"block": j[0], "start": 0, "end": len(bl[j[0]]["text"])}; e6 = {"block": j[0], "before": bl[j[0]]["text"], "after": one[0]}
D = {"new1": [{"before": i431, "kind": "p", "text": paras(NEW["new1"])[0], "seq": 0}], "new2": [{"before": i431, "kind": "p", "text": paras(NEW["new2"])[0], "seq": 1}]}
SRC = json.load(open(W + "CARDS-SUBST1-TEXT.json", encoding="utf-8"))
cards = [
    card("D1", "Drugs and alcohol: advice each group decides on", "use this", spans=[s1, s2], edits=[e1, e2], inserts=n1 + n2, card_after=i430, reads_label="How it would read, in place of the two paragraphs above",
         reads=[{"text": p} for p in paras(NEW["G429"]) + paras(NEW["G430"])], **SRC["D1"]),
    card("D2", "The one who's listening is sober", "add it", inserts=D["new1"], **SRC["D2"]),
    card("D3", "Psychiatric drugs can make feelings harder to get at", "add it", inserts=D["new2"], **SRC["D3"]),
    card("D4", "Who shouldn't take psychedelics at all", "use this", spans=[s4], edits=[e4], inserts=n4, **SRC["D4"]),
    card("D5", "Quitting alcohol in a crisis", "add the sentence", spans=[s5], edits=[e5], inserts=n5, **SRC["D5"]),
    card("D6", "Recordings: what if the one who won't give permission is the one who hurt you?", "add the exception", spans=[s6], edits=[e6], found_by="reading your answer on recordings against the reason the passage gives for having them", **SRC["D6"]),
]
R = {"format": "joel-suggestion-review-v1", "review_id": "hearthwork-manuals-subst1", "title": "Hearthwork group manual: drugs, and one thing about recordings",
     "intro": SRC["intro"], "git_file": M + "review/REVIEW-SUBST1.md",
     "article": {"file": PAGE, "sha256": hashlib.sha256(page.encode()).hexdigest()},
     "whole": {"file": PAGE, "sha256": hashlib.sha256(page.encode()).hexdigest()}, "built": BUILT,
     "links": {"review": "https://github.com/u-dont-existDOTcom/joel-articles/blob/main/" + M + "review/REVIEW-SUBST1.md"},
     "types": {"meaning": {"label": "Meaning", "about": "a rule or a piece of advice that only you can settle"}},
     "suggestions": cards}
POOL = [p for r in READS for v in r.values() for p in v]
bad = False
for c in cards:
    t = sr.early_read_text(c, bl); q = early_read.template(t)["sentence_quotes"]; links = []
    for s in q:
        h = [p for p in OWN.get(c["id"], []) if p[0] in s] or [p for p in POOL if p[0] in s]
        if len(h) != 1:
            print(c["id"], len(h), [p[0] for p in h], s[:150]); bad = True
        links.append(h[0] if h else ["", ""])
    c["early_read"] = dict(early_read.template(t), status="PASS", links=links,
                           cuts="read in place, with the unchanged paragraphs on each side; what's left out is in the card's own words")
if bad or "--show" in sys.argv:
    sys.exit(1 if bad else 0)
probs = sr.check(R, bl)
assert not probs, "\n".join(probs)
json.dump(R, open(M + "review/REVIEW-SUBST1.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
out = ["# " + R["title"] + " (%s)" % BUILT, "", "Interactive page: the artifact linked in the chat. Text: [PAGE-SUBST1.md](PAGE-SUBST1.md).", "", "\n\n".join(R["intro"]), ""]
for c in cards:
    out += ["## %s: %s" % (c["id"], c["title"]), ""]
    for e in c.get("edits", []):
        out += ["**Now:** " + e["before"], "", "**If you approve, it reads:** " + e["after"], ""]
    for n in c.get("inserts", []):
        out += ["**New paragraph:** " + n["text"], ""]
    out += [c["what"], "", "- **Why:** " + c["why"], "- **My advice:** " + c["advice_note"], ""]
open(M + "review/REVIEW-SUBST1.md", "w", encoding="utf-8").write("\n".join(out) + "\n")
print("ok", len(cards), len(bl))
