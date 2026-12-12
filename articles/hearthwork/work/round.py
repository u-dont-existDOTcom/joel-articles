"""One round of paragraph tries for the Hearthwork lane: predictions before, results after.

  python3 round.py predict ROUND.json     ROUND.json: {"batch", "tries": [{"key","lineage","text","call","chance","diag","fix"}]}
  python3 round.py result ROUND.json RES.json   RES.json: {key: [headline, shading, "/uuid"]} as the page's __res gives it

Writes checks/<batch>/TEXTS-BATCH.json and RESULTS.json and records each in checks/LEDGER.jsonl.
"""
import hashlib
import re
import json
import os
import subprocess
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
LEDGER = "articles/hearthwork/checks/LEDGER.jsonl"
DET = "web app, built-in browser (Joel account)"


def run(args):
    r = subprocess.run(["python3", "tools/humanization/pangram_ledger.py"] + args, cwd=ROOT, capture_output=True, text=True)
    out = (r.stdout + r.stderr).strip().splitlines()
    return r.returncode, (out[-1] if out else "")


def plain(t):
    """The text as a reader sees it: markdown links to their words, emphasis marks dropped."""
    t = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", t)
    return re.sub(r"\*{1,2}([^*]+)\*{1,2}", r"\1", t)


def predict(path):
    R = json.load(open(path, encoding="utf-8"))
    for t in R["tries"]:
        t["md"] = t["text"]
        t["text"] = plain(t["text"])
    d = os.path.join(ROOT, "articles/hearthwork/checks", R["batch"])
    os.makedirs(d, exist_ok=True)
    items = []
    for t in R["tries"]:
        h = hashlib.sha256(t["text"].encode()).hexdigest()
        items.append([t["key"], t["text"], h] + ([t["md"]] if t["md"] != t["text"] else []))
        rc, last = run(["predict", LEDGER, "--lineage", t["lineage"], "--scope", "paragraph", "--sha", h,
                        "--words", str(len(t["text"].split())), "--call", t.get("call", "AI"),
                        "--chance", str(t.get("chance", 0.45 if t.get("call", "AI") == "AI" else 0.55)),
                        "--key", t["key"], "--batch", R["batch"], "--detector", DET, "--tells", t.get("tells", "model draft"),
                        "--first-fix", t["fix"], "--diagnosis", t["diag"], "--decides", t.get("decides", "whether this wording reads Human High alone")])
        print(t["key"], rc, last[-90:])
    json.dump(items, open(os.path.join(d, "TEXTS-BATCH.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def result(path, res):
    R = json.load(open(path, encoding="utf-8"))
    d = os.path.join(ROOT, "articles/hearthwork/checks", R["batch"])
    got = json.load(open(res, encoding="utf-8"))
    json.dump(got, open(os.path.join(d, "RESULTS.json"), "w", encoding="utf-8"), indent=1)
    for k, (head, shading, uuid) in got.items():
        verdict = "Human" if head == "Human Written" else ("AI" if head in ("AI Generated",) else "Mixed")
        if head == "AI Detected" and "Human" not in shading:
            verdict = "AI"
        rc, last = run(["result", LEDGER, "--key", k, "--verdict", verdict, "--link", "https://www.pangram.com/history" + uuid,
                        "--headline", head, "--shading", shading, "--detector", DET])
        print(k, verdict, shading, last[-60:])


if __name__ == "__main__":
    if sys.argv[1] == "predict":
        predict(sys.argv[2])
    else:
        result(sys.argv[2], sys.argv[3])
