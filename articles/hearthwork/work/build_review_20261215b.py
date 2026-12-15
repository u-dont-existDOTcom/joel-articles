"""Hearthwork marking page 9 of 2026-12-15: teaching card T14 (B066). Run from the repository root."""
import hashlib, json, sys
sys.path.insert(0, "tools/humanization")
import suggestion_review as sr
A = "articles/hearthwork/"; ART = A + "HUMANIZED-SO-FAR.md"
md = open(ART, encoding="utf-8").read(); bl = sr.blocks(md, whole=True)
H = "https://www.pangram.com/history/"
def link(n, u): return f"[{n}]({H}{u})"
WHOSE = "he asked: \"don't stop until you need me\" (2026-12-10 14:49 UTC) and \"do as much as you can until you have important teaching examples for me to help you with\" (00:14 UTC); the words are the post's as it stands, with the guide catch-up"
H14 = [("t1", "c11d9658-bf89-496a-b533-4431f5097382"), ("t2", "116019f6-0c05-43cc-8fb3-3979ca15ec95"), ("t3", "3b571940-c28a-4873-838e-4d78451dda41"),
       ("t4", "f6ea1e7c-aaa0-487a-8b4a-4198f3e89cea"), ("t5", "6562da5a-45dc-4572-9b0f-8f5aaccc212e"), ("t6", "c1147fe9-a275-41b7-b490-b0bc98198e28"),
       ("t7", "eb54e781-b9a1-40f9-b7d0-c070809aff80"), ("t8", "6300e519-3986-4033-9d8e-fcb0bb64ad57"), ("t9", "a68269e7-643c-4220-9bbc-f8b9924fb0f7"),
       ("b-t1", "ab5f395b-efc6-4a72-a855-92df2811ab90")]
i14, s_, e_ = sr.find_quote(bl, "My answer is yes, through different mechanisms")
b14 = sr.block_text(bl, i14)
T14 = {"id": "T14", "type": "teach", "advice": "edit", "keep_label": "leave it for now", "whose": WHOSE,
  "title": "Evil as an active force", "spans": [{"block": i14, "start": 0, "end": len(b14)}],
  "reading": "My first try, close to the original, read AI High 94 ([t1](" + H + "c11d9658-bf89-496a-b533-4431f5097382)).",
  "tested": ("Ten tries, all AI. My closest read Human Low 10 on its first sentence, then AI Low 36 and AI High 40 ([t5](" + H + "6562da5a-45dc-4572-9b0f-8f5aaccc212e)): "
             "\u201cMy answer to both is yes, but for different reasons. Unlike most Western therapy, Hearthwork takes it seriously that *evil exists as an active force in the world*, "
             "whether it comes as plain malice and cruelty or as a whole system built to keep people down. You don\u2019t have to share my metaphysics to notice evil, "
             "since most cultures have always known some forces are out to hurt us. A therapy that tells people \u201conly your inner experience is real\u201d is just refusing to look.\u201d"),
  "why": ("Each try after the first started from a reader\u2019s read of the one before (the ledger now asks for it): \u201ceach\u201d said as \u201cboth\u201d, the unattributed quote given a speaker, "
          "Hearthwork and therapy doing what people do made people doing it (\u201cI take it seriously\u201d, \u201ca therapist who tells people\u201d), the universal claim cut to what it adds "
          "(\u201cmost cultures never needed convincing\u201d). The first sentence turned Human once; everything after your italic thesis read AI in every form: "
          + ", ".join(link(n, u) for n, u in H14) + "."),
  "advice_note": ("Keep: my answer is yes, through different mechanisms; Hearthwork takes seriously what mainstream Western therapy generally avoids, *evil exists as an active force in the world* (your italics); "
                  "it appears through malice and deliberate cruelty, or through systems built to dominate; you don\u2019t need my metaphysics to recognize that; most cultures have always understood that some forces are trying to harm us; "
                  "healing has to face that rather than collapsing everything into \u201cOnly your inner experience is real.\u201d "
                  "The claim about most cultures is in the original with no source; I kept it as yours."),
  "sense": "Read after B065 (the two kinds of questions people ask me): \u201cboth\u201d answers them, and the H. story under the next heading shows the first.",
  "ask_because": "ten wordings, each after a reader\u2019s read: the first sentence read Human once and everything after your thesis read AI every time",
  "card_after": i14}
R = {"format": "joel-suggestion-review-v1", "review_id": "hearthwork-20261215b", "title": "Hearthwork: teaching card T14",
  "intro": ["Your T13 is in. Since then each retry starts from a reader\u2019s read of the one before. Passed High: B053 (66), B054 (53), B060 (104, try 4), B061 (73, try 3), B062 (66, try 5). "
            "Human but not yet High (best so far in the text): B065, B068, and B069 (High except a two-word window Pangram cut off after the initial \u201cH.\u201d). "
            "I cut B063 (\u201cThese objections sharpen how Hearthwork should be used ...\u201d): it summed up the section, and with B050 gone its \u201cobjections\u201d pointed to nothing (way 73); say if you want it back. T14 is the one ten tries didn\u2019t pass."],
  "git_file": A + "review/REVIEW-20261215b.html",
  "article": {"file": ART, "sha256": hashlib.sha256(md.encode()).hexdigest()}, "whole": {"file": ART, "sha256": hashlib.sha256(md.encode()).hexdigest()},
  "built": "2026-12-15", "links": {"guide": "https://hearthwork.u-dont-exist.com", "review": "https://github.com/u-dont-existDOTcom/joel-articles/blob/main/articles/hearthwork/review/REVIEW-20261215b.md"},
  "types": {"teach": {"label": "Teach me", "about": "a paragraph every try of mine read AI on"}}, "suggestions": [T14]}
json.dump(R, open(A + "review/REVIEW-20261215b.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
out = ["# Hearthwork marking page 9, 2026-12-15 (card T14)", "", "Interactive page: the artifact linked in the chat. Article: [HUMANIZED-SO-FAR.md](../HUMANIZED-SO-FAR.md).", ""]
for c, b in ((T14, b14),):
    out += [f"## {c['id']}: {c['title']}", ""]
    for k, lab in [("reading", "Pangram on the stretch"), ("tested", "My best try"), ("why", "Why"), ("advice_note", "My advice"), ("ask_because", "Why it needs you")]:
        out.append(f"- **{lab}:** {c[k]}")
    out += ["", "Before:", "", "> " + b, ""]
open(A + "review/REVIEW-20261215b.md", "w", encoding="utf-8").write("\n".join(out))
print("ok")
