"""Round h106: each paragraph of the reviewed Astra text checked by itself (with a neighbour under 50 words).

  python3 astra_round_20261216.py > ../checks/astra-20261216/R-h106.json
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, "..", "checks", "astra-20261216")
CHAT = "https://chatgpt.com/g/g-p-6a5d356ea2bc8191b535f9d0a0b13574-article-skill-latest/c/6b21d8be-dc8c-83ea-87b6-e7fd9feb8cde"
SKIP = {"B073", "B076", "B082", "B087", "B105", "B110", "B116"}  # headings
# Paragraph units under 50 words go with a neighbour.
GROUPS = [("B085-B086", ["B085", "B086"]), ("B090-B091", ["B090", "B091"]), ("B117-B118", ["B117", "B118"]),
          ("B121-B123", ["B121", "B122", "B123"]), ("B124-B128", ["B124", "B125", "B126", "B127", "B128"])]
FIXED = {"B070", "B081", "B083a", "B092b", "B094", "B095b", "B107", "B108", "B121-B123"}


def paras():
    t = open(os.path.join(D, "reviewed-B070-end.md"), encoding="utf-8").read()
    out = []
    for m in re.finditer(r"<!-- (B\w+) -->\n(.*?)(?=\n<!-- B|\Z)", t, re.S):
        b, body = m.group(1), m.group(2).replace("\n---", "").strip()
        ps = [p.strip() for p in body.split("\n\n") if p.strip()]
        for i, p in enumerate(ps):
            out.append((b + ("ab"[i] if len(ps) > 1 else ""), b, p))
    return out


def clean(p):
    p = p.replace("> PULLQUOTE: ", "").replace("<br>", " ")
    p = re.sub(r"^- ", "", p, flags=re.M)
    return re.sub(r" +", " ", p)


def main():
    ps = paras()
    grouped = {b for _, bs in GROUPS for b in bs}
    units = []
    for pid, b, p in ps:
        if b in SKIP:
            continue
        if b in grouped:
            g = next(g for g in GROUPS if b in g[1])
            if not any(u[0] == g[0] for u in units):
                units.append((g[0], "\n\n".join(clean(q) for _, bb, q in ps if bb in g[1])))
            continue
        units.append((pid, clean(p)))
    tries = []
    for uid, text in units:
        t = {"key": "hw-%s-a1" % uid, "lineage": "hw-%s" % uid, "call": "Human", "chance": 0.7, "text": text,
             "fix": "Claude's reader fix on Astra's text" if uid in FIXED else "Astra's text as it passed in its section",
             "diag": "Astra's section check read Human High; this checks the paragraph alone.",
             "humanized": "GPT 6.3 Astra, Très élevé, B070 to the end in one batch (%s)" % CHAT,
             "reader": "Claude read Astra's text as a reader against his rules and the inner child guide "
                       "(work/astra_review_20261216.py lists each fix and why); curly quotes to match the article"}
        if uid in ("B095b",):
            t["short_ok"] = "\"I see you.\" is the guide's line to the guard, said aloud"
        if uid in ("B121-B123", "B124-B128"):
            t["short_ok"] = "\"That's us.\" and \"Suggestions are welcome.\" are his own lines (keep-as-is)"
        tries.append(t)
    print(json.dumps({"batch": "h106", "tries": tries}, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
