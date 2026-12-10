"""Build the Hearthwork marking page of 2026-12-10: one teaching card (B007) and the guide catch-up cards.

usage: python3 build_review_20261210.py   (from the repository root)
"""
import hashlib
import json
import sys

sys.path.insert(0, "tools/humanization")
import suggestion_review as sr  # noqa: E402

A = "articles/hearthwork/"
ART = A + "HUMANIZED-SO-FAR.md"
md = open(ART, encoding="utf-8").read()
bl = sr.blocks(md, whole=True)
H = "https://www.pangram.com/history/"


def q(quote, near=None):
    return sr.find_quote(bl, quote, near)


def edit(i, after):
    return {"block": i, "before": sr.block_text(bl, i), "after": after}


sugs = []

# T1: the teaching card, B007.
i, s, e = q("Most of us respond in one of three ways.")
b7 = sr.block_text(bl, i)
sugs.append({
    "id": "T1", "type": "teach", "advice": "edit", "keep_label": "leave it for now",
    "whose": "he asked: \"do as much as you can until you have important teaching examples for me to help you with\" (2026-12-10 00:14 UTC); the words are a model's, in the post as it stands",
    "title": "The three usual responses",
    "spans": [{"block": i, "start": 0, "end": len(b7)}],
    "reading": f"AI High in the baseline section check ([hw-base-02]({H}3634877b-60bc-4159-8b61-798c103cc192)).",
    "tested": (f"My best try reads AI, Medium 60 and High 19 ([t8]({H}12a51f97-7fae-4c66-918b-f4f0f06b7626)): "
               "“There are a few ways people usually try to get out of this, and I’ve yet to see one that really works. "
               "You can keep answering every time they call, until one day their name lights up your phone and you want to throw it in a lake. "
               "You can go a little cold, so people take the hint. Or you finally say no, once, and spend the next three weeks wondering if you’re a terrible person.” "
               ""),
    "why": ("The three paragraphs before it now read Human High, each alone, and what lifted them didn't carry here: opening on the reader "
            "(“If people tend to open up to you…”), a scene the reader lives, and a question answered. This paragraph's job is a list of three "
            "responses that all fail, and every form I tried (statements, If, a question, one joined run, three small scenes, no verdict line) read AI: "
            f"[t1]({H}8ba73232-7984-47d6-b21c-973a31ceaf49), [t2]({H}574678af-2c24-4f5a-81b6-d90630454ecd), [t3]({H}e7336a41-a4ab-4719-83e0-45999efdcbeb), "
            f"[t4]({H}5e7e020e-cf43-45bb-ab81-7f7960ac5fb4), [t5]({H}d3f95d13-12ad-4e74-83e1-1982783e2846), [t6]({H}0632f5fe-0c39-4e94-8c62-608caf3902c7), "
            f"[t7]({H}20d855f9-8e0e-45ce-abad-618102992c6a), [t9]({H}16d01d20-a383-46e2-a653-3544d7f850ae)."),
    "advice_note": ("Your version of this one paragraph would teach me the most: it's the same shape as many later in the article "
                    "(three ways in, three objections, the safeguards), so how you'd take apart a list of options that all fail is what I'd carry. "
                    "Keep the three responses (people-pleasing until you resent them, going cold, saying no once and feeling guilty for weeks) "
                    "and that none of them gives either person what they wanted."),
    "sense": "I read it in its section after the three new paragraphs: it follows, and nothing in it is unclear; the only fault is that it reads AI.",
    "ask_because": "every wording I tried read AI, so this is the paragraph you could teach me the most from",
    "card_after": i,
})

# C1: love borrowed from something bigger (B070), from the guide's Spirit Attacks Teach Love.
i, s, e = q("To love powerfully outward, you have to first have developed deep love for your own inner child.")
t = sr.block_text(bl, i)
after = t.replace("*To love powerfully outward, you have to first have developed deep love for your own inner child.*",
                  "*To love powerfully outward, you first need some real love for your own inner child*, even if at first you borrow it from God, or whatever loving presence fits your tradition, and send it down to your frightened little one.") \
    if "*To love powerfully outward" in t else t.replace(
    "To love powerfully outward, you have to first have developed deep love for your own inner child.",
    "To love powerfully outward, you first need some real love for your own inner child, even if at first you borrow it from God, or whatever loving presence fits your tradition, and send it down to your frightened little one.")
