"""Hearthwork manuals, marking page 8 (2026-12-19): the whole group manual after his answers to page 7 went in.

Cards: the three he never saw on page 7 (M1, M4, M12, which the page hid as "leave" cards: rule R-asked-cards-show),
now as cards he answers, and one question that follows from his R7 answer. Every card shows the exact previous wording
in full (R-card-shows-before). Run from the repo root once the candidate's checks are done:

  python3 articles/hearthwork/work/build_review_p8.py
"""
import hashlib, json, re, sys
sys.path.insert(0, "tools/humanization")
sys.path.insert(0, "articles/hearthwork/work")
import suggestion_review as sr
import apply_restore as ar

A = "articles/hearthwork/"; M = A + "manuals/"
JULY = open(M + "GROUPS-ORIGINAL-20260722.md", encoding="utf-8").read().split("\n")
cand = open(A + "checks/restore/CANDIDATE.md", encoding="utf-8").read()
_, now_blocks = ar.parse_blocks(cand)
NOW = dict(now_blocks)
page = re.sub(r"<!-- G\d{3}[a-z]{0,2} -->\n", "", cand.split("<!-- G001 -->", 1)[1] if "<!-- G001 -->" in cand else cand)
page = re.sub(r"^\n+", "", page)
PAGE = M + "review/PAGE-P8.md"  # under articles/hearthwork/
open(PAGE, "w", encoding="utf-8").write(page)
bl = sr.blocks(page, whole=True)


def july(a, b):
    return "\n\n".join(l for l in JULY[a - 1:b] if l.strip())


def quoted(label, text):
    return "%s:\n\n%s" % (label, "\n".join("> " + l if l.strip() else ">" for l in text.split("\n")))


def span(q):
    i, a, b = sr.find_quote(bl, q)
    return i, {"block": i, "start": a, "end": b}


cards = []
i1, sp1 = span("including in ZEGG and Tamera")
b1 = sr.block_text(bl, i1)
cards.append({"id": "M1", "type": "meaning", "title": "ZEGG and Tamera: named harms or not", "advice": "approve",
              "approve_label": "put July's claim back", "spans": [sp1],
              "edits": [{"block": i1, "before": b1, "after": b1.replace(
                  "I’d be as interested in what’s gone wrong in a community as in what I could learn from it, including in ZEGG and Tamera, whose work with intimacy we’ll get to shortly.",
                  "ZEGG and Tamera, whose work with intimacy we’ll get to shortly, have histories of boundary violations and of too much revolving around their founders, and I’d be as interested in what’s gone wrong there as in what I could learn from them.")}],
              "what": quoted("Your July wording, in full (line 195)", july(195, 195)) + "\n\n" +
                      quoted("The paragraph now, in full", NOW["G037"]),
              "why": "Page 7 hid this card, so you never saw it. July names boundary violations and a culture centred on "
                     "the founders at ZEGG and Tamera; the manual now names no harm there. I found no source for "
                     "boundary violations at either place. What I did find is Tamera's 2025 disavowal of a 1972 chapter "
                     "by its founder (https://www.tamera.org/disavowal-statement-1972-sadism-masochism) and ZEGG's early "
                     "controversies (https://en.wikipedia.org/wiki/ZEGG_(community)).",
              "stays": "the paragraph as it now reads, naming no harm at ZEGG or Tamera",
              "deciding": "whether the manual names harms at ZEGG and Tamera",
              "advice_note": "If you have a source, approve and I'll link it. If not, I'd leave it as it is.",
              "ask_because": "it's a factual claim about two named communities that I couldn't find a source for",
              "found_by": "card M1 on page G1; page 7 hid it"})

i4, sp4 = span("Make sure everybody knows what credentials you do and don’t have")
b4 = sr.block_text(bl, i4)
cards.append({"id": "M4", "type": "meaning", "title": "Does the disclaimer protect the coordinator?", "advice": "approve",
              "approve_label": "put July's sentence back", "spans": [sp4],
              "edits": [{"block": i4, "before": b4, "after": b4.rstrip() + " Legally, saying so protects whoever’s coordinating."}],
              "what": quoted("Your July wording, in full (line 443)", july(443, 443)) + "\n\n" +
                      quoted("The paragraph now, in full", NOW["G134"]),
              "why": "Page 7 hid this card, so you never saw it. Whether a disclaimer protects anybody depends on the "
                     "country and on what you're doing, and the next paragraph already tells anyone teaching an ongoing "
                     "or paid class to ask a local lawyer.",
              "stays": "the paragraph as it now reads",
              "deciding": "whether the manual says the disclaimer gives the coordinator legal protection",
              "advice_note": "I'd leave it out, so nobody skips asking the lawyer, but it's your claim.",
              "ask_because": "it's a legal claim, and a flat promise of protection could make a coordinator skip the lawyer",
              "found_by": "card M4 on page G2; page 7 hid it"})

