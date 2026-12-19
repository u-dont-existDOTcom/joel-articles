"""Hearthwork manuals, marking page 7 (2026-12-19): the whole group manual after GPT 6.3 Astra put Joel's July claims
back (his answers of 2026-12-18 22:35 UTC on cards M1-M15: "so just humanize without changing claims").

Every card shows the exact previous wording in full (R-card-shows-before, his words on M5: "make sure you always give me
the exact previous wording to compare with"): July's text, the wording before the restoration (GROUPS-HUMANIZED.md as
it was) and, where it changes, the wording now on the page. Run from the repo root after the candidate passes Pangram:

  python3 articles/hearthwork/work/build_review_restore.py
"""
import hashlib, json, os, re, sys
sys.path.insert(0, "tools/humanization")
sys.path.insert(0, "articles/hearthwork/work")
import suggestion_review as sr
import apply_restore as ar

A = "articles/hearthwork/"; M = A + "manuals/"
JULY = open(M + "GROUPS-ORIGINAL-20260722.md", encoding="utf-8").read().split("\n")
_, before_blocks = ar.parse_blocks(open(M + "GROUPS-HUMANIZED.md", encoding="utf-8").read())
BEFORE = dict(before_blocks)
cand = open(A + "checks/restore/CANDIDATE.md", encoding="utf-8").read()
_, now_blocks = ar.parse_blocks(cand)
NOW = dict(now_blocks)
page = re.sub(r"<!-- G\d{3}[a-z]? -->\n", "", cand.split("<!-- G001 -->", 1)[1] if "<!-- G001 -->" in cand else cand)
page = re.sub(r"^\n+", "", page)
PAGE = M + "review/PAGE-RESTORE.md"
open(PAGE, "w", encoding="utf-8").write(page)
bl = sr.blocks(page, whole=True)


def july(a, b):
    """July lines a..b (1-based, inclusive), blank lines dropped."""
    return "\n\n".join(l for l in JULY[a - 1:b] if l.strip())


def was(*ids):
    return "\n\n".join(BEFORE[i] for i in ids if i in BEFORE)


def now(*ids):
    return "\n\n".join(NOW[i] for i in ids if i in NOW)


def quoted(label, text):
    return "%s:\n\n%s" % (label, "\n".join("> " + l if l.strip() else ">" for l in text.split("\n")))


def span(q):
    i, a, b = sr.find_quote(bl, q)
    return i, {"block": i, "start": a, "end": b}


cards = []


def restored(cid, title, quote, question, july_lines, ids, extra_why="", advice_note="", ask_because=""):
    i, sp = span(quote)
    why = [extra_why] if extra_why else []
    why.append(quoted("Your July wording, in full (lines %d–%d)" % july_lines, july(*july_lines)))
    why.append(quoted("The wording before this pass, in full", was(*ids)))
    why.append("The wording now is on the page above this card.")
    cards.append({"id": cid, "type": "meaning", "title": title, "advice": "ask", "question": question,
                  "why": "\n\n".join(why), "stays": "the restored wording, as it now reads",
                  "advice_note": advice_note or "I'd keep it: it says what you said in July, in plain words.",
                  "ask_because": ask_because or "you asked to see July's wording beside the new one before deciding",
                  "spans": [sp], "card_after": i})


restored("R1", "Memory reconsolidation, back to what you said (M5)", "How does memory reconsolidation work?",
         "Session 4's note on memory reconsolidation now keeps every claim of July's in plain words, in one person, "
         "with no closing question. Keep it this way?", (629, 634), ["G196", "G197", "G198", "G199"])
restored("R2", "The four ages and attachment styles, back to what you said (M6)", "Here’s what you learn at four different ages",
         "The four ages and the attachment styles now say what July said, including that what helps one pattern "
         "retraumatizes another. Keep it this way?", (719, 742),
         ["G231", "G232", "G233", "G234", "G235", "G236", "G237", "G238", "G239"],
         extra_why="Research on children, as you asked: Leerkes and Wong (2012) watched 98 sixteen-month-olds with "
                   "their mothers; avoidant infants turned to their mothers less and resistant infants were more "
                   "distressed and sought more physical comfort (https://pmc.ncbi.nlm.nih.gov/articles/PMC3422878/). "
                   "A caregiver handout from the University of Washington's CBT+ program gives anxious children more "
                   "reassurance and lets avoidant children choose closeness at their own pace "
                   "(https://uwhatc.uw.edu/wp-content/uploads/2022/07/Attachment-Explanation-for-Caregivers-2.pdf). "
                   "I found no study on children that compares outcomes when the wrong kind of help is given, so the "
                   "couples paper stays where the manual talks about adults (G237).")

