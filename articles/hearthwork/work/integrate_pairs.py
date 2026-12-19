"""Build manuals/PAIRS-HUMANIZED.md: the July pairs manual's page furniture (lines 1-111, the contents list) followed by
GPT 6.3 Astra's three batches of the pairs manual, each block with its id line, with any fixes of mine named below.

  P1 (July lines 112-531): astra/Pairs-P1.md
  P2 (July lines 532-781): astra/Pairs-P2.md
  P3 (July line 782 to the end): astra/Pairs-P3.md

  python3 articles/hearthwork/work/integrate_pairs.py P1=SHA P2=SHA P3=SHA     (a batch left out is left out)
"""
import hashlib, os, sys

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "manuals")
orig = open(os.path.join(D, "PAIRS-ORIGINAL-20260722.md"), encoding="utf-8").read().split("\n")
assert orig[111] == "# Hearthwork for Pairs"
FIXES = {}  # batch -> [(old, new)], each old found exactly once


def load(batch, sha):
    t = open(os.path.join(D, "astra", "Pairs-%s.md" % batch), encoding="utf-8").read()
    assert hashlib.sha256(t.encode()).hexdigest().startswith(sha), batch + " changed"
    for a, b in FIXES.get(batch, []):
        assert t.count(a) == 1, (batch, a[:50])
        t = t.replace(a, b)
    return t.strip("\n")


def main():
    parts = dict(x.split("=") for x in sys.argv[1:])
    body = [load(b, parts[b]) for b in ("P1", "P2", "P3") if b in parts]
    out = "\n".join(orig[:111]) + "\n" + "\n\n".join(body) + "\n"
    open(os.path.join(D, "PAIRS-HUMANIZED.md"), "w", encoding="utf-8").write(out)
    print(hashlib.sha256(out.encode()).hexdigest(), len(out.split()))


if __name__ == "__main__":
    main()
