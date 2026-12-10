"""Hearthwork marking page 2 of 2026-12-10: teaching card T2 (B016). Run from the repository root."""
import hashlib, json, sys
sys.path.insert(0, "tools/humanization")
import suggestion_review as sr
A = "articles/hearthwork/"; ART = A + "HUMANIZED-SO-FAR.md"
md = open(ART, encoding="utf-8").read(); bl = sr.blocks(md, whole=True)
H = "https://www.pangram.com/history/"
i, s, e = sr.find_quote(bl, "The deepest psychological task many adults face")
b = sr.block_text(bl, i)
tries = ["abd32838-e654-4e2a-b38c-8a5f8ae26f2f", "f63d35bc-13d4-4253-b0e9-cd8fd62501ec", "fdbb2ff9-e760-48a1-8525-d93b0c2cabe9", "752d59cd-2127-47d3-8af0-860b44d7fea4", "425313a4-995c-40ef-95fe-ceaf76532a6f", "d3f65062-0fca-4360-924e-f924f027e350"]
card = {"id": "T2", "type": "teach", "advice": "edit", "keep_label": "leave it for now",
  "whose": "he asked: \"don't stop until you need me\" (2026-12-10 14:49 UTC) and \"do as much as you can until you have important teaching examples for me to help you with\" (00:14 UTC); the words are a model's, in the post as it stands",
  "title": "Reparenting as a personal practice", "spans": [{"block": i, "start": 0, "end": len(b)}],
  "reading": f"AI High in the baseline ([hw-base-04]({H}77a68ef3-986a-4c88-9549-38efef169dc3)).",
  "tested": ("My best try reads AI, High 90 ([t5](" + H + "425313a4-995c-40ef-95fe-ceaf76532a6f)): “2. Reparenting as a personal practice. You might already be trying this one, sitting down to love your little one and hearing the inherited critic instead, or going blank, or feeling like a child playing house. That usually just means you need to borrow one piece of the adult role from somebody else for a while, until you can carry it yourself. What you’re building is a real relationship between your little one and a grown-up inside who stays, so nobody else has to be your missing parent forever.”"),
  "why": ("Since your three-responses fix I've passed B009, B010, B011, B013 and B015 (split in two), each Human High alone. This one read AI High in all six forms, in the guide's own words (little one, the inherited critic, playing house): the original's order, an If opener, and the frame that carried B015 (“This one starts with something you're probably doing already...”): "
          + ", ".join(f"[t{n+1}]({H}{u})" for n, u in enumerate(tries)) + "."),
  "advice_note": "It's the paragraph that introduces reparenting to readers who haven't read the guide, so how you'd say it will carry to the many inner child paragraphs later (borrowed adulthood, the three jobs, the parent you inherited). Keep: the relationship between the little one and the adult as the deepest task; some can step in, others hear the critic, go blank or feel like they're pretending; borrowing one piece first; the aim of an inner adult who stays without someone else being the missing parent forever.",
  "sense": "I read it in its section after the new B015: it follows, and nothing in it is unclear.",
  "ask_because": "six wordings read AI High with no near miss, so this is the paragraph you could teach me the most from now",
  "card_after": i}
R = {"format": "joel-suggestion-review-v1", "review_id": "hearthwork-20261210b", "title": "Hearthwork: teaching card T2",
  "intro": ["The whole working text: B004 to B015 read Human High, each checked alone (your B007 included), and card C1 to C3 are in. T2 is the next paragraph none of my wordings could pass."],
  "git_file": A + "review/REVIEW-20261210b.html",
  "article": {"file": ART, "sha256": hashlib.sha256(md.encode()).hexdigest()}, "whole": {"file": ART, "sha256": hashlib.sha256(md.encode()).hexdigest()},
  "built": "2026-12-10", "links": {"guide": "https://hearthwork.u-dont-exist.com", "review": "https://github.com/u-dont-existDOTcom/joel-articles/blob/main/articles/hearthwork/review/REVIEW-20261210b.md"},
  "types": {"teach": {"label": "Teach me", "about": "a paragraph every try of mine read AI on"}}, "suggestions": [card]}
json.dump(R, open(A + "review/REVIEW-20261210b.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
md_out = ["# Hearthwork marking page 2, 2026-12-10 (card T2)", "", "Interactive page: the artifact linked in the chat. Article: [HUMANIZED-SO-FAR.md](../HUMANIZED-SO-FAR.md).", "", "## T2: Reparenting as a personal practice", ""]
for k, lab in [("reading", "Pangram on the stretch"), ("tested", "My best try"), ("why", "Why"), ("advice_note", "My advice"), ("ask_because", "Why it needs you")]:
    md_out.append(f"- **{lab}:** {card[k]}")
md_out += ["", "Before:", "", "> " + b]
open(A + "review/REVIEW-20261210b.md", "w", encoding="utf-8").write("\n".join(md_out) + "\n")
print("ok")