i9, sp9 = span("What does this have to do with the rest of Hearthwork?")
cards.append({"id": "R3", "type": "question", "title": "Session 9: the body, and July's sentence on patriarchy (M9)",
              "advice": "ask",
              "question": "July's claims about the body are back, naming Somatic Experiencing and TRE, and the two "
                          "sentences you asked about are gone. July's sentence on patriarchy, caste and authoritarian "
                          "governance is still out. Put it back?",
              "why": "\n\n".join([
                  quoted("Your July wording, in full (line 995)", july(995, 995)),
                  quoted("The wording before this pass, in full (P26 and P27 on the G4 page)", was("G333", "G334")),
                  "The two new paragraphs are on the page above this card. Sources for the somatic therapies: "
                  "Payne, Levine and Crane-Godreau (2015) set out Somatic Experiencing's theory "
                  "(https://pmc.ncbi.nlm.nih.gov/articles/PMC4316402/); a scoping review by Kuhfuß and colleagues "
                  "(2021) finds early evidence that SE helps with PTSD symptoms, in studies of mixed quality "
                  "(https://pmc.ncbi.nlm.nih.gov/articles/PMC8276649/); TRE Global describes David Berceli's method "
                  "(https://treglobal.org/what-is-tre/)."]),
              "stays": "the patriarchy sentence stays out",
              "advice_note": "I'd leave it out: you leaned that way, and the article already gives your own account "
                             "of patriarchy in Part 1. The ending you can see on the page keeps July's point that "
                             "suppression is the problem at every scale.",
              "ask_because": "it's a claim of yours about history that you said you weren't sure about keeping",
              "spans": [sp9], "card_after": i9})

restored("R4", "The body releases what it holds (M2, decided by your M9 answer)",
         "Crying, trembling, breathing, laughing and shaking release", "The M2 card said its answer would decide these passages, and your M9 answer did: July's claim "
         "that crying, trembling, breathing, laughing and shaking release what the body holds, whether or not anybody "
         "hears the story, is back in the Preface, Session 4 and the grief passage. Keep it?", (217, 225),
         ["G047", "G048", "G049", "G050"],
         ask_because="you didn't answer M2 itself, and I took the answer from what you said on M9")

i1, sp1 = span("including in ZEGG and Tamera")
b1 = sr.block_text(bl, i1)
cards.append({"id": "M1", "type": "meaning", "title": "ZEGG and Tamera: named harms or not (again)", "advice": "leave",
              "approve_label": "put July's sentence back", "spans": [sp1],
              "edits": [{"block": i1, "before": b1, "after": b1.replace(
                  "I’d be as interested in what’s gone wrong in a community as in what I could learn from it, including in ZEGG and Tamera, whose work with intimacy we’ll get to shortly.",
                  "ZEGG and Tamera, whose work with intimacy we’ll get to shortly, have histories of boundary violations and of too much revolving around their founders, and I’d be as interested in what’s gone wrong there as in what I could learn from them.")}],
              "what": quoted("Your July wording, in full (line 195)", july(195, 195)) + "\n\n" +
                      quoted("The wording now (unchanged by this pass)", NOW.get("G037", "")),
              "why": "You left this card open. Under your new rule a claim stays and a card asks, so I'm asking again "
                     "rather than deciding. It's a factual claim about two named communities, and I found no source "
                     "showing boundary violations there; what I found was Tamera's 2025 disavowal of a 1972 chapter by "
                     "its founder (https://www.tamera.org/disavowal-statement-1972-sadism-masochism) and ZEGG's early "
                     "controversies (https://en.wikipedia.org/wiki/ZEGG_(community)).",
              "stays": "the sentence as it now reads, with no named harm",
              "deciding": "whether the manual names harms at ZEGG and Tamera",
              "advice_note": "If you have a source, approve and I'll link it; if not, I'd leave it as it is.",
              "ask_because": "it's a factual claim about two named communities that I couldn't find a source for",
              "found_by": "card M1 on page G1, left open"})

