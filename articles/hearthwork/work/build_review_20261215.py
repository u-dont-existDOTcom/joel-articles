"""Hearthwork marking page 8 of 2026-12-15: teaching card T13 (B058). Run from the repository root."""
import hashlib, json, sys
sys.path.insert(0, "tools/humanization")
import suggestion_review as sr
A = "articles/hearthwork/"; ART = A + "HUMANIZED-SO-FAR.md"
md = open(ART, encoding="utf-8").read(); bl = sr.blocks(md, whole=True)
H = "https://www.pangram.com/history/"
def link(n, u): return f"[{n}]({H}{u})"
WHOSE = "he asked: \"don't stop until you need me\" (2026-12-10 14:49 UTC) and \"do as much as you can until you have important teaching examples for me to help you with\" (00:14 UTC); the words are the post's as it stands, with the guide catch-up"
H13 = [("t1", "3b6b9f16-6289-46a3-8217-a3dc3bcf13ee"), ("t2", "7978e249-27b4-4e67-9167-3d5be2619a1d"), ("t3", "454ae11b-94d8-4367-9512-932be74ce8c2"),
       ("t4", "955b2fcb-7c9b-43ad-8fd2-efe21d99b7c1"), ("t5", "1f6ad8dc-8af7-4723-92f1-28fffa2e0b15"), ("t6", "ff6fe156-9d23-46c3-82e3-aed5069ebe44"),
       ("t7", "8f47f72a-3ecb-4813-afbd-00af5d1dc9e9"), ("t8", "426935dc-26c2-4598-881f-46643d0de328"), ("t9", "3a95c061-1582-40db-8327-8df3fb485fc4"),
       ("t10", "88a81fa6-3391-48a0-99cd-8b21e4e13ded")]
i13, s_, e_ = sr.find_quote(bl, "Other practices fill genuine gaps")
b13 = sr.block_text(bl, i13)
T13 = {"id": "T13", "type": "teach", "advice": "edit", "keep_label": "leave it for now", "whose": WHOSE,
  "title": "What traditions never developed", "spans": [{"block": i13, "start": 0, "end": len(b13)}],
  "reading": "My first try, close to the original, read AI (Medium 5, High 98) ([t1](" + H + "3b6b9f16-6289-46a3-8217-a3dc3bcf13ee)).",
  "tested": ("Ten tries. My closest read Human High 11 and Medium 38, then AI Low 29 on its last sentence ([t7](" + H + "8f47f72a-3ecb-4813-afbd-00af5d1dc9e9)): "
             "\u201cThis is where I think Hearthwork really has something to add. Plenty of cultures were harsh with their kids, ignored their feelings or made them grow up way too fast, "
             "and they had no reparenting to fix it afterward, since that only got figured out in the twentieth century. "
             "The same goes for titration (taking a hard feeling in small doses, so it doesn\u2019t flood you) and felt-sense work, even though people have always needed them.\u201d"),
  "why": ("Six tries opened on \u201cOther parts fill real gaps\u201d and read AI; opening on my claim (as you open B046) and joining the harms to the date as one reason turned the first 49 words Human. "
          "Titration and felt-sense work then read AI in every place I put them: tacked on after (\u201cThe same goes for\u201d, \u201care just as new\u201d, \u201cSame with\u201d) or folded into the reason as a list of three. "
          "I cut the original\u2019s last three sentences (defer, beside, gap) as a rounding-off of B056\u2013B058: "
          + ", ".join(link(n, u) for n, u in H13) + "."),
  "advice_note": ("Keep: other practices fill genuine gaps; inner-child reparenting is the clearest example, with titration (glossed) and felt-sense work; "
                  "many cultures produced harsh discipline, emotional neglect and premature responsibility without a language for repairing the wounds; "
                  "reparenting is a twentieth-century discovery about an ancient need. "
                  "The original then ends \u201cSome parts of Hearthwork should defer to local tradition. Some belong beside it. Some are useful precisely because the tradition never developed them.\u201d "
                  "Put that back if you want the section to end on it; B063 ends the larger section too."),
  "sense": "Read after B057 (the clearness committee before the elders): \u201cThis is where\u201d moves from what goes beside tradition to what it never had.",
  "ask_because": "ten wordings: my closest passes all but its last sentence, and titration with felt-sense work read AI wherever I put them",
  "card_after": i13}
R = {"format": "joel-suggestion-review-v1", "review_id": "hearthwork-20261215", "title": "Hearthwork: teaching card T13",
  "intro": ["Your T11, T12 and the new B047 are in. Since then: B052 passed High 72, B056 High 50, B057 High 54. B053 and B054 read Human but not yet High (best so far in the text). "
            "I cut B050 (\u201cThree serious objections come up ...\u201d): it announced the subsections, and B063 says the same at the end (way 76); say if you want it back. T13 is the one ten tries didn\u2019t pass."],
  "git_file": A + "review/REVIEW-20261215.html",
  "article": {"file": ART, "sha256": hashlib.sha256(md.encode()).hexdigest()}, "whole": {"file": ART, "sha256": hashlib.sha256(md.encode()).hexdigest()},
  "built": "2026-12-15", "links": {"guide": "https://hearthwork.u-dont-exist.com", "review": "https://github.com/u-dont-existDOTcom/joel-articles/blob/main/articles/hearthwork/review/REVIEW-20261215.md"},
  "types": {"teach": {"label": "Teach me", "about": "a paragraph every try of mine read AI on"}}, "suggestions": [T13]}
json.dump(R, open(A + "review/REVIEW-20261215.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
out = ["# Hearthwork marking page 8, 2026-12-15 (card T13)", "", "Interactive page: the artifact linked in the chat. Article: [HUMANIZED-SO-FAR.md](../HUMANIZED-SO-FAR.md).", ""]
for c, b in ((T13, b13),):
    out += [f"## {c['id']}: {c['title']}", ""]
    for k, lab in [("reading", "Pangram on the stretch"), ("tested", "My best try"), ("why", "Why"), ("advice_note", "My advice"), ("ask_because", "Why it needs you")]:
        out.append(f"- **{lab}:** {c[k]}")
    out += ["", "Before:", "", "> " + b, ""]
open(A + "review/REVIEW-20261215.md", "w", encoding="utf-8").write("\n".join(out))
print("ok")
