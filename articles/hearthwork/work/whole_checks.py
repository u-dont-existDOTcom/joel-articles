"""Pangram checks for the fixes of his whole check (2026-12-22 on), in both manuals, with the final reading each text of
ours needs since 2026-12-20 (R-payoff-first, tools/humanization/early_read.py).

Each changed block alone (under 50 words it goes with a neighbour of its section) and in a stretch of its section: five
or six paragraphs at most and about 600 words, headings as breaks, overlapping stretches merged, and only as far as the
blocks that have readings go (the next whole check reads the rest around them). The readings come from
READ files, {block id: [[cue, connection], ...]}, one pair a sentence; a later file wins for a block. A block whose pairs
don't fit its sentences is listed, and nothing is written until it's fixed.

  python3 articles/hearthwork/work/whole_checks.py ROUND --group G082,G471 --pairs P449 --read A.json,B.json [--alone] [--only KEY,KEY]
"""
import re, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "../../../tools/humanization"))
import apply_restore as a
import pairs_checks as pc
from answers_checks import sections
from sense_receipt import sentences
H = os.path.join(HERE, "..")


def opt(name, d=""):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else d


def aligned(text, pairs):
    """The pairs matched to the sentences the ledger will split the plain text into: pairs that fall in one of its
    sentences are joined (first cue, notes one after the other); a sentence no pair is about comes back as None."""
    from round import plain
    ss, out, k = sentences(plain(text)), [], 0
    pairs = [[plain(c), n] for c, n in pairs]
    for s in ss:
        got = []
        while k < len(pairs) and pairs[k][0].strip() and pairs[k][0] in s and (not got or s.index(pairs[k][0]) >= s.index(got[-1][0])):
            got.append(pairs[k]); k += 1
        out.append([got[0][0], " ".join(n for _, n in got)] if got else None)
    return ss, out, k == len(pairs)


def tries_for(blocks, changed, pfx, reads, bad, who, alone_only):
    def make(run, key, lineage, diag, **kw):
        links = []
        for b, t in run:
            if not reads.get(b):
                bad[b] = "no reading"
                continue
            ss, got, used = aligned(t, reads[b])
            if None in got or not used:
                bad[b] = "no pair for %r%s" % ([x[:60] for x, g in zip(ss, got) if g is None], "" if used else ", and a cue matches no sentence")
                continue
            links += got
        return dict({"key": key, "lineage": lineage, "text": "\n".join(t for _, t in run), "early_links": links, "call": "Human",
                     "chance": 0.6, "humanized": who, "short_ok": "headings, item numbers and blanks, which aren't sentences",
                     "reader": "read against July, the brief and the blocks before", "diag": diag,
                     "fix": "if it reads below High: back to Astra"}, **kw)
    out, runs = [], []
    for sec in sections(blocks):
        for k, (bid, text) in enumerate(sec):
            if bid not in changed:
                continue
            run = [(bid, text)]
            if len(text.split()) < 50 and len(sec) > 1:
                run = sec[k:k + 2] if k + 1 < len(sec) else sec[k - 1:k + 1]
            out.append(make(run, "%s-%s" % (pfx, "+".join(b for b, _ in run)), "%s-%s" % (pfx, bid), "%s alone" % bid))
            lo, hi, words = k, k, len(text.split())
            grew = True
            while grew and hi - lo + 1 < 6:
                grew = False
                for j in (hi + 1, lo - 1):
                    if 0 <= j < len(sec) and sec[j][0] in reads and hi - lo + 1 < 6 and words + len(sec[j][1].split()) <= 600:
                        words += len(sec[j][1].split()); lo, hi, grew = min(lo, j), max(hi, j), True
            if hi > lo:
                run = sec[lo:hi + 1]
                prev = runs[-1] if runs else None
                if prev and {b for b, _ in prev} & {b for b, _ in run}:
                    allr = prev + [x for x in run if x[0] not in {b for b, _ in prev}]
                    if len(allr) <= 7 and sum(len(t.split()) for _, t in allr) <= 700:
                        runs[-1] = allr
                        continue
                runs.append(run)
    if not alone_only:
        for run in runs:
            out.append(make(run, "%sS-%s-%s" % (pfx, run[0][0], run[-1][0]), "%sS-%s" % (pfx, run[0][0]),
                            "%s to %s in context, paragraphs only" % (run[0][0], run[-1][0]), scope="section", chance=0.55))
    return out


def main():
    rnd = sys.argv[1]
    reads, bad = {}, {}
    for f in filter(None, opt("--read").split(",")):
        reads.update(json.load(open(os.path.join(H, "manuals/astra", f), encoding="utf-8")))
    _, g = a.parse_blocks(open(os.path.join(H, "checks/restore/CANDIDATE.md"), encoding="utf-8").read())
    # the page shows a quoted form without its ">" marks, and an empty quoted line isn't a sentence
    g = [(b, "\n".join(l for l in (re.sub(r"^>\s?", "", x) for x in t.split("\n")) if l.strip()) if t.startswith(">") else t) for b, t in g]
    p = [(pid, body) for pid, _, body in pc.parse(open(os.path.join(H, "checks/pairs/CANDIDATE.md"), encoding="utf-8").read())]
    who = opt("--who", "GPT 6.3 Astra, fixes of his whole check (2026-12-22)")
    tries = tries_for(g, set(filter(None, opt("--group").split(","))), "hww%s" % rnd, reads, bad, who, "--alone" in sys.argv) \
        + tries_for(p, set(filter(None, opt("--pairs").split(","))), "hww%sP" % rnd, reads, bad, who, "--alone" in sys.argv)
    only = set(filter(None, opt("--only").split(",")))
    seen, uniq = set(), []
    for t in tries:
        if t["text"] not in seen and (not only or t["key"] in only):
            seen.add(t["text"]); uniq.append(t)
    if bad:
        for b, w in bad.items():
            print("reading missing or off:", b, w)
        sys.exit(2)
    f = os.path.join(H, "checks/whole-manuals/R-whole-%s.json" % rnd)
    json.dump({"batch": "whole-1222-r" + rnd, "tries": uniq}, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    s = [t for t in uniq if t.get("scope") != "section"]
    w = lambda ts: sum(len(t["text"].split()) for t in ts)
    print("%d alone (%d words), %d stretches (%d words), about %d credits" % (len(s), w(s), len(uniq) - len(s),
          w(uniq) - w(s), sum(-(-len(t["text"].split()) // 100) for t in uniq)))


if __name__ == "__main__":
    main()
