"""Hearthwork marking page 6 of 2026-12-13: teaching cards T9 (B038-B039) and T10 (B042). Run from the repository root."""
import hashlib, json, sys
sys.path.insert(0, "tools/humanization")
import suggestion_review as sr
A = "articles/hearthwork/"; ART = A + "HUMANIZED-SO-FAR.md"
md = open(ART, encoding="utf-8").read(); bl = sr.blocks(md, whole=True)
H = "https://www.pangram.com/history/"
def link(n, u): return f"[t{n}]({H}{u})"
WHOSE = "he asked: \"don't stop until you need me\" (2026-12-10 14:49 UTC) and \"do as much as you can until you have important teaching examples for me to help you with\" (00:14 UTC); the words are the post's as it stands, with the guide catch-up"
H9 = ["83e1b8db-cfb5-44b1-b44d-0e80a79b7dc6", "4c68bb26-274d-4801-bb79-15710c4122d2", "fe77aa65-6582-4cee-b901-30836f4730d5", "a9a17ff5-05e3-45f8-8194-febde5ec8fdb", "ff6accf6-3e39-4981-b0fa-cb70b0024b34", "6571a899-0520-411f-bc79-8aedc7bab2c4", "375fda73-2e65-43bc-8294-d599fd5150db", "ffa8e4f1-6294-4429-a261-9d674f84d3d2", "a6803fde-7b5d-436f-b1ac-615c22880a18", "c0e5e446-06b2-49bf-a743-1a43e2a41fae"]
H10 = ["912d245d-c118-4c57-a8b5-e8dce098964c", "a6c38e09-7eb8-449f-9736-af82c4a42c70", "181f788b-c36d-42fa-a704-4324cd2c83dc", "077c8121-6951-4d1d-953c-54f3785deb51", "557c0c1f-76b5-4ab0-831a-741b80528c27", "fcba1b77-bdee-4557-a060-53da6f0d2cdf", "d3568905-1b62-4456-9a62-95983cf6f413", "a9c9c5c4-0bda-4fac-bc62-ec4918322c85", "d7e22919-0671-4ef5-bc07-20936cad9ee0", "a9827813-838d-4866-8228-109ce859a1ca", "a68a0ab0-118d-4db9-a4e5-26a7e9e848eb"]
i9, s_, e_ = sr.find_quote(bl, "Our culture describes the mental-health crisis")
i9b, s_, e_ = sr.find_quote(bl, "First, there will never be enough therapists")
b9 = sr.block_text(bl, i9); b9b = sr.block_text(bl, i9b)
T9 = {"id": "T9", "type": "teach", "advice": "edit", "keep_label": "leave it for now", "whose": WHOSE,
  "title": "The access story doesn\u2019t add up (first two paragraphs)", "spans": [{"block": i9, "start": 0, "end": len(b9)}, {"block": i9b, "start": 0, "end": len(b9b)}],
  "reading": f"AI High in the baseline, with the rest of its section ([hw-base-08]({H}50ac8b6e-fdef-4a0f-a62c-a9ed285b27c3)).",
  "tested": ("Ten tries, all AI. My closest read AI Low 25, then AI Medium ([t8](" + H + "ffa8e4f1-6294-4429-a261-9d674f84d3d2)): \u201cPeople say the mental-health crisis is about access: if everybody just had a therapist, things would get better. I see two problems with that. The first is that there will never be enough therapists to go around, since they take years to train, they cost a lot, and many of the people who need them most are too poor or too far from one to go every week. No policy fixes that, because one therapist can only see so many people.\u201d"),
  "why": ("I checked the two together because the first is under 50 words. Each try started from my closest one and changed only what your ways mark: the reasons moved into the sentence that says there won\u2019t be enough (way 74), the rounding-off line cut (73), the list split (72), your \u201call we need to do is\u201d cadence, a picture (feeding a city with private chefs), and your own \u201cfails twice\u201d frame kept and dropped: "
          + ", ".join(link(n + 1, u) for n, u in enumerate(H9)) + ". The paragraph after it (B040, \u201cSecond, therapy was never meant ...\u201d) now reads Human High 71, so whatever you change here should still set up a second reason."),
  "advice_note": "Keep: our culture calls the crisis a problem of access (give everybody a therapist and it recedes); that explanation fails twice; first, there will never be enough therapists (long training, expensive labor, uneven geography, the neediest too poor or too rural); the mismatch survives better policy because this labor-intensive care can\u2019t match the size of the need.",
  "sense": "Read under its heading, after B036: it follows, and sets up B040's \u201cSecond\u201d.",
  "ask_because": "ten wordings, each from my closest, read AI with no Human window, so this argument paragraph is the one you could teach me most from now",
  "card_after": i9b}
