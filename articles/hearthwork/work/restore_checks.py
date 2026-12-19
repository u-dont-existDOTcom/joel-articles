"""Pangram checks for Astra's restoration pass (manuals/astra/Hearthwork-Restore.md), run on my side because Astra's
Pangram account had no credits left (2026-12-18).

Writes two round files for round.py, from checks/restore/CANDIDATE.md (apply_restore.py --out):
  checks/restore/R-singles.json  each changed or new block alone; a block under 50 words goes with the block after it
                                 (or before it, at the end of a stretch), as a neighbour
  checks/restore/R-context.json  the stretches of Astra's check map, paragraphs only, one per line, no headings

  python3 articles/hearthwork/work/restore_checks.py
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import apply_restore as a

H = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CPATH = sys.argv[sys.argv.index("--candidate") + 1] if "--candidate" in sys.argv else "checks/restore/CANDIDATE.md"
cand = open(os.path.join(H, CPATH), encoding="utf-8").read()
RNAME = sys.argv[sys.argv.index("--restore") + 1] if "--restore" in sys.argv else "Hearthwork-Restore.md"
PFX = sys.argv[sys.argv.index("--prefix") + 1] if "--prefix" in sys.argv else "hwr"
TAG = sys.argv[sys.argv.index("--tag") + 1] if "--tag" in sys.argv else ""
rest = open(os.path.join(H, "manuals/astra", RNAME), encoding="utf-8").read()
review = open(os.path.join(H, "manuals/astra/Hearthwork-Restore-Review.md"), encoding="utf-8").read()
_, blocks = a.parse_blocks(cand)
order = [b for b, _ in blocks]
body = dict(blocks)


def is_heading(t):
    return t.lstrip().startswith("#")


def plain(t):
    """As a reader sees it: link words only, emphasis dropped, list and quote markers off, one item per line."""
    t = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", t)
    t = re.sub(r"\*{1,2}([^*\n]+)\*{1,2}", r"\1", t)
    lines = []
    for ln in t.split("\n"):
        ln = re.sub(r"^\s*(?:[-*]|\d+\.)\s+", "", ln)
        ln = re.sub(r"^\s*>\s?", "", ln)
        ln = ln.rstrip().rstrip("\\").rstrip()
        if ln.strip():
            lines.append(ln.strip())
    return "\n".join(lines)


changed = []
for kind, bid, _ in a.parse_restore(rest):
    if kind == "set":
        changed.append(bid)
    elif kind == "after":
        pass
new_ids = [b for b in order if re.match(r"G\d{3}[a-z]{1,2}$", b)]
added = [bid for kind, bid, _ in a.parse_restore(rest) if kind == "after"]
new_here = [b for b in new_ids if any(b.startswith(x) for x in added)]
changed = [b for b in order if b in changed or b in new_here]

singles = []
for bid in changed:
    t = body[bid]
    if is_heading(t):
        continue
    text = plain(t)
    key = "%s-%s" % (PFX, bid)
    if len(text.split()) < 50:
        k = order.index(bid)
        nb = next((order[j] for j in range(k + 1, len(order)) if not is_heading(body[order[j]])), None)
        if nb is None or is_heading(body[order[k + 1]] if k + 1 < len(order) else "#"):
            nb = next((order[j] for j in range(k - 1, -1, -1) if not is_heading(body[order[j]])), None)
            text = plain(body[nb]) + "\n" + text
        else:
            text = text + "\n" + plain(body[nb])
        key += "+" + nb
    singles.append({"key": key, "lineage": "hwr-" + bid, "text": text, "call": "Human", "chance": 0.6,
                    "diag": "Astra's restoration of July's claims, not checked in Pangram by Astra (no credits)",
                    "fix": "if it reads below High: send it back to Astra with the window",
                    "reader": "restores the July claim in plain words; read against July and the article first",
                    "humanized": "Astra " + (TAG or "restore b9253673")})

m = re.search(r"## Pangram check map(.*?)(?:\n## |\Z)", review, flags=re.S)
context = []
for row in re.finditer(r"^\| (\d+) \| (.+?) \|$", m.group(1), flags=re.M):
    ids = re.findall(r"(?:after )?G\d{3}[a-z]{0,2}", row.group(2))
    ids2 = []
    for x in ids:
        if x.startswith("after "):
            base = x.split()[1]
            ids2 += [b for b in new_ids if b.startswith(base)]
        else:
            ids2.append(x)
    ids2 = [b for b in ids2 if b in body and not is_heading(body[b])]
    if not ids2:
        continue
    text = "\n".join(plain(body[b]) for b in ids2)
    context.append({"key": "hwr-c%02d" % int(row.group(1)), "lineage": "hwr-c%02d" % int(row.group(1)), "scope": "section",
                    "text": text, "call": "Human", "chance": 0.55,
                    "diag": "stretch %s of Astra's check map: %s" % (row.group(1), ", ".join(ids2)),
                    "fix": "if a window reads below High: check the blocks under it alone, then send them back to Astra",
                    "reader": "the restored blocks read in their stretch, as a reader meets them in the manual",
                    "humanized": "Astra restore b9253673"})

if PFX != "hwr":
    context = []
    for t_ in singles:
        t_["diag"] = "Astra's fix round " + (TAG or "") + ", not checked in Pangram by Astra"
        t_["humanized"] = ("GPT 6.3 Astra's fix round (" + TAG + ") reworded each window Pangram read below Human High: it joined "
                           "choppy sentences, put back plain words and the order a reader expects, and kept each July claim at its strength")
names = (("R-singles.json", singles), ("R-context.json", context)) if PFX == "hwr" else (("R-singles-%s.json" % PFX, singles),)
for name, tries in names:
    json.dump({"batch": "restore", "tries": tries}, open(os.path.join(H, "checks/restore", name), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
print(len(singles), "singles,", sum(len(t["text"].split()) for t in singles), "words;", len(context), "stretches,",
      sum(len(t["text"].split()) for t in context), "words")