i4, sp4 = span("Make sure everybody knows what credentials you do and don’t have")
b4 = sr.block_text(bl, i4)
cards.append({"id": "M4", "type": "meaning", "title": "Does the disclaimer protect the coordinator? (again)", "advice": "leave",
              "approve_label": "put July's sentence back", "spans": [sp4],
              "edits": [{"block": i4, "before": b4, "after": b4.rstrip() + " Legally, saying so protects whoever’s coordinating."}],
              "what": quoted("Your July wording, in full (line 443)", july(443, 443)),
              "why": "You left this card open. Whether a disclaimer protects anybody depends on where you live and "
                     "what you're doing, and the next paragraph already tells anyone teaching an ongoing or paid "
                     "class to ask a local lawyer.",
              "stays": "the paragraph as it now reads",
              "deciding": "whether the manual promises that the disclaimer gives legal protection",
              "advice_note": "I'd leave it out, so nobody skips asking the lawyer.",
              "ask_because": "it's a legal claim, and a flat promise of protection could make a coordinator skip the lawyer",
              "found_by": "card M4 on page G2, left open"})

i12, sp12 = span("I know what you’ve been through")
b12 = sr.block_text(bl, i12)
cards.append({"id": "M12", "type": "meaning", "title": "The Vow: “what happened to you” or “what you’ve been through” (again)",
              "advice": "leave", "approve_label": "put “I know what happened to you” back", "spans": [sp12],
              "edits": [{"block": i12, "before": b12, "after": b12.replace("I know what you’ve been through", "I know what happened to you")}],
              "what": quoted("Your July Vow, in full (lines 2066–2082)", july(2066, 2082)),
              "why": "You left this card open. Astra's reason for the change: the Memory section asks counselors not "
                     "to settle what happened, and “I know what happened to you” could be read as vouching for a "
                     "particular memory.",
              "stays": "Astra's line", "deciding": "which words the adult uses about the past in the longer Vow",
              "advice_note": "I'd keep Astra's line, to fit the Memory section; your template says to adapt the words.",
              "ask_because": "it changes a line of your Vow template, which may be words you chose",
              "found_by": "card M12 on page G6, left open"})

iq, spq = span("first used clearness")
cards.append({"id": "R5", "type": "research", "title": "The Quakers and clearness: a correction", "advice": "ask",
              "question": "The Clearness Committee passage now says the Quakers first used clearness for marriage and "
                          "membership and now also use it for personal decisions. Keep the correction?",
              "why": "\n\n".join([quoted("Your July wording (line %d)" % next(n for n, l in enumerate(JULY, 1) if "originally used for marriage" in l),
                                         next(l for l in JULY if "originally used for marriage" in l)),
                                  quoted("The wording before this pass, in full", was("G299")),
                                  "Philadelphia Yearly Meeting's Faith and Practice: \"The term clearness referred "
                                  "originally to clearness from other marriage commitments\" "
                                  "(https://www.pym.org/faith-and-practice/guidelines-and-procedures/quaker-marriage-procedure/securing-meeting-approval/). "
                                  "Britain Yearly Meeting's guidance says meetings for clearness have long been used by "
                                  "couples considering marriage, and for membership "
                                  "(https://quaker.org.uk/documents/clearness-meeting-guidance-2012)."]),
              "stays": "the corrected sentence",
              "advice_note": "I'd keep it: the rest of the passage is as you wrote it.",
              "ask_because": "it corrects a fact you wrote, and your rule says a correction goes on a card",
              "spans": [spq], "card_after": iq})

ir, spr = span("Before you share a recording outside the group")
cards.append({"id": "R6", "type": "question", "title": "Recordings: who keeps them, and for how long?", "advice": "ask",
              "question": "Now that a session can be recorded with everyone's written yes, should the agreements say "
                          "who keeps a recording and when it's deleted?",
              "why": "Your M14 answer is in all four places (G402, the two agreements and the remote-meeting rules): "
                     "a written yes from everyone to record, and anonymization, the members' permission or both "
                     "before sharing outside the group. Nothing says yet who holds the recording or for how long. "
                     "You gave two reasons for recording, that it can make abuse visible and that people can learn "
                     "from it; a recording kept for the first may need to last longer than one kept for the second.",
              "stays": "the four places as they now read",
              "advice_note": "Write how you'd like it handled, or leave it to each group to decide when they agree to record.",
              "ask_because": "it's a rule only you can set, and it follows from your M14 answer",
              "spans": [spr], "card_after": ir})


def tries_line(b):
    """Every Pangram reading of block b in this pass, with its link."""
    out = []
    for f, pfx, name in [("RESULTS-SINGLES.json", "hwr-", "the restoration"), ("RESULTS-FIX1.json", "hwr1-", "round 1"),
                         ("RESULTS-FIX2.json", "hwr2-", "round 2"), ("RESULTS-FIX3.json", "hwr3-", "round 3"),
                         ("RES-fix4.json", "hwr4-", "round 4"), ("RES-fix5.json", "hwr5-", "round 5")]:
        path = A + "checks/restore/" + f
        if not os.path.exists(path):
            continue
        r = json.load(open(path, encoding="utf-8")).get(pfx + b)
        if r:
            out.append("%s [%s: %s](https://www.pangram.com/history%s)" % (name, r[0], r[1], r[2]))
    return "; ".join(out)