sugs.append({
    "id": "C1", "type": "guide", "advice": "approve", "title": "Borrowing the love, as the guide says",
    "spans": [{"block": i, "start": s, "end": e}], "edits": [edit(i, after)],
    "what": "Adds the guide's way in for someone who can't yet reach that love: borrow it, and send it to your little one first.",
    "why": ("The guide's Spirit Attacks Teach Love now says: “If you’re not able yet (or in the moment) to summon real love for an enemy, you can first "
            "send love to your frightened little one from your adult Nurturer. Many people also find they can borrow support from God, Jesus, angels, "
            "devas, or whatever loving spiritual presence fits their tradition,” and calls that borrowed adulthood. The post's sentence says you have to "
            "have developed deep love first, which leaves a reader with no practice no way in."),
    "stays": "Love as the remedy, the H. story, and that reparenting builds the capacity.",
    "ask_because": "it softens a must into a way in, so the meaning shifts toward the guide's",
    "found_by": "the guide catch-up (live guide read 2026-12-10)",
    "deciding": "whether a reader with no self-love practice yet gets the guide's way in here",
})

# C2: the RC heading.
i, s, e = q("What RC gave me—and what it left out")
sugs.append({
    "id": "C2", "type": "guide", "advice": "approve", "title": "Name RC before the heading uses it",
    "spans": [{"block": i, "start": s, "end": e}], "edits": [edit(i, "What Re-evaluation Counseling gave me")],
    "what": "The heading names Re-evaluation Counseling in full; the section's first sentence already links it.",
    "why": "“RC” appears in the heading and the sidebar before the article has said what it is; a reader skimming the table of contents can't tell.",
    "stays": "The section and its first sentence.",
    "ask_because": "a heading is your call, and this drops “and what it left out” to fit the sidebar",
    "found_by": "the making-sense read",
    "deciding": "the heading's words in the post and its table of contents",
})

# C3: forgiveness from the guide (A09-A11); the working text keeps the post's until his yes.
import re
_al = open(A + "ALIGNED.md", encoding="utf-8").read()
FA = {b: re.search(r"<!-- %s -->\n([^\n]*)" % b, _al).group(1) for b in ("B083", "B084", "B085")}
i, s, e = q("Healing eventually requires forgiveness")
i2, _, _ = q("Understanding does not erase responsibility.")
i3, _, _ = q("People who cannot extend this understanding outward")
sugs.append({
    "id": "C3", "type": "guide", "advice": "approve", "title": "Forgiveness, as the guide has it now",
    "spans": [{"block": i, "start": 0, "end": len(sr.block_text(bl, i))}],
    "edits": [edit(i, FA["B083"]), edit(i2, FA["B084"]), edit(i3, FA["B085"])],
    "deciding": "whether the forgiveness note follows the guide's timing and safety",
    "what": ("Forgiveness can't be put on a schedule; you don't have to forgive first to get safe, set boundaries "
             "or hold someone accountable; you can forgive someone from a distance; and in self-forgiveness you own only what was really yours. "
             "The four steps (responsibility, remorse, rectify, release) stay, since the pairs manual uses them."),
    "why": "These are the guide's Forgiving, Not Forgetting and Forgiving Yourself as they read now; the post said healing requires forgiveness, with no word on timing or safety.",
    "stays": "The inquiry questions, accountability, the four steps, and the last paragraph's two traps.",
    "ask_because": "the section's meaning moves toward the guide's, so it shouldn't go in the post without your yes",
    "found_by": "the guide catch-up",
})

review = {
    "format": "joel-suggestion-review-v1", "review_id": "hearthwork-20261210",
    "title": "Hearthwork: the first teaching card and the guide catch-up",
    "intro": [
        "The whole article as it stands in the working text: the guide catch-up is in (27 small changes and one move, listed in ALIGNMENT-20261210.md), "
        "and the three paragraphs after the hallway heading are humanized, each Human High in one window by itself.",
        "Card T1 is the paragraph you could teach me the most from. C1 to C3 are guide changes that shift meaning, so they wait for you.",
    ],
    "git_file": A + "review/REVIEW-20261210.html",
    "article": {"file": ART, "sha256": hashlib.sha256(md.encode()).hexdigest()},
    "whole": {"file": ART, "sha256": hashlib.sha256(md.encode()).hexdigest()},
    "built": "2026-12-10",
    "links": {"guide": "https://hearthwork.u-dont-exist.com", "review": "https://github.com/u-dont-existDOTcom/joel-articles/blob/claude/hearthwork-20261210/articles/hearthwork/review/REVIEW-20261210.md"},
    "types": {"teach": {"label": "Teach me", "about": "a paragraph every try of mine read AI on"},
              "guide": {"label": "Guide catch-up", "about": "a change from the live Inner Child guide that shifts meaning"}},
    "suggestions": sugs,
}
json.dump(review, open(A + "review/REVIEW-20261210.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("wrote", len(sugs), "cards")
