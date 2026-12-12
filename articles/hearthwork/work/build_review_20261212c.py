"""Hearthwork marking page 5 of 2026-12-12: teaching cards T7 (B030) and T8 (B024c). Run from the repository root."""
import hashlib, json, sys
sys.path.insert(0, "tools/humanization")
import suggestion_review as sr
A = "articles/hearthwork/"; ART = A + "HUMANIZED-SO-FAR.md"
md = open(ART, encoding="utf-8").read(); bl = sr.blocks(md, whole=True)
H = "https://www.pangram.com/history/"
def link(n, u): return f"[t{n}]({H}{u})"
WHOSE = "he asked: \"don't stop until you need me\" (2026-12-10 14:49 UTC) and \"do as much as you can until you have important teaching examples for me to help you with\" (00:14 UTC); the words are the post's as it stands, with the guide catch-up"
H7 = ["216ce7be-a936-4562-8529-6ec5fb6b22ab", "8871b157-cc36-4222-861b-3c977fcf1fa1", "ee189b7b-2334-4550-a2a5-a2c2042c0352", "be7aeaa3-0966-4822-ab9f-63d415413ecd", "161796c3-5e80-4b4a-92eb-4510e749a531"]
H8 = ["98a1728d-92de-4ecc-8752-54e17eabe606", "5189e79d-1af8-4525-91a1-e0149a298448", "0096a190-c24b-4f03-8483-8d4e35cdd833", "64d0abd2-728a-4e76-bfaa-32b14d8ce97a", "c691a857-b0ef-48a1-95e3-d2f4060d4f06", "a4c9db1e-fc14-46f9-a019-dda736c4beb9", "d2d96e82-6e58-4fc8-bc72-b206a07798d0", "ebb298aa-9a48-4059-9152-1babf968a2d5"]
i7, s_, e_ = sr.find_quote(bl, "Mental-health numbers keep getting worse")
b7 = sr.block_text(bl, i7)
T7 = {"id": "T7", "type": "teach", "advice": "edit", "keep_label": "leave it for now", "whose": WHOSE,
  "title": "Mental-health numbers keep getting worse (opening of Therapy can\u2019t rebuild the village)", "spans": [{"block": i7, "start": 0, "end": len(b7)}],
  "reading": f"AI High in the baseline, with the rest of its section ([hw-base-07]({H}9129935b-77ef-46f8-bee8-b0e0047ac2c4)).",
  "tested": ("All five read AI High. One, built on your community article ([t6](" + H + "161796c3-5e80-4b4a-92eb-4510e749a531), AI High 90): \u201cYou\u2019d think with more therapists than ever, people would be doing better, but the mental-health numbers just keep getting worse. Loneliness alone is now compared with smoking for how much it shortens lives, and it\u2019s obvious that a lot of people can\u2019t tolerate modern life in isolation anymore (the UN\u2019s rules for prisoners literally ban more than 15 days of it). Anxiety and depression keep going up across age groups, and in the countries with the most therapy available, suicide rates haven\u2019t come down.\u201d"),
  "why": ("Since your T5 and T6, B028 passed High (it now picks up your \u201csafe and seen\u201d), and so did B032 (social media) and B033\u2019s first half (your icing-on-the-cake joke). For this one I tried five forms, all AI High: the list of three facts taken apart, the rounding-off last line cut and kept, your \u201cI know ..., but\u201d move as \u201cYou\u2019d think ..., but\u201d, the Surgeon General advisory you cite in your community article (it compares disconnection to smoking up to 15 cigarettes a day), and your own sentence about prisoners and isolation: "
          + ", ".join(link(n + 1, u) for n, u in enumerate(H7)) + ". The rest of this section reads AI too (B031, B033\u2019s second half, B035, B036, two to four forms each), including forms built on your aunt joke and your villages line."),
  "advice_note": "It opens the section, and it's the evidence kind of paragraph (figures one after another), which comes back in the access section right after. Keep: the numbers worsening despite more services; loneliness compared with smoking; anxiety and depression rising across age groups; suicide not falling where therapy is most developed; something producing distress faster than professionals can treat it, bigger than any one patient. The source for the smoking comparison, if you want it linked: https://www.hhs.gov/sites/default/files/surgeon-general-social-connection-advisory.pdf",
  "sense": "Read under its heading, after your RC paragraphs: it follows, nothing unclear.",
  "ask_because": "five wordings, two built on your own published sentences, read AI High, and the paragraphs after it in its section are stuck the same way",
  "card_after": i7}