i12, sp12 = span("I know what you’ve been through")
b12 = sr.block_text(bl, i12)
cards.append({"id": "M12", "type": "meaning", "title": "The Vow: “what happened to you” or “what you’ve been through”",
              "advice": "approve", "approve_label": "put “I know what happened to you” back", "spans": [sp12],
              "edits": [{"block": i12, "before": b12, "after": b12.replace("I know what you’ve been through", "I know what happened to you")}],
              "what": quoted("Your July Vow, in full (lines 2066–2082)", july(2066, 2082)) + "\n\n" +
                      quoted("The longer Vow now, in full", NOW["G651"]),
              "why": "Page 7 hid this card, so you never saw it. Astra changed July's line because the Memory section asks "
                     "counselors not to settle what happened, and “I know what happened to you” could sound like "
                     "vouching for one particular memory.",
              "stays": "Astra's line",
              "deciding": "which words the adult uses about the past in the longer Vow",
              "advice_note": "Either fits your template, which says to adapt the words. Approve puts yours back.",
              "ask_because": "it changes a line of your Vow template, which may be words you chose",
              "found_by": "card M12 on page G6; page 7 hid it"})

i6, sp6 = span("It’s rare to get this far since most situations resolve in the course of the earlier steps.")
cards.append({"id": "Q1", "type": "question", "title": "Step 6: emergency services without their agreement?",
              "advice": "ask",
              "question": "Your R7 answer has a peer call emergency services after a dropped call only if the person "
                          "agreed to that ahead of time. Step 6 still says to call emergency services when the danger is "
                          "really imminent and there's no safer alternative, whatever they agreed. Keep step 6 as it is, "
                          "or make it depend on what they agreed too?",
              "why": "\n\n".join([
                  "GPT 6.3 Astra raised this while writing your R7 answer in: someone can now tell the coordinator ahead "
                  "of time that they want neither emergency services nor their named person called, and step 6 doesn't "
                  "say what happens then.",
                  quoted("Step 6 and the steps around it, as they read now", NOW["G450"]),
                  quoted("What the coordinator now asks ahead of time (G445, the last item)", NOW["G445"].split("\n- ")[-1])]),
              "stays": "step 6 as it is",
              "advice_note": "I'd keep step 6 as it is: it's for danger you can see is imminent while you're with them, "
                             "and the agreement covers what you can't see after a call drops.",
              "ask_because": "it's a safety rule only you can set",
              "spans": [sp6], "card_after": i6})

R = {"format": "joel-suggestion-review-v1", "review_id": "hearthwork-manuals-p8",
     "title": "Hearthwork group manual: your answers in, and the three cards you didn't see",
     "intro": ["Your answers to page 7 are in the manual. Every block they changed was checked in Pangram alone and in "
               "its section, over three rounds, until the web credits ran out; two last versions weren't checked in time "
               "(the recording sentence in the digital agreements, and the protocol card's new lines with the card as a "
               "whole), and the list that opens the Immediate Safety Protocol still reads AI in context. Your extension's "
               "check of the five drafts covers them. The record is in checks/answers-1219*/ and "
               "checks/restore/RES-answers*.json.",
               "What changed, in the order of the manual: the four ages open with only your question (R2); Session 9's "
               "note says once that the story needn't be told and has July's sentence on patriarchy, caste and "
               "authoritarian governance back, linked to Part 1 (R3); wherever a recording needs everybody's written "
               "yes, everybody also agrees who keeps it and when it's deleted (R6); the safety protocol says what to do "
               "if staying puts you in danger or the call drops, the coordinator asks ahead of time what each person "
               "would want then, with what you said about the police, and the protocol card says the same in a line (R7); "
               "the intake form asks about suicidal thoughts and having the means as two questions (R8); with the "
               "group's agreement, live captions for whoever needs them, everybody told before the session and no "
               "transcript saved (R9); the keeper tells each person a note concerns just before the circle, and opens "
               "the box then (R10). The pairs manual has the same changes where it shares these passages.",
               "Below are the three cards page 7 hid from you (M1, M4, M12) and one question that follows from your R7 "
               "answer."],
     "git_file": "articles/hearthwork/manuals/review/REVIEW-P8.md",
     "article": {"file": PAGE, "sha256": hashlib.sha256(page.encode()).hexdigest()},
     "whole": {"file": PAGE, "sha256": hashlib.sha256(page.encode()).hexdigest()},
     "built": "2026-12-19",
     "links": {"guide": "https://innerself.love/blog/hearthwork-peer-counseling-manual-for-groups/",
               "review": "https://github.com/u-dont-existDOTcom/joel-articles/blob/main/articles/hearthwork/manuals/review/REVIEW-P8.md"},
     "types": {"meaning": {"label": "Meaning", "about": "where the text says something different from what you said"},
               "question": {"label": "Question", "about": "something only you can decide"}},
     "suggestions": cards}
probs = sr.check(R, bl)
assert not probs, probs
json.dump(R, open(M + "review/REVIEW-P8.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
out = ["# " + R["title"] + " (2026-12-19)", "",
       "Interactive page: the artifact linked in the chat. Text: [PAGE-P8.md](PAGE-P8.md). July original: "
       "[GROUPS-ORIGINAL-20260722.md](../GROUPS-ORIGINAL-20260722.md).", ""] + R["intro"] + [""]
for c in cards:
    out += ["## %s: %s" % (c["id"], c["title"]), ""]
    if c["advice"] == "ask":
        out += ["- **Question:** " + c["question"], "", c["why"], "", "- **My advice:** " + c["advice_note"], ""]
    else:
        out += ["- **If you approve, it reads:** " + c["edits"][0]["after"], "", c["what"], "", "- **Why:** " + c["why"],
                "- **My advice:** " + c["advice_note"], ""]
open(M + "review/REVIEW-P8.md", "w", encoding="utf-8").write("\n".join(out) + "\n")
print("ok", len(cards), len(bl))
