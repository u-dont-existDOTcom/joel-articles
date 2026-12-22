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
DET = os.environ.get("HW_DETECTOR", "web app, Claude in Chrome in his Brave (Joel account)")


rc_full = True
full_out = [""]


def run(args, full=False):
    r = subprocess.run(["python3", "tools/humanization/pangram_ledger.py"] + args, cwd=ROOT, capture_output=True, text=True)
    out = (r.stdout + r.stderr).strip().splitlines()
    full_out[0] = "\n".join(out)
    if r.returncode and full:
        return r.returncode, "\n".join(out)
    return r.returncode, (out[-1] if out else "")


def plain(t):
    """The text as a reader sees it: markdown links to their words, emphasis marks dropped."""
    t = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", t)
    return re.sub(r"\*{1,2}([^*]+)\*{1,2}", r"\1", t)


def predict(path):
    """Predict each try of a round. The ledger gets each try's text (--text), so its checks on the text run: before
    2026-12-12 this passed only the hash, and the checks that read the text (way 61's short sentences among them) never
    ran on this lane's tries (lesson hearthwork-2026-12-12a). Only tries the ledger took go into TEXTS-BATCH.json, added
    to what a batch already holds."""
    R = json.load(open(path, encoding="utf-8"))
    for t in R["tries"]:
        t["md"] = t["text"]
        t["text"] = plain(t["text"])
    d = os.path.join(ROOT, "articles/hearthwork/checks", R["batch"])
    os.makedirs(os.path.join(d, "texts"), exist_ok=True)
    f = os.path.join(d, "TEXTS-BATCH.json")
    items = json.load(open(f, encoding="utf-8")) if os.path.exists(f) else []
    for t in R["tries"]:
        h = hashlib.sha256(t["text"].encode()).hexdigest()
        tf = os.path.join(d, "texts", t["key"] + ".txt")
        open(tf, "w", encoding="utf-8").write(t["text"])
        extra = []
        for k in ("short_ok", "unchanged", "his", "humanized", "trail", "reader", "narrowed", "after_fix"):
            if t.get(k):
                extra += ["--" + k.replace("_", "-"), t[k]]
        if t.get("early_links"):  # the final reading R-payoff-first asks for (since 2026-12-20), made into early_read.py's form
            sys.path.insert(0, os.path.join(ROOT, "tools/humanization"))
            import early_read
            form = early_read.template(t["text"])
            form.update(status="PASS", links=t["early_links"], cuts=t.get("early_cuts", "the joins to the blocks before and after were read again on the final wording"))
            ef = os.path.join(d, "texts", t["key"] + ".early-read.json")
            json.dump(form, open(ef, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
            extra += ["--early-read", ef]
        rc, last = run(["predict", LEDGER, "--lineage", t["lineage"], "--scope", t.get("scope", "paragraph"), "--text", tf,
                        "--call", t.get("call", "AI"),
                        "--chance", str(t.get("chance", 0.45 if t.get("call", "AI") == "AI" else 0.55)),
                        "--key", t["key"], "--batch", R["batch"], "--detector", DET, "--tells", t.get("tells", "model draft"),
                        "--first-fix", t["fix"], "--diagnosis", t["diag"],
                        "--decides", t.get("decides", "whether this wording reads Human High alone")] + extra, full=rc_full)
        print(t["key"], rc, last if rc else last[-90:])
        if rc == 0:
            for ln in full_out[0].splitlines():
                if "mechanical metaphor" in ln or "AI overuses" in ln:
                    print("   ", ln[:260])
        if rc == 0:
            items = [x for x in items if x[0] != t["key"]]
            items.append([t["key"], t["text"], h] + ([t["md"]] if t["md"] != t["text"] else []))
    json.dump(items, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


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
