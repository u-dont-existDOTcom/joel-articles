"""Hearthwork marking page 11 of 2026-12-16: the contradictions check's questions and the headings Substack's contents
sidebar cuts off. Run from the repository root."""
import hashlib, json, sys
sys.path.insert(0, "tools/humanization")
import suggestion_review as sr
import toc_sidebar
A = "articles/hearthwork/"; ART = A + "HUMANIZED-SO-FAR.md"
md = open(ART, encoding="utf-8").read(); bl = sr.blocks(md, whole=True)
H = "https://www.pangram.com/history/"
X = "the contradictions read ([its list](https://github.com/u-dont-existDOTcom/joel-articles/blob/main/articles/hearthwork/checks/contradictions-20261216/EXTRACT.md))"


def span(q):
    i, s, e = sr.find_quote(bl, q)
    return i, {"block": i, "start": s, "end": e}


def fits(text, level):
    w = toc_sidebar.width(text); room = toc_sidebar.ROOM[level]
    return w, room


HEADS = [  # (current heading, suggestion, level, why it says the same thing)
    ("When somebody quietly turns you into their therapist", "The friend-as-therapist trap", 1,
     "the section is about friends who make you their therapist without asking, and how to answer them; “quietly” is on your list of words AI overuses"),
    ("Give the care an actual container", "Give the care a container", 2, "one word less"),
    ("Three steps toward Hearthwork", "Three steps to Hearthwork", 2, "one word shorter"),
    ("What Re-evaluation Counseling gave me", "What RC gave me", 1,
     "your published heading began “What RC gave me”; the paragraph before names Re-evaluation Counseling, and the section says “or RC” in its first line"),
    ("Therapy can’t rebuild the village", "Therapy can’t be the village", 1,
     "the section says therapy can’t give us what the village gave; “rebuild” is cut by a few letters"),
    ("The access story doesn’t add up", "The access story fails", 2, "the same claim, shorter"),
    ("The old answer is still available", "The old answer is still here", 2, "the same claim, shorter"),
    ("Secrets, traditions, and gender", "Secrets, traditions, gender", 1, "over by one pixel; the “and” goes"),
    ("What if telling the truth is socially dangerous?", "When truth-telling is risky", 2,
     "the subsection is about secrets that can cost you your marriage, job or church when they travel"),
    ("What belongs to local tradition?", "What tradition does better", 2,
     "the subsection leaves the talky work (disputes, marriage decisions) to elders and local practice"),
    ("Gender changes what can be felt", "Gender limits what we feel", 2,
     "the subsection says which feelings you’re allowed to show depends on your gender"),
    ("On possession, oppression, and the inner adult", "Possession and oppression", 1,
     "the inner adult has its own subsection heading below (“On the inner adult itself”)"),
    ("On possession and unbound entities", "Possession and entities", 2, "the same subject, shorter"),
    ("The discernment between shadow and entity", "Shadow or entity?", 2, "the subsection’s question, as a question"),
    ("On crushing social norms—and why frontal assault often doesn’t work", "Crushing social norms", 2,
     "the frontal-assault point stays in the subsection’s last paragraph (“the fight itself can strengthen the system”)"),
    ("The Hearthwork Manuals (version 2.6)", "The Hearthwork manuals", 1,
     "the version number could go in the first line under it if you want it kept"),
]

cards = []
for n, (old, new, level, why) in enumerate(HEADS, 1):
    i, sp = span(old)
    wo, room = fits(old, level); wn, _ = fits(new, level)
    cards.append({"id": "H%02d" % n, "type": "heading", "title": new, "advice": "approve", "approve_label": "use this heading",
                  "spans": [sp], "edits": [{"block": i, "before": sr.block_text(bl, i), "after": new}],
                  "what": "“%s” → “%s”" % (old, new),
                  "why": "Substack’s contents sidebar cuts the heading off (%.0f of %.0f pixels); the suggestion fits (%.0f). %s." % (wo, room, wn, why[0].upper() + why[1:]),
                  "stays": "what the section is about; the heading level",
                  "deciding": "what the contents sidebar shows for this section: this heading, yours, or the one now (cut off)",
                  "advice_note": "Use it, or write your own in the box: it shows whether your heading fits the sidebar.",
                  "ask_because": "it’s a heading from your published post, and you choose what the contents sidebar says"})

