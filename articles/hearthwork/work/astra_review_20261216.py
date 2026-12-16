"""Claude's review of GPT 6.3 Astra's B070-to-end humanization (2026-12-16).

  python3 astra_review_20261216.py        writes checks/astra-20261216/reviewed-B070-end.md and prints block word counts

Astra's exact reply is checks/astra-20261216/astra-B070-end.md (SHA-256 2c0b8ee1..., matched against the chat's copy).
Each fix below is what a reader would stumble on, in no more words than it replaces where possible; the quotes and
apostrophes are then made curly to match the article before B070 (121 curly, 13 straight).
"""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, "..", "checks", "astra-20261216")

FIXES = [
    # (block, old, new, why)
    ("B070", "Most people can't. You can say", "Most people can't, and you can say",
     "a three-word sentence (his rule: none of 1 to 3 words)"),
    ("B081", "is that you can actually strengthen the system you're fighting by demonstrating the very problem that gave "
             "rise to it, without doing a damn thing to solve that problem.",
     "is that the fight itself can strengthen the system, by demonstrating the very problem that gave rise to it "
     "without doing anything to solve it.",
     "\"you can strengthen the system\" read as if reparenting strengthens it; the original says the battles do. Also "
     "\"a damn thing\" was in B102 too (a distinctive phrase said twice)"),
    ("B083", "I do think to heal you eventually need", "I do think that to heal, you eventually need",
     "\"to heal you\" can be read as healing you"),
    ("B092", "still spoil your kid rotten", "still spoil your little one rotten",
     "never call the inner child the kid"),
    ("B094", "especially if that's about how reliable the people who hurt them were?",
     "especially if the people who hurt them broke their promises too?",
     "\"that's about how reliable\" can be read as \"concerning how reliable\""),
    ("B095", "Well, if I go barging", "If I go barging", "\"Well,\" opened five paragraphs in this stretch"),
    ("B107", "if we've made the group your entire life?", "if the group has become your entire life?",
     "\"we've made ... your\" shifts person mid-question"),
    ("B108", "Well, they'll keep right on", "They'll keep right on", "\"Well,\" opened five paragraphs in this stretch"),
    ("B122", "actually need it--", "actually need it—", "two hyphens for the dash"),
]


# Fixes after the paragraph checks (batch h107), on the curly text: each read Human High alone where the line before it
# read AI or below High.
PANGRAM_FIXES = [
    ("B083a", "and yourself too. You can\u2019t put that on a schedule though.",
     "and yourself too, but you can\u2019t put that on a schedule.", "h106 a1 read AI; a2 Human High 80"),
    ("B083a", "what you get is spiritual bypassing, an enlightened-looking act with the wound gone underground.",
     "you just act enlightened about it while the wound goes underground, which is what\u2019s called spiritual bypassing.",
     "h106 a1 read AI; a2 Human High 80"),
    ("B083a", "And you don\u2019t have to forgive first to get safe, set boundaries or hold somebody accountable.",
     "Meanwhile you can get safe, set boundaries and hold them accountable without having forgiven them at all.",
     "h106 a1 read AI; a2 Human High 80"),
    ("B104", "real and ongoing*. Your inner adult gets strong enough to face the forces out there doing the harm, and sometimes "
             "when the love is steady enough you can even dissolve them.",
     "real and ongoing*, so that your inner adult gets strong enough to face the forces out there doing the harm, and once "
     "in a while, when the love is steady enough, to dissolve them.", "h106 a1 Medium 21, Low 28; a2 Human High 71"),
]


def curly(t):
    """Straight quotes to curly, outside markdown link targets and HTML."""
    out = []
    for part in re.split(r"(\]\([^)]*\)|<[^>]*>)", t):
        if part.startswith("](") or (part.startswith("<") and part.endswith(">")):
            out.append(part)
            continue
        part = re.sub(r"(?<=\w)'(?=\w)", "’", part)
        part = re.sub(r"(?<=\w)'", "’", part)
        part = re.sub(r"(^|[\s(\[*])\"", lambda m: m.group(1) + "“", part)
        part = part.replace('"', "”")
        part = re.sub(r"(^|[\s(\[*])'", lambda m: m.group(1) + "‘", part)
        part = part.replace("'", "’")
        out.append(part)
    return "".join(out)


def blocks(t):
    return [(m.group(1), m.group(2).strip()) for m in re.finditer(r"<!-- (B\w+) -->\n(.*?)(?=\n<!-- B|\Z)", t, re.S)]


def main():
    t = open(os.path.join(D, "astra-B070-end.md"), encoding="utf-8").read()
    for b, old, new, why in FIXES:
        assert t.count(old) == 1, (b, old)
        t = t.replace(old, new)
    t = curly(t)
    for b, old, new, why in PANGRAM_FIXES:
        assert t.count(old) == 1, (b, old)
        t = t.replace(old, new)
    open(os.path.join(D, "reviewed-B070-end.md"), "w", encoding="utf-8").write(t)
    for b, body in blocks(t):
        print(b, len(re.findall(r"\S+", body.replace("---", ""))))


if __name__ == "__main__":
    main()
