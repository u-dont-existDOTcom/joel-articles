"""Build manuals/PAIRS-HUMANIZED.md: the July pairs manual's page furniture (lines 1-111, the contents list) followed by
the pairs manual as it stands in checks/pairs/CANDIDATE.md, each block with its id line.

The candidate is GPT 6.3 Astra's three batches (astra/Pairs-P1.md, -P2.md, -P3.md) with every fix round applied in order
by work/pairs_apply.py (Pairs-Fix1, Pairs-P3-Fix1, Pairs-Claude-Carry1, Pairs-Fix2, Pairs-Claude-Carry2, Pairs-Fix3,
Pairs-Fix4, ...); each state before a fix is kept as checks/pairs/CANDIDATE-<fix>-before.md.

  python3 articles/hearthwork/work/integrate_pairs.py CANDIDATE_SHA_PREFIX
"""
import hashlib, os, re, sys

H = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
D = os.path.join(H, "manuals")


def contents(head, body):
    """July's contents list with each entry named as its heading is now; the addresses stay (2026-12-23: four still had
    July's names, one of them calling the Guide "the third inner adult" where the section says "third job")."""
    names = {i: re.sub(r"[*]", "", h.strip()) for h, i in re.findall(r"(?m)^#{1,6}\s+(.*?)\[§\]\(#([^)]+)\)", body)}
    return re.sub(r"(?m)^(\s*[-*]\s+)\[[^\]]*\]\(#([^)]+)\)[ \t]*$", lambda m: "%s[%s](#%s)" % (m.group(1), names[m.group(2)], m.group(2)) if m.group(2) in names else m.group(0), head)


def main():
    orig = open(os.path.join(D, "PAIRS-ORIGINAL-20260722.md"), encoding="utf-8").read().split("\n")
    assert orig[111] == "# Hearthwork for Pairs"
    cand = open(os.path.join(H, "checks/pairs/CANDIDATE.md"), encoding="utf-8").read()
    assert hashlib.sha256(cand.encode()).hexdigest().startswith(sys.argv[1]), "the candidate changed"
    out = contents("\n".join(orig[:111]), cand) + "\n" + cand.strip("\n") + "\n"
    open(os.path.join(D, "PAIRS-HUMANIZED.md"), "w", encoding="utf-8").write(out)
    print(hashlib.sha256(out.encode()).hexdigest(), len(out.split()))


if __name__ == "__main__":
    main()
