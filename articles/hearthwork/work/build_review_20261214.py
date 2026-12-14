"""Hearthwork marking page 7 of 2026-12-14: teaching cards T11 (B045) and T12 (B046). Run from the repository root."""
import hashlib, json, sys
sys.path.insert(0, "tools/humanization")
import suggestion_review as sr
A = "articles/hearthwork/"; ART = A + "HUMANIZED-SO-FAR.md"
md = open(ART, encoding="utf-8").read(); bl = sr.blocks(md, whole=True)
H = "https://www.pangram.com/history/"
def link(n, u): return f"[{n}]({H}{u})"
WHOSE = "he asked: \"don't stop until you need me\" (2026-12-10 14:49 UTC) and \"do as much as you can until you have important teaching examples for me to help you with\" (00:14 UTC); the words are the post's as it stands, with the guide catch-up"
H11 = [("t1", "273bd0d0-72fb-4aad-b0c6-965f56bc6eea"), ("t2", "391f04f8-d2d3-4cad-a5e9-fe4691f0837d"), ("t3", "deaf7a6b-5275-44eb-9366-850dd5e49038"),
       ("t4", "3a585c98-eda6-4fcb-80f1-535577ba16e9"), ("t5", "30f34fe5-dda8-462d-9190-2715d5e6c151"), ("t7", "d6c9c275-0bf4-4357-a6bf-7d0c8a6e536c"),
       ("t8", "086301c7-8a21-4d6a-ba74-cc7f814d840e"), ("t9", "692f829a-9efb-473b-9d15-7a165784d76e"), ("t10", "08d53ac5-cec1-4cfe-a35c-bb1f5660d327"),
       ("t11", "6b348185-4a8f-43df-af96-30f8becab990")]
H12 = [("t1", "1abed902-668d-48a0-83bf-061fed81e499"), ("t2", "c8888043-a821-4a3b-a8f7-f7ffe9ac4fe2"), ("t3", "c748a62d-3cc5-46f4-8784-9932ba446efa"),
       ("t4", "2ddebb0c-b234-4668-91de-0a48b2ebcc7d"), ("t5", "99e9133f-a7fc-4e58-baf8-559c77d45bf0"), ("t6", "7b94db7c-c271-4f12-bc2c-86a180e0373d"),
       ("b-t1", "d2a0ed6a-08d6-4a11-bb54-7cb9716e312d"), ("b-t2", "de12bf41-1e9e-4619-a60a-2b04103d0a99"), ("b-t3", "e880d32a-1865-4adf-a3fe-0e816d020db2"),
       ("b-t4", "68f8ee9c-71fa-4d03-81ca-60beff10e021")]
BASE = f"AI High in the baseline, with the rest of its section ([hw-base]({H}50ac8b6e-fdef-4a0f-a62c-a9ed285b27c3))."
i11, s_, e_ = sr.find_quote(bl, "Quaker clearness committees, twelve-step rooms")
b11 = sr.block_text(bl, i11)
T11 = {"id": "T11", "type": "teach", "advice": "edit", "keep_label": "leave it for now", "whose": WHOSE,
  "title": "The traditions that already do this", "spans": [{"block": i11, "start": 0, "end": len(b11)}],
  "reading": BASE,
  "tested": ("Ten tries, all AI. My closest read Human Low 15, then AI Low 15 and AI High 73 ([t9](" + H + "692f829a-9efb-473b-9d15-7a165784d76e)): "
             "“You can find parts of this in groups that have almost nothing else in common. Quakers do it in clearness committees, and twelve-step programs do it in their rooms. "
             "Some Buddhist sanghas talk over their practice together, and back in nineteenth-century England, working-class friendly societies did a version of it too, before insurance companies took over the mutual aid they used to provide. "
             "You’ll also see it in restorative circles in Brazil’s favelas, and in Forum, which intentional communities in Germany and Portugal use, and most of these have some kind of ritual to set the time apart.”"),
  "why": ("Each try started from my closest and changed what your ways mark: the list in one sentence (your T6 shape), the list taken apart with what each group is for (your T5), "
          "the summary list cut because equal turns, attention and staying together already say B044 again (your T6, overcompletion), the friendly societies tied to your B027 line about mutual-aid societies and insurance companies, "
          "and a bracket as in B046 below. Only the opener ever read Human: "
          + ", ".join(link(n, u) for n, u in H11) + "."),
  "advice_note": ("Keep: Quaker clearness committees, twelve-step rooms, Buddhist sanghas with practice discussions, the working-class friendly societies of nineteenth-century England, "
                  "restorative circles in Brazilian favelas and the Forum practice of intentional communities in Germany and Portugal all refine parts of this; the details differ. "
                  "The original then lists what keeps coming back (equal turns, disciplined attention, ongoing relationship, a ritual marking the time). "
                  "B044 just above already says the first three, so my closest keeps only the ritual; put the list back if you meant it as the payoff."),
  "sense": "Read after B044 (sit down, listen, take turns, keep meeting): it follows, and B046 picks it up with “What’s new”.",
  "ask_because": "ten wordings, each from my closest, read AI past the opener; a list of named traditions is the kind of paragraph you could teach me most from now",
  "card_after": i11}
