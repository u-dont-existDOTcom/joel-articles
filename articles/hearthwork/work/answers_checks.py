"""Pangram checks for his answers of 2026-12-19 (brief manuals/ASTRA-BRIEF-ANSWERS-1219.md), in both manuals.

Each changed block alone (a block under 50 words goes with its neighbour in the section), and each changed block in a
stretch of its section: the block with the paragraphs around it, five or six paragraphs at most and about 600 words,
headings as breaks, overlapping stretches merged. Writes checks/restore/R-answers.json for round.py.

  python3 articles/hearthwork/work/answers_checks.py
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import apply_restore as a
import pairs_checks as pc

H = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
GROUP_CHANGED = ["G135", "G231", "G333", "G333a", "G402", "G445", "G448", "G473b", "G608b", "G608ba", "G611b", "G613b",
                 "G618b", "G618c", "G624", "G626", "G647aa"]
PAIRS_CHANGED = ["P058", "P432", "P434", "P465", "P475", "P560"]
COMMON = {"call": "Human", "chance": 0.6, "humanized": "GPT 6.3 Astra, answers of 2026-12-19 (07d78a95, 59e7e803); "
          "G624 mine (dc50fe47)", "short_ok": "headings, item numbers and blanks, which aren't sentences",
          "reader": "read against his answers and the blocks before", "fix": "if it reads below High: back to Astra"}


def sections(blocks):
    out, cur = [], []
    for bid, body in blocks:
        if pc.is_heading(body):
            if cur:
                out.append(cur)
            cur = []
        else:
            cur.append((bid, pc.plain(body)))
    if cur:
        out.append(cur)
    return out


def tries_for(blocks, changed, pfx):
    tries, stretches = [], []
    for sec in sections(blocks):
        ids = [b for b, _ in sec]
        for k, (bid, text) in enumerate(sec):
            if bid not in changed:
                continue
            key, t = "%s-%s" % (pfx, bid), text
            if len(text.split()) < 50 and len(sec) > 1:
                nb = sec[k + 1] if k + 1 < len(sec) else sec[k - 1]
                t = text + "\n" + nb[1] if k + 1 < len(sec) else nb[1] + "\n" + text
                key += "+" + nb[0]
            tries.append(dict(COMMON, key=key, lineage="%s-%s" % (pfx, bid), text=t, diag="%s alone" % bid))
            # its stretch: grow around it, alternating after and before, to 6 paragraphs or about 600 words
            lo, hi, words = k, k, len(text.split())
            while hi - lo + 1 < 6:
                grew = False
                for j in (hi + 1, lo - 1):
                    if 0 <= j < len(sec) and not (lo <= j <= hi) and words + len(sec[j][1].split()) <= 600 \
                            and hi - lo + 1 < 6:
                        words += len(sec[j][1].split())
                        lo, hi = min(lo, j), max(hi, j)
                        grew = True
                if not grew:
                    break
            if hi > lo:
                stretches.append((ids[lo:hi + 1], sec[lo:hi + 1]))
    merged = []
    for ids, run in stretches:
        if merged and set(ids) & set(merged[-1][0]):
            pids, prun = merged[-1]
            allr = prun + [x for x in run if x[0] not in pids]
            if len(allr) <= 7 and sum(len(x[1].split()) for x in allr) <= 700:
                merged[-1] = ([x[0] for x in allr], allr)
                continue
        merged.append((ids, run))
    for ids, run in merged:
        tries.append(dict(COMMON, key="%sS-%s-%s" % (pfx, ids[0], ids[-1]), lineage="%sS-%s" % (pfx, ids[0]),
                          scope="section", chance=0.55, text="\n".join(x[1] for x in run),
                          diag="%s to %s in context, paragraphs only" % (ids[0], ids[-1])))
    return tries


def main():
    global GROUP_CHANGED, PAIRS_CHANGED
    tag, gp, pp = "", "hwa", "hwaP"
    if "--round" in sys.argv:  # a later round: --round 2 --group G401,G402 --pairs P434
        tag = sys.argv[sys.argv.index("--round") + 1]
        gp, pp = "hwa%s" % tag, "hwa%sP" % tag
        GROUP_CHANGED = sys.argv[sys.argv.index("--group") + 1].split(",")
        PAIRS_CHANGED = sys.argv[sys.argv.index("--pairs") + 1].split(",") if "--pairs" in sys.argv else []
    _, g = a.parse_blocks(open(os.path.join(H, "checks/restore/CANDIDATE.md"), encoding="utf-8").read())
    p = [(pid, body) for pid, _, body in pc.parse(open(os.path.join(H, "checks/pairs/CANDIDATE.md"), encoding="utf-8").read())]
    tries = tries_for(g, set(GROUP_CHANGED), gp) + tries_for(p, set(PAIRS_CHANGED), pp)
    seen, uniq = set(), []
    for t in tries:
        if t["text"] not in seen:
            seen.add(t["text"])
            uniq.append(t)
    json.dump({"batch": "answers-1219" + ("-r" + tag if tag else ""), "tries": uniq}, open(os.path.join(H, "checks/restore/R-answers%s.json" % ("-r" + tag if tag else "")), "w",
              encoding="utf-8"), ensure_ascii=False, indent=1)
    s = [t for t in uniq if t.get("scope") != "section"]
    print("%d alone (%d words), %d stretches (%d words)" % (len(s), sum(len(t["text"].split()) for t in s),
          len(uniq) - len(s), sum(len(t["text"].split()) for t in uniq if t.get("scope") == "section")))


if __name__ == "__main__":
    main()