i10, s_, e_ = sr.find_quote(bl, "AI mental-health tools are arriving")
b10 = sr.block_text(bl, i10)
T10 = {"id": "T10", "type": "teach", "advice": "edit", "keep_label": "leave it for now", "whose": WHOSE,
  "title": "AI mental-health tools are arriving", "spans": [{"block": i10, "start": 0, "end": len(b10)}],
  "reading": f"AI High in the baseline, with the rest of its section ([hw-base-08]({H}50ac8b6e-fdef-4a0f-a62c-a9ed285b27c3)).",
  "tested": ("Eleven tries. My closest is Human for its first 76 words, then AI High 25 ([t10](" + H + "a9827813-838d-4866-8228-109ce859a1ca)), built on your own lines from the inner child guide: \u201cAI mental-health tools are already here. I\u2019ve tried all the top AI therapy apps, and they\u2019re all pretty bad, and trying to make my own based on my inner child guide has made me more convinced that unsupervised AI therapy is just a toss up. You can still get great insights from talking to AI sometimes, but don\u2019t let it replace real humans who love you and want to think with you. Insurance companies will happily pay for a chatbot instead of a therapist, though, and employers will hand out wellness apps instead of fixing working conditions.\u201d"),
  "why": ("Your guide\u2019s lines read Human every time. The paragraph\u2019s own point, that insurers and employers will use these tools in place of care, read AI in all eleven forms: "
          + ", ".join(link(n + 1, u) for n, u in enumerate(H10)) + "."),
  "advice_note": "Keep: AI mental-health tools are arriving and some will be useful; they\u2019ll almost certainly be used to replace care that was already missing; insurers will pay for a chatbot instead of a therapist when they can; employers will prescribe wellness apps instead of improving working conditions; who pays decides what the technology replaces. Your guide\u2019s lines (AI therapy apps are pretty bad; your own app; unsupervised AI therapy a toss-up) are my addition here, as a tie-in; cut them if you\u2019d rather not mention your app in this piece.",
  "sense": "Read after B041 (most people get it from nowhere): it follows.",
  "ask_because": "eleven wordings: your own lines pass, but the insurer and employer sentence reads AI in every form, and the tie-in to your app is my addition, for you to keep or cut",
  "card_after": i10}
R = {"format": "joel-suggestion-review-v1", "review_id": "hearthwork-20261213", "title": "Hearthwork: teaching cards T9 and T10",
  "intro": ["Your T7 and T8 are in. Since then, starting each try from my closest one: B023, B031, B033 (second half), B036, B040 and B041 passed High; B035 and B044 read Human with one Medium window. T9 and T10 are the two that ten tries each didn\u2019t pass."],
  "git_file": A + "review/REVIEW-20261213.html",
  "article": {"file": ART, "sha256": hashlib.sha256(md.encode()).hexdigest()}, "whole": {"file": ART, "sha256": hashlib.sha256(md.encode()).hexdigest()},
  "built": "2026-12-13", "links": {"guide": "https://hearthwork.u-dont-exist.com", "review": "https://github.com/u-dont-existDOTcom/joel-articles/blob/main/articles/hearthwork/review/REVIEW-20261213.md"},
  "types": {"teach": {"label": "Teach me", "about": "a paragraph every try of mine read AI on"}}, "suggestions": [T9, T10]}
json.dump(R, open(A + "review/REVIEW-20261213.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
out = ["# Hearthwork marking page 6, 2026-12-13 (cards T9, T10)", "", "Interactive page: the artifact linked in the chat. Article: [HUMANIZED-SO-FAR.md](../HUMANIZED-SO-FAR.md).", ""]
for c, b in ((T9, b9 + chr(10) + chr(10) + "> " + b9b), (T10, b10)):
    out += [f"## {c['id']}: {c['title']}", ""]
    for k, lab in [("reading", "Pangram on the stretch"), ("tested", "My best try"), ("why", "Why"), ("advice_note", "My advice"), ("ask_because", "Why it needs you")]:
        out.append(f"- **{lab}:** {c[k]}")
    out += ["", "Before:", "", "> " + b, ""]
open(A + "review/REVIEW-20261213.md", "w", encoding="utf-8").write("\n".join(out))
print("ok")
