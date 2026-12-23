"""Hearthwork marking page of 2026-12-23: the nine sections Pangram 4.2 reads AI by themselves, for Joel to humanize (T17 to T25).

He asked for them (2026-12-23 22:22 UTC): "why don't you give me the top 10 sections you want me to humanize and then you
can extract the rules from the humanizations?". The tenth is in the neuro de-armoring article (the potassium target) and
goes to him in chat. Run from the repository root."""
import hashlib, json, sys
sys.path.insert(0, "tools/humanization")
import suggestion_review as sr
A = "articles/hearthwork/"; ART = A + "HUMANIZED-SO-FAR.md"
md = open(ART, encoding="utf-8").read(); bl = sr.blocks(md, whole=True)
H = "https://www.pangram.com/history/"
WHOSE = "he asked: \"why don't you give me the top 10 sections you want me to humanize and then you can extract the rules from the humanizations?\" (2026-12-23 22:22 UTC)"
AST = "not asked for these: twenty whole texts by GPT 6.3 Astra and three other ChatGPT models read 100% AI on 4.2 the same evening, and Astra's rewrite of B053 to B060 made that stretch worse (checks/pangram42-20261223/RESULTS-R1.md)"
C = [  # id, title, first words of each paragraph, reading in words, history id, what has to stay
 ("T17", "RC and the village", ["I’m not saying RC’s path is wrong"], "AI, all Low", "7d72b314-fdff-453c-acbe-55b379a97b5c",
  "RC and Hearthwork can complement each other; activism works inside the institutions that replaced the village; alone it won't bring the village back."),
 ("T18", "What tradition does better", ["Some parts of Hearthwork work best", "This is where I think Hearthwork really has something to add"], "AI, Low 125 and Medium 14 words", "580e11fb-dd61-4ff6-b9ae-286b1f14086c",
  "The clearness committee before the elders, with the marriage example; many cultures were harsh with kids and had no reparenting, which was only worked out in the twentieth century; titration with its gloss, and felt-sense work. You already fixed the second paragraph once (T13), and it passed on 4.1."),
 ("T19", "Gender limits what we feel", ["In most cultures, which feelings"], "AI, High 90 of 104 words", "30800366-cb39-4811-a7d1-2bb54254871c",
  "Which feelings boys and girls learn to hide; a feeling you can't let yourself feel can't be discharged; why the other gender in the room can block it. This is the paragraph from my last message."),
 ("T20", "Learning to love an entity, and the open door", ["My friend had already been practicing self-love", "An exorcism, a sacred recitation"], "AI, High 85, Medium 21 and Low 52 words", "4dea1035-4c8f-407b-b429-5f7628daca8c",
  "It took hours because she was still learning; an exorcism can work and you can still end up where you started; an unparented child will attach even to an entity; reparenting closes the door; the entity may have been real."),
 ("T21", "Shadow or entity?", ["Sometimes what’s coming at you from outside", "What I’d ask myself is"], "AI, High 120 and Medium 37 words: the worst of the nine", "3b64dd5f-8bb5-4fc5-b8cf-20f6fb15df43",
  "It can be shadow, entity or both tangled; your test question; softens and can be taken back in means shadow, a foreign agenda that can't stand the love means entity; you'll get it wrong both ways at first."),
 ("T22", "When your clan decides who you marry", ["And what good is reparenting going to do you"], "AI, all Low", "868b0daa-a8cf-44d0-9c4e-26f431599dd2",
  "Oppressive systems undermine your capacity to act and reparenting gives it back; political action is still needed; being able to heal doesn't make patriarchy, caste, violent orthodoxy or clan duties acceptable."),
 ("T23", "Forgiveness on no schedule", ["I do think that to heal", "Then again, if you stay resentful forever"], "AI, High 50, Medium 25 and Low 65 words", "40dc03d9-a084-4550-8a83-3225c6cf395e",
  "You eventually need to forgive, but not on a schedule; forced early forgiveness is spiritual bypassing; safety, boundaries and accountability don't wait for it; staying resentful keeps the wound active; the three questions about the person who hurt you."),
 ("T24", "Hurt people hurt people", ["You may have heard “hurt people hurt people”"], "AI, Low 88 and Medium 23 words", "05d812df-d197-462d-8078-d5e2bb8a718d",
  "Given their conditioning it was the only thing they were going to do; they're still responsible; boundaries and the law don't change; you can stay away for good and still forgive."),
 ("T25", "Keeping promises to your little one", ["Now say you promise your little one"], "AI, Low 70 and Medium 26 words", "564ed370-0fc5-48f0-a84e-3e70bcee18eb",
  "The financial mess you go back to avoiding; why they'd stop believing you; the Protector earns trust through small kept promises; sometimes you leave a relationship that's getting less safe."),
]
S, texts = [], {}
for cid, title, starts, read, u, keep in C:
    spans = []
    for q in starts:
        i, s, e = sr.find_quote(bl, q); spans.append({"block": i, "start": 0, "end": len(sr.block_text(bl, i))})
    texts[cid] = [sr.block_text(bl, x["block"]) for x in spans]
    S.append({"id": cid, "type": "teach", "advice": "edit", "keep_label": "leave it for now", "whose": WHOSE, "title": title, "spans": spans,
      "reading": f"By itself, on 4.2: {read} ([result]({H}{u})).",
      "why": "It reads 100% AI by itself, so whatever you change to turn it Human shows which change did it. Check each try in the web app and leave them in your history: I read every step from there, and the tries that fail teach as much as the one that passes.",
      "advice_note": "What it says now, so nothing gets lost: " + keep + " Change any of it if it's wrong. If you slip somewhere, I'll fix it.",
      "sense": "Not read again for this page: you're rewriting it, and I read your version for slips and facts when it comes back.",
      "ask_because": "you asked for the sections to humanize yourself", "astra_unavailable": AST,
      "spent_because": "he asked to humanize these himself; my earlier tries at them were for 4.1, and on 4.2 no text by a general model has passed (0 of 20)", "card_after": spans[-1]["block"]})
