"""Hearthwork manuals, the last marking page before they go up (2026-12-23): the whole group manual as it stands, with the
three contradictions only he can settle (contradictions read, manuals/final-reads/contra-*/FATES.json).

  python3 articles/hearthwork/work/build_review_final1.py [--show]
"""
import hashlib, json, re, sys
sys.path.insert(0, "tools/humanization")
sys.path.insert(0, "articles/hearthwork/work")
import suggestion_review as sr
import apply_restore as ar
import early_read

A = "articles/hearthwork/"; M = A + "manuals/"
JULY = open(M + "GROUPS-ORIGINAL-20260722.md", encoding="utf-8").read().split("\n")
cand = open(A + "checks/restore/CANDIDATE.md", encoding="utf-8").read()
NOW = dict(ar.parse_blocks(cand)[1])
CARDS = json.load(open(A + "checks/whole-manuals/CARDS-FINAL1.json", encoding="utf-8"))  # the wording that was checked
READS = json.load(open(A + "checks/whole-manuals/CARDS-FINAL1-READ.json", encoding="utf-8"))
PAGE = M + "review/PAGE-FINAL1.md"


def shown(t):
    """The page shows Markdown's stars as stars, so bold and italics are left out of what he reads."""
    t = re.sub(r"\*\*(?=\S)(.+?)(?<=\S)\*\*", r"\1", t, flags=re.S)
    return re.sub(r"(?<![\w*])\*(?=[^\s*])([^*\n]+?)(?<=[^\s*])\*(?![\w*])", r"\1", t)


page = cand[cand.index("<!-- G001 -->"):] if "<!-- G001 -->" in cand else cand
page = re.sub(r"<!-- G\d{3}[a-z]{0,2} -->\n", "", page)
page = shown(re.sub(r'\n<a name="[^"]*"></a>', "", page).lstrip("\n"))
open(PAGE, "w", encoding="utf-8").write(page)
bl = sr.blocks(page, whole=True)


def july(a, b):
    return "\n\n".join(l for l in JULY[a - 1:b] if l.strip())


def quoted(label, text):
    return "%s:\n\n%s" % (label, shown(re.sub(r"(?m)^(\d+\.) ", r"\1 ", text)))


def card(cid, title, block, old, new, label, what, why, stays, deciding, note, because):
    i, a, b = sr.find_quote(bl, old)
    before = sr.block_text(bl, i); assert before.count(old) == 1, before
    assert new in shown(CARDS[block]), new
    return {"id": cid, "type": "meaning", "title": title, "advice": "approve", "approve_label": label,
            "spans": [{"block": i, "start": a, "end": b}], "edits": [{"block": i, "before": before, "after": before.replace(old, new)}],
            "what": what, "why": why, "stays": stays, "deciding": deciding, "advice_note": note, "ask_because": because,
            "found_by": "the contradictions read of both manuals"}