TRY6 = dict((bid, body) for kind, bid, body in ar.parse_restore(open(M + "astra/Hearthwork-Restore-Try6.md", encoding="utf-8").read()))
ASTRA_REPLY = open(M + "astra/astra-reply-20261219-0344-tells.md", encoding="utf-8").read()
CHAT = "https://chatgpt.com/g/g-p-6a5d356ea2bc8191b535f9d0a0b13574-article-skill-latest/c/6b2499bb-7664-83e9-8bd2-f02d157c925b"


def astra_said(b):
    m = re.search(r"\*\*%s\.\*\* (.*?)\n" % b, ASTRA_REPLY)
    return m.group(1).strip()


def reading_of(f, key):
    r = json.load(open(A + "checks/restore/" + f, encoding="utf-8")).get(key)
    return "%s, %s ([link](https://www.pangram.com/history%s))" % (r[0], r[1], r[2])


def teach(cid, title, quote, b, cur_res, tells, deciding):
    i, sp = span(quote)
    before = sr.block_text(bl, i)
    cards.append({"id": cid, "type": "teach", "title": title, "advice": "approve", "spans": [sp], "card_after": i,
                  "approve_label": "use Astra's try 6",
                  "edits": [{"block": i, "before": before, "after": TRY6[b]}],
                  "what": "My best try, Astra's sixth, built on its own diagnosis of what still reads AI. The version on "
                          "the page above is the fifth.",
                  "why": "I can't find any more AI tells here; these are the ones we fixed: " + tells + " Can you help "
                         "show me the tells I'm missing? Every try by itself: " + tries_line(b) + "; try 6 " +
                         reading_of("RES-try6.json", "hwr6-" + b) + ".",
                  "astra": "Asked in ChatGPT (" + CHAT + ", 19 December, 03:40 UTC). Its answer: " + astra_said(b),
                  "reading": "The version on the page by itself: " + cur_res + ".",
                  "tested": "Try 6 by itself: " + reading_of("RES-try6.json", "hwr6-" + b) + ".",
                  "stays": "every step and condition, in its order",
                  "deciding": deciding,
                  "advice_note": "Revise, with your version, if you can see what makes it read AI. Whatever you show me "
                                 "here I'll apply to the other forms and protocols that read the same way (the "
                                 "participant agreement, the intake form, the feedback channels, the keeper's rules and "
                                 "the protocol card).",
                  "ask_because": "six tries by a model have all read AI High, and your fixes are what teach the rest"})


teach("T1", "The first three steps of the safety protocol: six tries, all AI", "You can’t leave somebody alone in immediate danger", "G448",
      reading_of("RES-fix4.json", "hwr4-G448"),
      "the numbered steps say why where it helps (hanging up would amount to walking out of the room), the four "
      "questions are said aloud as you'd ask them, and no two steps open the same way.",
      "Your version of these steps goes in as yours; the order of the steps stays as it is.")
teach("T2", "The informal agreement: six tries, all AI", "Any of us can say “I’d rather not”", "G611",
      reading_of("RES-fix4.json", "hwr4-G611"),
      "it's in the group's own voice, items are grouped into short paragraphs, the reasons come in passing, and the "
      "entries no longer start the same way.",
      "Your version of the agreement goes in as yours; every condition and blank stays.")


def question(cid, title, quote, q, why, advice_note, ask_because, typ="question"):
    i, sp = span(quote)
    cards.append({"id": cid, "type": typ, "title": title, "advice": "ask", "question": q, "why": why,
                  "stays": "the text as it now reads", "advice_note": advice_note, "ask_because": ask_because,
                  "spans": [sp], "card_after": i})


question("R7", "Safety protocol: when staying puts the helper in danger, or the call drops", "You can’t leave somebody alone in immediate danger",
         "What should a peer do if staying with the person would put the peer in danger, or a remote call drops in the middle of the protocol?",
         "Astra raised this: the protocol says never to leave somebody alone in immediate danger and to stay on the "
         "call, and it already has everybody confirm where they are at the start of each remote session, but it says "
         "nothing about either case.",
         "My suggestion: if staying would put you in danger, get yourself somewhere safe and call emergency services "
         "for them; if the call drops, call back at once, and if you can't reach them and believe they're in danger, "
         "call emergency services for the place they told you at the start.",
         "it's a safety rule only you can set")