i8, s_, e_ = sr.find_quote(bl, "A steady parent wouldn")
b8 = sr.block_text(bl, i8)
T8 = {"id": "T8", "type": "teach", "advice": "edit", "keep_label": "leave it for now", "whose": WHOSE,
  "title": "A steady parent wouldn\u2019t keep escalating (end of the discharge passage)", "spans": [{"block": i8, "start": 0, "end": len(b8)}],
  "reading": f"AI High in the baseline, with the rest of the RC section ([hw-base-05]({H}c44c1f61-a170-43a5-b0d9-9a997de95538)).",
  "tested": ("Shortest of eight, all AI ([t8](" + H + "ebb298aa-9a48-4059-9152-1babf968a2d5), AI High 67): \u201cWhat a steady parent does with a child in that state is let them feel it all the way, without letting the story about it keep growing (\u2018I\u2019m unlovable, nobody will ever\u2026\u2019), and then help them come back. With an inner adult there doing that for your little one, or one you\u2019re borrowing for now, the same crying and shaking can turn into real healing.\u201d"),
  "why": ("This is what's left of B024 after your T4 and my B024b (Human High 87, on your 5-MeO-DMT lines). Eight forms, all AI: your guide's \u201cOkay, that\u2019s enough for today\u201d carried, second person to the counselor, a small act for coming back, the closing summary cut, and only its one new point kept: "
          + ", ".join(link(n + 1, u) for n, u in enumerate(H8)) + "."),
  "advice_note": "Most of it is already said in B023 (they only heal with reparenting) and in your T4 and B024b (lend steadiness; big releases can retraumatize). What only this paragraph says is that a steady parent lets the feeling run but keeps the story from multiplying around it. So one answer could be to cut it, or to fold that one point into a sentence elsewhere; or your own fix if you'd rather keep it.",
  "sense": "Read after B024b: it follows, but repeats B023 and B024b in places.",
  "ask_because": "eight wordings read AI, and cutting it (my other option) loses one point, so it's your call",
  "card_after": i8}
R = {"format": "joel-suggestion-review-v1", "review_id": "hearthwork-20261212c", "title": "Hearthwork: teaching cards T7 and T8",
  "intro": ["Your T5 and T6 are in (B027 and B026). Since then B028, B032 and B033\u2019s first half passed High; T7 and T8 are the two my wordings couldn\u2019t pass, eight and five tries."],
  "git_file": A + "review/REVIEW-20261212c.html",
  "article": {"file": ART, "sha256": hashlib.sha256(md.encode()).hexdigest()}, "whole": {"file": ART, "sha256": hashlib.sha256(md.encode()).hexdigest()},
  "built": "2026-12-12", "links": {"guide": "https://hearthwork.u-dont-exist.com", "review": "https://github.com/u-dont-existDOTcom/joel-articles/blob/main/articles/hearthwork/review/REVIEW-20261212c.md"},
  "types": {"teach": {"label": "Teach me", "about": "a paragraph every try of mine read AI on"}}, "suggestions": [T7, T8]}
json.dump(R, open(A + "review/REVIEW-20261212c.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
out = ["# Hearthwork marking page 5, 2026-12-12 (cards T7, T8)", "", "Interactive page: the artifact linked in the chat. Article: [HUMANIZED-SO-FAR.md](../HUMANIZED-SO-FAR.md).", ""]
for c, b in ((T7, b7), (T8, b8)):
    out += [f"## {c['id']}: {c['title']}", ""]
    for k, lab in [("reading", "Pangram on the stretch"), ("tested", "My best try"), ("why", "Why"), ("advice_note", "My advice"), ("ask_because", "Why it needs you")]:
        out.append(f"- **{lab}:** {c[k]}")
    out += ["", "Before:", "", "> " + b, ""]
open(A + "review/REVIEW-20261212c.md", "w", encoding="utf-8").write("\n".join(out))
print("ok")