i12, s_, e_ = sr.find_quote(bl, "Our moment also allows a specific synthesis")
b12 = sr.block_text(bl, i12)
T12 = {"id": "T12", "type": "teach", "advice": "edit", "keep_label": "leave it for now", "whose": WHOSE,
  "title": "What Hearthwork puts together", "spans": [{"block": i12, "start": 0, "end": len(b12)}],
  "reading": BASE,
  "tested": ("Ten tries. My closest reads Human High for its first 84 words, then AI Low 37 on the last sentence ([b-t2](" + H + "de12bf41-1e9e-4619-a60a-2b04103d0a99)): "
             "“What’s new is that we can now put all of this together. Hearthwork keeps RC’s basic form and adds what I think it was missing, which is "
             "[inner child reparenting](http://innerchild.u-dont-exist.com/) and body work, like the Somatic Experiencing in my [Somatic Therapies guide](http://somatic.u-dont-exist.com/) and polyvagal theory. "
             "I also borrowed Eugene Gendlin’s Focusing for things that don’t have words yet (it listens to the vague felt sense in your body), Quaker clearness for big decisions, and restorative circles for conflict and harm. "
             "And since RC’s shadow was all that authority piling up around its founder, I put in safeguards against that, plus the sexual misconduct, financial exploitation and punishing people for leaving that other older groups fell into.”"),
  "why": ("The first six tries split the eight sources into sentences and tied them to what B023 says RC lacked; all read AI. What turned the first 84 words Human was linking your two guides where their subjects come up (as your B017 does) "
          "and the borrowed practices in one sentence with a bracket for Focusing. The safeguards sentence then read AI in three forms: as a list after one clause, split into an announcement and its list (way 76), and with the failures said as two things: "
          + ", ".join(link(n, u) for n, u in H12) + "."),
  "advice_note": ("Keep: we can take RC’s basic peer-counseling form; add inner child and reparenting practices; somatic awareness from Somatic Experiencing and polyvagal theory; "
                  "Eugene Gendlin’s Focusing for what hasn’t found words yet; Quaker clearness for discernment; restorative circles for conflict and harm; "
                  "safeguards against concentrated authority, sexual misconduct, financial exploitation and penalties for leaving. "
                  "My additions are tie-ins: the two guide links, “what I think it was missing” (your B023), and “RC’s shadow” (your B025). "
                  "I cut the last line, “The resulting methodology can hold more than any one of those sources held alone”, as a rounding-off line with “hold” (ways 72, 73); "
                  "the Somatic guide names Somatic Experiencing but not polyvagal theory, so the link sits on Somatic Experiencing only."),
  "sense": "Read after B045 (the traditions): “What’s new” answers it, and B047 (“That’s what my two manuals are for”) follows from it.",
  "ask_because": "ten wordings: my closest passes everything but the safeguards sentence, which read AI in three forms, and the guide links and RC tie-ins are my additions for you to keep or cut",
  "card_after": i12}
R = {"format": "joel-suggestion-review-v1", "review_id": "hearthwork-20261214", "title": "Hearthwork: teaching cards T11 and T12",
  "intro": ["Your T9 and T10 are in, and the ledger now notes a line that announces what’s coming (way 76). Since then, each try from my closest one: "
            "B035 passed High 63, B040 High 78 (its “Second,” is now “And even if there were enough of them,”), B044 High 57, and B047 with B048 High 84. "
            "T11 and T12 are the two that ten tries each didn’t pass."],
  "git_file": A + "review/REVIEW-20261214.html",
  "article": {"file": ART, "sha256": hashlib.sha256(md.encode()).hexdigest()}, "whole": {"file": ART, "sha256": hashlib.sha256(md.encode()).hexdigest()},
  "built": "2026-12-14", "links": {"guide": "https://hearthwork.u-dont-exist.com", "review": "https://github.com/u-dont-existDOTcom/joel-articles/blob/main/articles/hearthwork/review/REVIEW-20261214.md"},
  "types": {"teach": {"label": "Teach me", "about": "a paragraph every try of mine read AI on"}}, "suggestions": [T11, T12]}
json.dump(R, open(A + "review/REVIEW-20261214.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
out = ["# Hearthwork marking page 7, 2026-12-14 (cards T11, T12)", "", "Interactive page: the artifact linked in the chat. Article: [HUMANIZED-SO-FAR.md](../HUMANIZED-SO-FAR.md).", ""]
for c, b in ((T11, b11), (T12, b12)):
    out += [f"## {c['id']}: {c['title']}", ""]
    for k, lab in [("reading", "Pangram on the stretch"), ("tested", "My best try"), ("why", "Why"), ("advice_note", "My advice"), ("ask_because", "Why it needs you")]:
        out.append(f"- **{lab}:** {c[k]}")
    out += ["", "Before:", "", "> " + b, ""]
open(A + "review/REVIEW-20261214.md", "w", encoding="utf-8").write("\n".join(out))
print("ok")