question("R8", "Intake form: ask about suicidal thoughts and means separately?", "Are both of these true for you?",
         "Should the intake form ask separately whether someone is actively thinking about suicide and whether they have the means?",
         "July asks about both together, and the form still does. Astra pointed out that a single no can hide active "
         "thoughts without means, which a coordinator would want to know about.",
         "I'd ask them separately, so the coordinator knows when to have the optional call.",
         "it changes a screening question on your intake form")
question("R9", "Captions and the rule against AI tools", "for captions on video wherever they’re needed",
         "Live captions on most video platforms are made by AI. How should a group with a deaf or hard-of-hearing member meet both the access rule and the rule that all AI tools are off?",
         "The remote-meeting rules ask coordinators to arrange captions where needed and also to have everyone turn all AI tools off.",
         "My suggestion: allow live captions for whoever needs them, with no transcript saved and everybody told before the session.",
         "the two rules contradict each other and only you can say which gives way")
question("R10", "When the keeper tells someone a note was about them", "the keeper tells that person privately that the note concerned them",
         "Should the keeper tell the person privately before the circle that a note concerns them, so they have time to decide whether to answer when it's read?",
         "Your M15 answer has the keeper read the note with names removed and then tell the person privately, so they "
         "can answer in that circle in their own words. Read at the start of a meeting, there may be no moment between "
         "the reading and the reply for a private word.",
         "I'd have the keeper tell them just before the circle begins.",
         "it changes the order of the procedure you agreed to on M15")

R = {"format": "joel-suggestion-review-v1", "review_id": "hearthwork-manuals-restore",
     "title": "Hearthwork group manual: your claims put back",
     "intro": [
         "You asked on 18 December to humanize without changing your claims. GPT 6.3 Astra went through the whole "
         "group manual against July and put back every claim it had weakened, dropped or argued against, except "
         "where the posted article says something different (your newer word) or a source showed a figure or name "
         "was wrong. It also cut its own invented asides, fixed the places that switched between you and I, and "
         "wrote in your answers on M8, M11, M14 and M15.",
         "That changed 381 of the 658 blocks. I checked each one in Pangram with your new account and Astra fixed "
         "the ones below High in further rounds; the numbers and links are in the chat and in the record "
         "(checks/restore/).",
         "Below are cards for what you asked to see (M5, M6, M9) with July's wording, the wording before and the "
         "wording now, the three cards you left open (M1, M4, M12), one factual correction and one question that "
         "follows from your recording answer. Astra also listed about thirty claims it thought might need a source; "
         "since your teaching doesn't need proving, those are in its review, not here."],
     "git_file": M + "review/REVIEW-RESTORE.html",
     "article": {"file": PAGE, "sha256": hashlib.sha256(page.encode()).hexdigest()},
     "whole": {"file": PAGE, "sha256": hashlib.sha256(page.encode()).hexdigest()},
     "built": "2026-12-19",
     "links": {"guide": "https://innerself.love/blog/hearthwork-peer-counseling-manual-for-groups/",
               "review": "https://github.com/u-dont-existDOTcom/joel-articles/blob/main/articles/hearthwork/manuals/review/REVIEW-RESTORE.md"},
     "types": {"meaning": {"label": "Meaning", "about": "where the text says something different from what it said before"},
               "research": {"label": "Research", "about": "a factual claim and what backs it"},
               "question": {"label": "Question", "about": "something only you can decide"},
               "teach": {"label": "For you to teach me", "about": "a text whose Pangram tries are spent below Human High: my best tested version, the tells I see, and room for yours"}},
     "suggestions": cards}
json.dump(R, open(M + "review/REVIEW-RESTORE.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
out = ["# Hearthwork group manual: your claims put back (2026-12-19)", "",
       "Interactive page: the artifact linked in the chat. Text: [PAGE-RESTORE.md](PAGE-RESTORE.md). July original: "
       "[GROUPS-ORIGINAL-20260722.md](../GROUPS-ORIGINAL-20260722.md).", ""] + R["intro"] + [""]
for c in cards:
    out += ["## %s: %s" % (c["id"], c["title"]), ""]
    if c["advice"] == "ask":
        out += ["- **Question:** " + c["question"], "", c["why"], "", "- **My advice:** " + c["advice_note"], ""]
    else:
        out += ["- **If you approve, it reads:** " + c["edits"][0]["after"], "", c["what"], "", "- **Why:** " + c["why"],
                "- **My advice:** " + c["advice_note"], ""]
open(M + "review/REVIEW-RESTORE.md", "w", encoding="utf-8").write("\n".join(out) + "\n")
print("ok", len(cards), len(bl))
