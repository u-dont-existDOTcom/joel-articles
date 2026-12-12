"""Hearthwork marking page 3 of 2026-12-12: teaching cards T3 (B022) and T4 (B024). Run from the repository root."""
import hashlib, json, sys
sys.path.insert(0, "tools/humanization")
import suggestion_review as sr
A = "articles/hearthwork/"; ART = A + "HUMANIZED-SO-FAR.md"
md = open(ART, encoding="utf-8").read(); bl = sr.blocks(md, whole=True)
H = "https://www.pangram.com/history/"
def link(n, u): return f"[t{n}]({H}{u})"
WHOSE = "he asked: \"don't stop until you need me\" (2026-12-10 14:49 UTC) and \"do as much as you can until you have important teaching examples for me to help you with\" (00:14 UTC); the words are the post's as it stands, with the guide catch-up"
i3, s, e = sr.find_quote(bl, "I spent years as a young adult inside")
b3 = sr.block_text(bl, i3)
t3 = ["9afb9989-11e4-430b-aa33-4abda39e3d20", "9c309113-c046-4ef8-a209-4c2bfe4d97e3", "927fb5e2-21f3-4c46-b4f0-511121b33579", "7b43c281-6d21-47d8-9a00-d89493faeddc", "63d5680e-15c5-4918-861f-bf0cccef7019", "7af5462c-2766-440d-bad2-246e88b35ac0", "3004982e-68d9-41c5-8442-974ff4af5c0f", "4b708d97-2031-48f3-a319-a8873a029cc3", "0a55f8c3-7b03-4891-aadf-c9cc75d73647", "523ef0d9-95ae-45f5-8aa1-99842c423f1c"]
T3 = {"id": "T3", "type": "teach", "advice": "edit", "keep_label": "leave it for now", "whose": WHOSE,
  "title": "What Re-evaluation Counseling gave me (first paragraph)", "spans": [{"block": i3, "start": 0, "end": len(b3)}],
  "reading": f"AI High in the baseline, with the rest of the RC section ([hw-base-05]({H}c44c1f61-a170-43a5-b0d9-9a997de95538)).",
  "tested": ("My best try reads Human for its first 38 words, then AI ([t8](" + H + "4b708d97-2031-48f3-a319-a8873a029cc3)): “I spent years as a young adult in Re-evaluation Counseling, or RC, a global peer-counseling movement going since the 1950s. It’s simple. Two people take turns, with equal time, and the counselor listens without interpreting. Whatever comes out, crying, trembling, laughing, even yawning, counts as discharge and is welcome. Then you end with something about the present, as silly as “Today is Monday, my favorite day of the week!” That setup gave me the most important psychological methods I’d come across. RC taught me to listen, gave me somewhere to put the weight of my own life, cost nothing, and didn’t need a professional. I’m really grateful for it.”"),
  "why": ("Since your T2 fix, B017 to B020 passed (B018 and B020 at High; B017 with your Schema Therapy point). This one read AI in all ten forms: contractions and plain words; the methods as what you do in a session; gratitude first; fragments; your own RC details from the guide (yawning counts as discharge, the Present Time close); your three-responses fix applied (frame and verdict kept, a bracket); and a link back (“Before Hearthwork there was...”): "
          + ", ".join(link(n + 1, u) for n, u in enumerate(t3)) + ". Only the opening sentence (“I was in RC for years as a young adult”) ever reads Human."),
  "advice_note": "It's the only personal paragraph in the RC section, and the six after it (RC's gaps, the authority problem, its politics, your question about modernity) read AI too on first tries, so how you'd say this one will likely carry to all of them. Keep: years as a young adult; one of the older traditions, since the 1950s; switching roles, equal time, attention without interpretation, letting the body discharge; the most important methods you'd met; it taught you to listen and held the weight of your life; free, no professional; grateful.",
  "sense": "I read it under its heading after the new B020 (“Next I’ll tell you about Re-evaluation Counseling, which taught me to listen, and what I think it was missing”): it follows.",
  "ask_because": "ten wordings read AI, with nothing past the first sentence ever Human, so it's the paragraph you could teach me the most from now",
  "card_after": i3}