Q = [  # (id, quote to highlight, title, question, why, stays)
    ("C04", "for your whole turn without telling them what it’s about", "A whole session or your turn",
     "Is it right that someone can cry or shake through their own half-hour turn (and not a whole session), as the text now says in B053 and B095?",
     "%s item 4: “a whole session” in B053 and B095 left the peer no turn, while B011 and B117 say turns are equal, half an hour each." % X,
     "your whole turn, in both places; each Human High alone (" + H + "bf2f8a04-0060-44a4-8363-e9910aa0b8aa, " + H + "9ba997ff-5a13-49b7-8a4d-4b5f5598341e)"),
    ("C09", "So reparenting runs through all of this.", "What “all three” were",
     "B019 now says reparenting “runs through all of this”, and no longer faults therapy for being “an hour a week”. Is that right?",
     "%s items 9 and 14: “all three of these” named friends, therapy and Hearthwork, not the three steps above; and “only need it an hour a week” faulted therapy for what a Hearthwork pair also keeps. Your published text had “intermittently” there." % X,
     "the new wording, Human High 83 alone (" + H + "eee4f97f-5a85-47c2-a46f-9702f0e8d8aa)"),
    ("C15", "RC never really explained what discharge is for", "What discharge is for, in RC",
     "B023 says RC never explained what discharge is for, then that in RC discharge is how people heal, and B026 gives RC’s theory that the healing leads to collective change. Do you mean RC never explained how discharge heals (which is where reparenting comes in)?",
     "%s item 15. If so, “never really explained how discharge actually heals” would say it; it would need a check." % X,
     "the text as it is"),
    ("C16", "And to reparent your little one, a baby photo of yourself works fine", "Reparenting with discharge",
     "B053 no longer says “if you want to reparent”, since B023 says discharge without reparenting is the wound repeating itself. Is that right?",
     "%s item 16." % X, "“And to reparent your little one”, Human High 63 alone (" + H + "bf2f8a04-0060-44a4-8363-e9910aa0b8aa)"),
    ("C17", "let them feel their feelings completely", "Feel it completely, or in small doses",
     "B024c (your T8) has the steady parent let the child feel their feelings completely; B024 and B058 (your T13) slow things down and take a hard feeling in small doses (titration). How do the two fit?",
     "%s item 17. One way: completely, but in doses the body can take; that would be a few words in B024c." % X,
     "the text as it is"),
    ("C18", "This ancient knowledge of how to help each other still lives on", "Friendly societies",
     "B045 (your T11) says this knowledge still lives on in groups that endure, and lists the nineteenth-century friendly societies, which it says insurance companies took over. Keep them as history inside that list, or move them out?",
     "%s item 18; B032 also says insurance companies replaced mutual-aid societies." % X, "the text as it is"),
    ("C20", "since traditional communities never had it", "Did any traditional community have reparenting?",
     "B054 now says traditional communities never had reparenting (it said “most”), since B058 (your T13) says it was only worked out in the twentieth century. Is that right?",
     "%s item 20." % X, "“since traditional communities never had it”, Human High 52 alone (" + H + "03deeab0-8ba0-424d-8906-32a6336b3d8e)"),
    ("C23", "one of the very things oppressive systems deliberately undermine", "Deliberate or not",
     "B077 says oppressive systems deliberately undermine your capacity to act; B078 says patriarchy wasn’t men deciding to oppress women but a terrible solution to a real problem. Does “deliberately” stay?",
     "%s item 23. B066 (your T14) also has evil showing up as systems built to dominate people." % X, "the text as it is"),
    ("C28", "who taught you how to parent?", "Who raised your inner adult",
     "B088 now asks “who taught you how to parent?” in place of “who raised your inner adult?”, since B096 keeps the name Inner Adult for what you deliberately develop and calls the rest the parent you inherited. Is that right?",
     "%s item 28." % X, "the new wording, Human High 57 alone (" + H + "4deb3d2e-363e-491b-be98-f5af64a1b99c)"),
]
for cid, q, title, question, why, stays in Q:
    i, sp = span(q)
    cards.append({"id": cid, "type": "ask", "title": title, "advice": "ask", "question": question, "why": why, "stays": stays,
                  "advice_note": "Answer in the box; a yes is enough where the text already holds my fix.", "spans": [sp]})

