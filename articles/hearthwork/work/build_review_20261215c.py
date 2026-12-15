"""Hearthwork marking page 10 of 2026-12-15: teaching card T15 (B068). Run from the repository root."""
import hashlib, json, sys
sys.path.insert(0, "tools/humanization")
import suggestion_review as sr
A = "articles/hearthwork/"; ART = A + "HUMANIZED-SO-FAR.md"
md = open(ART, encoding="utf-8").read(); bl = sr.blocks(md, whole=True)
H = "https://www.pangram.com/history/"
def link(n, u): return f"[{n}]({H}{u})"
WHOSE = "he asked: \"don't stop until you need me\" (2026-12-10 14:49 UTC) and \"do as much as you can until you have important teaching examples for me to help you with\" (00:14 UTC); the words are the post's as it stands, with the guide catch-up"
H15 = [("t1", "3c153089-7d54-480e-bd44-9a2e580a5870"), ("t2", "a1ae1f5c-9d01-4e56-a3a5-2ce41b29eb05"), ("t3", "259c1a0b-a1bb-4c4b-901c-53ba66400576"),
       ("t4", "6ba32f2f-568d-4443-bce3-413297763c70"), ("t5", "185d57c4-4a68-488f-810c-439ae5c18671"), ("t6", "98265a28-75b5-4c3a-9a21-a5fb64facd35"),
       ("t7", "4314923a-486a-45dd-adfc-c263581861d7"), ("t8", "3ef82379-7d1d-4111-bb47-c50b516c46a2"), ("t9", "2fd88cf5-30c9-460c-96fd-ebd6fa597532"),
       ("t10", "17cc8186-3dd6-4024-b459-3256add313d8")]
i15, s_, e_ = sr.find_quote(bl, "A few years ago, a friend I’ll call H.")
b15 = sr.block_text(bl, i15)
T15 = {"id": "T15", "type": "teach", "advice": "edit", "keep_label": "leave it for now", "whose": WHOSE,
  "title": "H.\u2019s episode", "spans": [{"block": i15, "start": 0, "end": len(b15)}],
  "reading": "My first try, close to the original, read AI (Low 10, High 48, Medium 1, High 18) ([t1](" + H + "3c153089-7d54-480e-bd44-9a2e580a5870)).",
  "tested": ("Ten tries. My closest, now in the text, reads Human Medium 25, High 35, Medium 24 ([t8](" + H + "3ef82379-7d1d-4111-bb47-c50b516c46a2)): the paragraph as it stands above. "
             "Pangram cuts its windows after the initial \u201cH.\u201d, so the first window is always the first sentence alone."),
  "why": ("Each try after the first started from a reader\u2019s read: \u201cI sat ... From where I sat\u201d said once, \u201ceven with my experience\u201d said as what I\u2019d been through, "
          "\u201cH.\u201d twice made \u201cShe\u201d, \u201cWestern therapy would call\u201d made \u201ca Western therapist would call\u201d. It went from AI to Human by try 2 and stayed Medium; "
          "gathering her facts and mine into two long sentences (way 81) read AI, since this is a story told in order: "
          + ", ".join(link(n, u) for n, u in H15) + "."),
  "advice_note": ("Keep: a few years ago, a friend I\u2019ll call H.; what Western therapy would probably call a severe dissociative or anxiety episode; I sat with her through it; "
                  "from where I sat, a spiritual attack, an entity arriving through somebody in her circle who held strong malice toward both of us; "
                  "H. had never experienced anything like it; even with my prior experience, the first few seconds were terrifying. "
                  "One thing to weigh: the period after \u201cH.\u201d makes Pangram start a new window there, here and in B069. Writing \u201cH\u201d with no period, or another name, would stop that; it\u2019s your choice of how to name her."),
  "sense": "Read after the heading \u201cOn possession and unbound entities\u201d: the story opens the subsection, and B069 picks it up with \u201cthese moments\u201d.",
  "ask_because": "ten wordings of your story read Human Medium at best, and how to name your friend is yours to decide",
  "card_after": i15}
R = {"format": "joel-suggestion-review-v1", "review_id": "hearthwork-20261215c", "title": "Hearthwork: teaching card T15",
  "intro": ["Your T14 is in (way 81: the comparisons gathered into the claim, the jab said as the principle). B065 now reads Human High 40 and Medium 29 on try 10; B069 reads High except the two words Pangram cuts off after \u201cH.\u201d. "
            "T15 is your own story, which ten tries took from AI to Human Medium but not to High."],
  "git_file": A + "review/REVIEW-20261215c.html",
  "article": {"file": ART, "sha256": hashlib.sha256(md.encode()).hexdigest()}, "whole": {"file": ART, "sha256": hashlib.sha256(md.encode()).hexdigest()},
  "built": "2026-12-15", "links": {"guide": "https://hearthwork.u-dont-exist.com", "review": "https://github.com/u-dont-existDOTcom/joel-articles/blob/main/articles/hearthwork/review/REVIEW-20261215c.md"},
  "types": {"teach": {"label": "Teach me", "about": "a paragraph every try of mine read AI on"}}, "suggestions": [T15]}
json.dump(R, open(A + "review/REVIEW-20261215c.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
out = ["# Hearthwork marking page 10, 2026-12-15 (card T15)", "", "Interactive page: the artifact linked in the chat. Article: [HUMANIZED-SO-FAR.md](../HUMANIZED-SO-FAR.md).", ""]
for c, b in ((T15, b15),):
    out += [f"## {c['id']}: {c['title']}", ""]
    for k, lab in [("reading", "Pangram on the stretch"), ("tested", "My best try"), ("why", "Why"), ("advice_note", "My advice"), ("ask_because", "Why it needs you")]:
        out.append(f"- **{lab}:** {c[k]}")
    out += ["", "Before:", "", "> " + b, ""]
open(A + "review/REVIEW-20261215c.md", "w", encoding="utf-8").write("\n".join(out))
print("ok")