R = {"format": "joel-suggestion-review-v1", "review_id": "hearthwork-20261223", "title": "Hearthwork: nine sections to humanize for Pangram 4.2",
  "intro": ["Each of these nine reads 100% AI by itself on Pangram 4.2. Press Edit on a card and write it your way, in any order. Export when you've done some; it doesn't have to be all nine.",
            "Your tries stay in your Pangram history, and that's where I read which change flipped it."],
  "git_file": A + "review/REVIEW-20261223.html",
  "article": {"file": ART, "sha256": hashlib.sha256(md.encode()).hexdigest()}, "whole": {"file": ART, "sha256": hashlib.sha256(md.encode()).hexdigest()},
  "built": "2026-12-23", "links": {"guide": "https://hearthwork.u-dont-exist.com", "review": "https://github.com/u-dont-existDOTcom/joel-articles/blob/main/articles/hearthwork/review/REVIEW-20261223.md"},
  "types": {"teach": {"label": "Humanize", "about": "a section that reads AI by itself on Pangram 4.2"}}, "suggestions": S}
json.dump(R, open(A + "review/REVIEW-20261223.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
out = ["# Hearthwork marking page, 2026-12-23 (cards T17 to T25)", "", "Interactive page: the artifact linked in the chat. Article: [HUMANIZED-SO-FAR.md](../HUMANIZED-SO-FAR.md).", ""]
for c in S:
    out += [f"## {c['id']}: {c['title']}", ""] + [f"- **{lab}:** {c[k]}" for k, lab in (("reading", "Pangram"), ("advice_note", "What it says"))] + ["", "Now:", ""] + ["> " + t + "\n" for t in texts[c["id"]]]
open(A + "review/REVIEW-20261223.md", "w", encoding="utf-8").write("\n".join(out))
print("ok", [len(" ".join(t).split()) for t in texts.values()])