R = {"format": "joel-suggestion-review-v1", "review_id": "hearthwork-20261216", "title": "Hearthwork: contradictions and headings",
  "intro": ["Every paragraph from B070 to the end now reads Human High throughout when checked by itself, after GPT 6.3 Astra’s humanizing and trim and my review (the paragraph results: https://github.com/u-dont-existDOTcom/joel-articles/blob/main/articles/hearthwork/checks/RESULTS-20261210.md).",
            "Nine questions come from the contradictions check, a fresh reader’s list of statements that can’t both hold. Where the words were a model’s, I fixed them to agree with what you wrote, and each fix reads Human High alone; your answer confirms or overrules it. The reader’s other items I judged not to be contradictions: therapy’s “hour” and its “fifty minutes” (a therapy hour is fifty minutes); the first step “doesn’t even need a partner” (a weekly Hearthwork partner, which step 1 doesn’t need); the self-relationship that other relationships start from, and how it was learned from others (adult life and childhood); a third person joining a pair after a month, and circles of pairs (two ways to grow); fighting like an exorcist often makes it worse, and an exorcism can work for a while; the person who hurt you couldn’t have done otherwise and is still responsible (your published text says understanding doesn’t erase responsibility). Thirteen more the article explains itself.",
            "Sixteen headings are cut off by Substack’s contents sidebar (measured with the sidebar’s own font). Each card has a shorter heading that fits; the box under it tells you whether a heading you write fits."],
  "git_file": A + "review/REVIEW-20261216.html",
  "article": {"file": ART, "sha256": hashlib.sha256(md.encode()).hexdigest()}, "whole": {"file": ART, "sha256": hashlib.sha256(md.encode()).hexdigest()},
  "built": "2026-12-16", "links": {"guide": "https://hearthwork.u-dont-exist.com", "review": "https://github.com/u-dont-existDOTcom/joel-articles/blob/main/articles/hearthwork/review/REVIEW-20261216.md"},
  "types": {"heading": {"label": "Heading", "about": "a heading the contents sidebar cuts off"},
            "ask": {"label": "Question", "about": "two statements that can’t both hold"}},
  "suggestions": cards}
json.dump(R, open(A + "review/REVIEW-20261216.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
out = ["# Hearthwork marking page 11, 2026-12-16: contradictions and headings", "",
       "Interactive page: the artifact linked in the chat. Article: [HUMANIZED-SO-FAR.md](../HUMANIZED-SO-FAR.md).", ""] + R["intro"] + [""]
out += ["## Questions from the contradictions check", ""]
for c in cards:
    if c["type"] == "ask":
        out += ["### %s: %s" % (c["id"], c["title"]), "", "- **Question:** " + c["question"], "- **Why I ask:** " + c["why"], "- **Until you answer:** " + c["stays"], ""]
out += ["## Headings the contents sidebar cuts off", "", "| Card | Now | Suggested |", "|---|---|---|"]
for c in cards:
    if c["type"] == "heading":
        o, nw = c["what"].split(" → ")
        out.append("| %s | %s | %s |" % (c["id"], o.strip("“”"), nw.strip("“”")))
open(A + "review/REVIEW-20261216.md", "w", encoding="utf-8").write("\n".join(out) + "\n")
print("ok", len(cards))
