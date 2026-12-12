"""Hearthwork marking page 4 of 2026-12-12: teaching cards T5 (B027) and T6 (B026). Run from the repository root."""
import hashlib, json, sys
sys.path.insert(0, "tools/humanization")
import suggestion_review as sr
A = "articles/hearthwork/"; ART = A + "HUMANIZED-SO-FAR.md"
md = open(ART, encoding="utf-8").read(); bl = sr.blocks(md, whole=True)
H = "https://www.pangram.com/history/"
def link(n, u): return f"[t{n}]({H}{u})"
WHOSE = "he asked: \"don't stop until you need me\" (2026-12-10 14:49 UTC) and \"do as much as you can until you have important teaching examples for me to help you with\" (00:14 UTC); the words are the post's as it stands, with the guide catch-up"
H5 = ["05bb6f8f-5d39-4cad-b564-a108e60085e2", "1bc24b86-cc74-48fe-a9c8-1e0697f3e258", "2e2584c6-4bf3-404e-8b06-c3e52e14e95f", "d6f86636-6c32-4200-8ae7-6fd87739031e", "ae4c8276-5003-49c9-a016-3c574c4a47de", "443da292-2bdd-468d-9aff-6836938f94e5"]
H6 = ["ef5f610f-6b85-496d-8f11-b3564950619d", "9aadf5cb-c047-4686-b3df-6a774de865d7", "53e2f99f-e162-408e-b3c3-fe0b925feb3c", "4c4faa01-09c2-4457-b421-6b003172015f", "e4ea8c48-aec0-429e-96e3-32442e2ae314", "5fc6c2f7-72bf-49ed-9e93-79a9d97327e4"]
i5, s, e = sr.find_quote(bl, "My question is more specific")
b5 = sr.block_text(bl, i5)
T5 = {"id": "T5", "type": "teach", "advice": "edit", "keep_label": "leave it for now", "whose": WHOSE,
  "title": "Can modern society hold psychological life at all? (your argument with RC)", "spans": [{"block": i5, "start": 0, "end": len(b5)}],
  "reading": f"AI High in the baseline, with the rest of the RC section ([hw-base-05]({H}c44c1f61-a170-43a5-b0d9-9a997de95538)).",
  "tested": ("All six read AI High. One of them ([t5](" + H + "ae4c8276-5003-49c9-a016-3c574c4a47de), AI High 107): “My question is more specific: can modern society, even at its best, hold psychological life at all? RC basically says yes, if we heal, organize, and change the institutions we have, until we get a better version of the same kind of society. I’d argue that industrial modernity broke up most of what used to hold our inner lives, like extended family, religious community, mutual-aid societies, and being known by the same people for years. You can push the institutions that replaced all that to be better, but making a hospital or a school more humane doesn’t give you back your grandmother’s kitchen.”"),
  "why": ("Since your T3/T4 fixes, B024 (now two paragraphs) and B025 passed at High, both by carrying sentences you've already published: your guide's 5-MeO-DMT lines for B024, your community article's line on authority across roles for B025. This one read AI High in all six forms: your two community-article sentences carried (the villages you've spent time around, and the aunt joke), your T3 move (“It sounds hopeful, but ...”), a plain picture (the grandmother's kitchen), the long sentences joined and the short ones split: "
          + ", ".join(link(n + 1, u) for n, u in enumerate(H5)) + ". Not one window read Human."),
  "advice_note": "It's the thesis of the whole section, and the paragraph after it (RC's path may also be right; the village can't be won through activism alone) reads Human for its first half at best, so how you'd argue this one will probably fix that one too, and the long argument sections later (therapy can't rebuild the village). Keep: your question in italics; RC assumes yes (heal, organize, change the institutions, a better version of the same society); industrial modernity dissolved what carried psychological life (extended kin, religious community, mutual-aid societies, intergenerational households, being known for years); activism inside the replacements can improve them without rebuilding what disappeared. Note: B031, later, opens with nearly the same sentence (“Industrial modernity dissolved the places that used to carry psychological life”), so one of the two could go shorter.",
  "sense": "Read after B026 (RC is deeply political): it follows, and nothing in it is unclear.",
  "ask_because": "six wordings, including ones built on your own published sentences, read AI High with no Human window, so it's the paragraph you could teach me the most from now",
  "card_after": i5}