i4, s, e = sr.find_quote(bl, "When somebody remains identified with the inner child")
b4 = sr.block_text(bl, i4)
t4a = ["a531dfd9-7918-4abd-90f4-3eeaae110c8d", "22439456-dfad-40ab-964d-408c338adbdb", "4ec5f5f3-f0f8-47bb-b793-b229e6adfbee", "e9e86dc1-8984-4dc4-864b-dcfa212fb977"]
t4b = ["a169f2b6-baf8-4f8f-8c69-9cbf537aa680", "9e79fc7e-6887-442b-ad61-992be7df189d", "61d41515-9b28-419a-99d3-c3c217422c3c"]
T4 = {"id": "T4", "type": "teach", "advice": "edit", "keep_label": "leave it for now", "whose": WHOSE,
  "title": "When the person becomes the child (discharge without an adult)", "spans": [{"block": i4, "start": 0, "end": len(b4)}],
  "reading": f"AI High in the baseline, inside the RC section ([hw-base-05]({H}c44c1f61-a170-43a5-b0d9-9a997de95538)).",
  "tested": ("I split it in two. Best first half reads AI Low 36, then AI ([a3](" + H + "4ec5f5f3-f0f8-47bb-b793-b229e6adfbee)): “Here’s what I mean by that. If someone gets so identified with their little one that no adult is left, nobody’s guiding the child through the pain anymore. The child is screaming alone again. So when the client can’t find any adult part at all, the counselor should lend them some steadiness before inviting more release. Help them notice the room they’re in (what color are the curtains?). Slow everything down. Offer some warmth, and boundaries. And let them pick one small step to take.” "
             "Best second half reads AI Low 39, then AI ([b3](" + H + "61d41515-9b28-419a-99d3-c3c217422c3c)), tied to your guide’s 5-MeO-DMT passage: “It’s the same thing I see with 5-MeO-DMT, where people think they need a huge dose for a “full release” and go through all kinds of screaming and shaking with zero inner-child work being done. A big release like that can turn into despair about existing at all...”"),
  "why": ("Seven wordings over the two halves, all AI: a scene from the reader's side, an If opener, the steps as what the counselor does, a link to your “Discharge without reparenting” line, a small real act in a bracket, and the 5-MeO-DMT tie-in: first half "
          + ", ".join(f"[a{n + 1}]({H}{u})" for n, u in enumerate(t4a)) + "; second half " + ", ".join(f"[b{n + 1}]({H}{u})" for n, u in enumerate(t4b)) + "."),
  "advice_note": "It's the method paragraph of the section, practical instructions inside theory, a kind that comes back in the manuals part. Keep: when someone is identified with the inner child, the child is screaming alone again; with no adult function reachable, lend steadiness first (orient to the room, slow down, warmth and boundaries, one small step chosen by them); big releases can slide into despair, unworthy/unloved stories, states the body can't hold; a steady parent allows the feeling, keeps the story from growing, helps the child come back; without that frame it can retraumatize; held by an inner adult or a borrowed one, it can become integration; so Hearthwork pairs parenting with discharge. Splitting it in two is fine with me if you like.",
  "sense": "Read after B023 (which ends “Discharge without reparenting is the original wound repeating itself.”): it explains that line, and nothing in it is unclear.",
  "ask_because": "the second paragraph type in this section that none of my forms can pass; one fix on each would cover most of what's left there",
  "card_after": i4}
R = {"format": "joel-suggestion-review-v1", "review_id": "hearthwork-20261212", "title": "Hearthwork: teaching cards T3 and T4",
  "intro": ["The working text: B004 to B020 read Human, each checked alone (B018 and B020 at High; B023, after these, reads Human but not yet High). The lawyer-like disclaimers are gone and B017 has your Schema Therapy point. T3 and T4 are the two paragraphs in the RC section none of my wordings could pass."],
  "git_file": A + "review/REVIEW-20261212.html",
  "article": {"file": ART, "sha256": hashlib.sha256(md.encode()).hexdigest()}, "whole": {"file": ART, "sha256": hashlib.sha256(md.encode()).hexdigest()},
  "built": "2026-12-12", "links": {"guide": "https://hearthwork.u-dont-exist.com", "review": "https://github.com/u-dont-existDOTcom/joel-articles/blob/main/articles/hearthwork/review/REVIEW-20261212.md"},
  "types": {"teach": {"label": "Teach me", "about": "a paragraph every try of mine read AI on"}}, "suggestions": [T3, T4]}
json.dump(R, open(A + "review/REVIEW-20261212.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
out = ["# Hearthwork marking page 3, 2026-12-12 (cards T3, T4)", "", "Interactive page: the artifact linked in the chat. Article: [HUMANIZED-SO-FAR.md](../HUMANIZED-SO-FAR.md).", ""]
for c, b in ((T3, b3), (T4, b4)):
    out += [f"## {c['id']}: {c['title']}", ""]
    for k, lab in [("reading", "Pangram on the stretch"), ("tested", "My best try"), ("why", "Why"), ("advice_note", "My advice"), ("ask_because", "Why it needs you")]:
        out.append(f"- **{lab}:** {c[k]}")
    out += ["", "Before:", "", "> " + b, ""]
open(A + "review/REVIEW-20261212.md", "w", encoding="utf-8").write("\n".join(out))
print("ok")
