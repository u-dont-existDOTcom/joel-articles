"""Map each window of his extension's results (checks/whole-manuals/results-<date>/RESULT-<part>.json) to manual blocks.

The checked text is DRAFT-TEXT-<part>.txt (one paragraph or list item a line; P1 as the feed read it, TEXT-P1-as-read.txt).
Each line is matched to the block it came from by its words, in order. Prints and writes every window below Human High.

  python3 articles/hearthwork/work/map_feed.py 20261219
"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import apply_restore as ar, pairs_checks as pc
H = os.path.join(HERE, ".."); W = os.path.join(H, "checks/whole-manuals")


def norm(s):
    s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s.replace("\\", ""))
    return re.sub(r"[^a-z0-9]+", "", s.lower())


def blocks_of(kind):
    if kind == "G":
        return ar.parse_blocks(open(os.path.join(H, "checks/restore/CANDIDATE.md"), encoding="utf-8").read())[1]
    return [(p, b) for p, _, b in pc.parse(open(os.path.join(H, "checks/pairs/CANDIDATE.md"), encoding="utf-8").read())]


def main(date):
    # maps against the candidates as they stand now: run it before the next fix goes in, and never again for an older date
    R = os.path.join(W, "results-" + date); rows = []
    for part in ("G1", "G2", "G3", "P1", "P2"):
        if not os.path.exists(os.path.join(R, "RESULT-%s.json" % part)):
            continue  # since 2026-12-22 a round may check only the parts that changed
        res = json.load(open(os.path.join(R, "RESULT-%s.json" % part)))
        alt = os.path.join(R, "TEXT-%s-as-read.txt" % part)
        text = open(alt if os.path.exists(alt) else next(f for f in (os.path.join(W, "paste-" + sys.argv[1], "DRAFT-TEXT-%s.txt" % part), os.path.join(W, "DRAFT-TEXT-%s.txt" % part)) if os.path.exists(f)), encoding="utf-8").read()
        assert len(text) == res["chars"], part
        bl = [(b, norm(x)) for b, x in blocks_of(part[0])]
        lines, pos, cur = [], 0, 0
        for ln in text.split("\n"):
            n = norm(ln); hit = None
            order = list(range(cur, len(bl))) + list(range(0, cur))
            for j in order:
                if n and n in bl[j][1]:
                    hit = j; break
            if hit is not None:
                cur = hit
            lines.append((pos, pos + len(ln), bl[hit][0] if hit is not None else "?"))
            pos += len(ln) + 1
        for lab, conf, a, b, wc, ai, cal in res["windows"]:
            if not lab.startswith("AI") and conf == "High":
                continue
            ids = []
            for s, e, bid in lines:
                if s < b and e > a and text[max(s, a):min(e, b)].strip() and bid not in ids:
                    ids.append(bid)
            rows.append({"part": part, "read": ("AI " if lab.startswith("AI") else "Human ") + conf, "words": wc,
                         "blocks": ids, "ai": round(ai or 0, 3), "text": text[a:b].strip()})
    json.dump(rows, open(os.path.join(R, "BELOW-HIGH.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return rows


if __name__ == "__main__":
    rows = main(sys.argv[1])
    for r in rows:
        if r["read"] != "Human Medium":
            print("%s %-10s %3d %s | %s" % (r["part"], r["read"], r["words"], ",".join(r["blocks"]), r["text"][:260].replace("\n", " / ")))
    from collections import Counter
    print(Counter((r["part"], r["read"]) for r in rows)); print("unmapped", sum("?" in r["blocks"] for r in rows))