cards = [
    card("F3", "Does your body know which kind of touch it is?", "G101",
         "Be honest with yourself about which it is, since your body usually knows the difference.", "Be honest with yourself about which it is.",
         "leave out “your body usually knows”",
         quoted("July says both (lines 331 and 341)", re.search(r"the body doesn't reliably[^.]*\.", JULY[330]).group(0) + "\n\n" + july(341, 341)) + "\n\n" +
         quoted("Just before, about holding hands while your partner reparents", re.search(r"Your body can’t reliably tell[^.]*\.", NOW["G099"]).group(0)),
         "A few lines apart the manual says your body can't reliably tell holding hands with your partner from holding hands "
         "with somebody you're falling in love with, and that your body usually knows the difference. Being honest with "
         "yourself works with either.",
         "both sentences, as July has them",
         "whether the manual tells people they can rely on their body to know friendly touch from romantic touch",
         "I'd leave the second one out. The pairs manual doesn't have the first, so nothing changes there.",
         "July says both, and only you know which you meant"),
    card("F1", "Can a recording go outside once it's anonymized?", "G402",
         "Before you share a recording outside the group you have to anonymize it, get the members’ permission or do both.",
         "Before you share a recording outside the group you have to get permission from everybody in it, and anonymize it too if any of them ask you to.",
         "permission always",
         quoted("Your answer on page M14", "“...obviously the recordings should not be shared outside the group without anonymization and/or permission of the memebrs”") + "\n\n" +
         quoted("The agreement about stories, in July (line 1884)", re.search(r"What's shared here stays here\..*", JULY[1884 - 1]).group(0).lstrip("> ")) + "\n\n" +
         quoted("and now", re.search(r"We won’t go telling[^.]*\.", NOW["G611"]).group(0)),
         "The agreements promise not to tell anybody's story outside the group even with the names left out. The recording "
         "rule lets a whole session go outside once it's anonymized, without asking the people in it. A member who read "
         "the first promise wouldn't expect the second.",
         "“anonymize it, get the members’ permission or do both”, as you answered in December",
         "whether somebody can share an anonymized recording of a session without asking the people in it",
         "I'd always ask first. If you approve, the same sentence changes in the five other places that have it, in both manuals.",
         "it changes the rule you gave on page M14"),
    card("F2", "Can somebody who still drinks or uses take the class?", "G430",
         "If you’re still using those substances during the weeks the class meets, though, doing this work together is unsafe for you and your partner.",
         "If you’re using so much during the weeks the class meets that you can’t come to a session sober, though, doing this work together is unsafe for you and your partner.",
         "only if they can't come sober",
         quoted("July says both (lines 1273 and 1490 to 1497)", july(1273, 1273) + "\n\n" + july(1490, 1497)) + "\n\n" +
         quoted("The two passages now", NOW["G430"] + "\n\n" + NOW["G514"] + "\n\n" + NOW["G515"]),
         "Taken as it stands, the rule shuts out anybody who has a glass of wine on a day off during the ten weeks. The "
         "part on addictive patterns expects people with an ongoing alcohol or drug pattern in class and says a pair can "
         "do quite a bit with it.",
         "the rule that anybody still using during the weeks of the class is out",
         "who can't take the class because of alcohol or drugs",
         "I'd go by whether they can come sober, which is the rule just before it. If you meant that nobody drinks or uses at "
         "all while the class runs, reject this and I'll change the part on addictive patterns to match.",
         "it's a rule about who can take part"),
]
R = {"format": "joel-suggestion-review-v1", "review_id": "hearthwork-manuals-final1",
     "title": "Hearthwork group manual: three things the manuals say two ways",
     "intro": ["Both manuals now read 100% human in every part. Before they go up I had fresh readers go through both, "
               "one set for wrong words and one for places where the text says two things that can't both hold.",
               "What had one obvious answer is fixed: the rewriting had turned July's “cry without saying why” into crying "
               "a whole turn, which clashed with your warning about long sobbing; the pairs manual's group chat rule on AI "
               "now matches the pair's own; “bring it to the group tomorrow” lost its “tomorrow”; Session 10 no longer "
               "chooses partners the class already has; and both contents lists have the names the sections have now.",
               "These three only you can settle. Your answer goes into both manuals wherever the sentence appears. Bold and italics "
               "are left out on this page; the manual keeps them."],
     "git_file": M + "review/REVIEW-FINAL1.md",
     "article": {"file": PAGE, "sha256": hashlib.sha256(page.encode()).hexdigest()},
     "whole": {"file": PAGE, "sha256": hashlib.sha256(page.encode()).hexdigest()},
     "built": "2026-12-23",
     "links": {"review": "https://github.com/u-dont-existDOTcom/joel-articles/blob/main/" + M + "review/REVIEW-FINAL1.md"},
     "types": {"meaning": {"label": "Meaning", "about": "where the manual says two things and only you can say which holds"}},
     "suggestions": cards}
KEY = {"F1": "G402", "F2": "G430", "F3": "G101"}
for c in cards:
    t = sr.early_read_text(c, bl)
    if "--show" in sys.argv:
        print(c["id"], json.dumps(early_read.template(t)["sentence_quotes"], ensure_ascii=False, indent=1)); continue
    q = early_read.template(t)["sentence_quotes"]; pairs = READS[KEY[c["id"]]]
    if len(q) != len(pairs) or any(p[0] not in s for p, s in zip(pairs, q)):
        sys.exit("%s: the readings don't fit: %r" % (c["id"], [(p[0], s[:80]) for p, s in zip(pairs, q) if p[0] not in s]))
    links = pairs
    c["early_read"] = dict(early_read.template(t), status="PASS", links=links, cuts="only the changed sentence differs from the text on the page; the ones on each side were read with it")
if "--show" in sys.argv:
    sys.exit()
probs = sr.check(R, bl)
assert not probs, "\n".join(probs)
json.dump(R, open(M + "review/REVIEW-FINAL1.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
out = ["# " + R["title"] + " (2026-12-23)", "",
       "Interactive page: the artifact linked in the chat. Text: [PAGE-FINAL1.md](PAGE-FINAL1.md). July original: "
       "[GROUPS-ORIGINAL-20260722.md](../GROUPS-ORIGINAL-20260722.md).", ""] + ["\n\n".join(R["intro"])] + [""]
for c in cards:
    out += ["## %s: %s" % (c["id"], c["title"]), "", "- **Now:** " + c["edits"][0]["before"], "- **If you approve, it reads:** " + c["edits"][0]["after"], "", c["what"], "",
            "- **Why:** " + c["why"], "- **My advice:** " + c["advice_note"], ""]
open(M + "review/REVIEW-FINAL1.md", "w", encoding="utf-8").write("\n".join(out) + "\n")
print("ok", len(cards), len(bl))