i6, s, e = sr.find_quote(bl, "RC is profoundly political")
b6 = sr.block_text(bl, i6)
T6 = {"id": "T6", "type": "teach", "advice": "edit", "keep_label": "leave it for now", "whose": WHOSE,
  "title": "RC is profoundly political (the long list paragraph)", "spans": [{"block": i6, "start": 0, "end": len(b6)}],
  "reading": f"AI High in the baseline, with the rest of the RC section ([hw-base-05]({H}c44c1f61-a170-43a5-b0d9-9a997de95538)).",
  "tested": ("Best reads Human Medium for its first sentence, then AI High ([t5](" + H + "e4ea8c48-aec0-429e-96e3-32442e2ae314)): “RC is also deeply political, and its whole theory is that distress gets installed in us by oppression (racism, classism and the rest), so the healing is supposed to lead to collective change. That’s why it runs worldwide projects on racism, classism and the environment, trains its counselors to be activists, and has had groups for decades just for women, men, Black liberation, working-class people, Jewish liberation, young people and many others, where people can say things they’d only say among others who’ve been held down the same way. If you’ve been around RC and never felt that political weight, you probably didn’t go very far into it.”"),
  "why": ("Six forms, all AI: the list kept whole, put in a bracket, joined to its reason; the politics shown as following from RC's theory; a reader picture (“If you go into RC expecting a cozy self-help circle”); your T3 move (“Although a lot of people think of RC as just a counseling method”): "
          + ", ".join(link(n + 1, u) for n, u in enumerate(H6)) + ". I haven't found anything you've published on RC's politics to build on."),
  "advice_note": "It's the section's fact-heavy kind of paragraph, with a long run of named groups, and the article has more of these later (secrets, traditions and gender; the list of communities). Keep: RC is profoundly political; systemic critique is a hallmark; distress installed by oppression; the wide-world projects (racism, classism, environmentalism); counselors trained as activists; decades of constituency groups (women, men, Black liberation, working-class people, Jewish liberation, young people and others); some material is speakable only among people who share the oppression; anyone who didn't feel that weight didn't go far in.",
  "sense": "Read after the new B025 (RC's authority problem; Co-Counseling International split off): it follows.",
  "ask_because": "the second paragraph type in this section none of my forms can pass, and nothing of yours is published on it for me to build from",
  "card_after": i6}
R = {"format": "joel-suggestion-review-v1", "review_id": "hearthwork-20261212b", "title": "Hearthwork: teaching cards T5 and T6",
  "intro": ["Your T3 and T4 are in (B022 and the first half of B024). Since then B024\u2019s second half split in two and its first part passed High, and B025 passed High, both built on sentences you\u2019ve already published. T5 and T6 are the next two in the RC section none of my wordings could pass."],
  "git_file": A + "review/REVIEW-20261212b.html",
  "article": {"file": ART, "sha256": hashlib.sha256(md.encode()).hexdigest()}, "whole": {"file": ART, "sha256": hashlib.sha256(md.encode()).hexdigest()},
  "built": "2026-12-12", "links": {"guide": "https://hearthwork.u-dont-exist.com", "review": "https://github.com/u-dont-existDOTcom/joel-articles/blob/main/articles/hearthwork/review/REVIEW-20261212b.md"},
  "types": {"teach": {"label": "Teach me", "about": "a paragraph every try of mine read AI on"}}, "suggestions": [T5, T6]}
json.dump(R, open(A + "review/REVIEW-20261212b.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
out = ["# Hearthwork marking page 4, 2026-12-12 (cards T5, T6)", "", "Interactive page: the artifact linked in the chat. Article: [HUMANIZED-SO-FAR.md](../HUMANIZED-SO-FAR.md).", ""]
for c, b in ((T5, b5), (T6, b6)):
    out += [f"## {c['id']}: {c['title']}", ""]
    for k, lab in [("reading", "Pangram on the stretch"), ("tested", "My best try"), ("why", "Why"), ("advice_note", "My advice"), ("ask_because", "Why it needs you")]:
        out.append(f"- **{lab}:** {c[k]}")
    out += ["", "Before:", "", "> " + b, ""]
open(A + "review/REVIEW-20261212b.md", "w", encoding="utf-8").write("\n".join(out))
print("ok")
