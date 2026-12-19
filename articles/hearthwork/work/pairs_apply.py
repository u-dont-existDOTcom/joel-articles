"""Keep the pairs manual's working candidate, checks/pairs/CANDIDATE.md, and apply GPT 6.3 Astra's fix files to it.

  python3 articles/hearthwork/work/pairs_apply.py init P1=SHA P2=SHA P3=SHA     the three batches, in order
  python3 articles/hearthwork/work/pairs_apply.py fix Pairs-Fix1.md SHA         each block in the fix file replaces the
                                                                               block with its id (the id line too, so a
                                                                               changed "| G..." source is kept)

Before each fix the candidate is copied to checks/pairs/CANDIDATE-<fix name>-before.md, so every state can be rebuilt.
"""
import hashlib, os, re, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pairs_checks as pc

H = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
C = os.path.join(H, "checks/pairs/CANDIDATE.md")


def read(name, sha):
    t = open(os.path.join(H, "manuals/astra", name), encoding="utf-8").read()
    assert hashlib.sha256(t.encode()).hexdigest().startswith(sha), name + " changed"
    return t


def line(pid, gids):
    return "<!-- %s%s -->" % (pid, " | " + " ".join(gids) if gids else "")


def write(blocks):
    out = "\n\n".join("%s\n%s" % (line(p, g), b) for p, g, b in blocks) + "\n"
    open(C, "w", encoding="utf-8").write(out)
    print(hashlib.sha256(out.encode()).hexdigest(), len(out.split()), len(blocks), "blocks")


def main():
    if sys.argv[1] == "init":
        parts = dict(x.split("=") for x in sys.argv[2:])
        blocks = []
        for b in ("P1", "P2", "P3"):
            blocks += pc.parse(read("Pairs-%s.md" % b, parts[b]))
        write(blocks)
    elif sys.argv[1] == "fix":
        name, sha = sys.argv[2], sys.argv[3]
        fixes = pc.parse(read(name, sha))
        blocks = pc.parse(open(C, encoding="utf-8").read())
        idx = {p: i for i, (p, _, _) in enumerate(blocks)}
        for p, g, b in fixes:
            assert b.strip(), "empty block " + p
            if p in idx:
                blocks[idx[p]] = (p, g, b)
                continue
            # a new block, P448a: it goes after P448 or after the last block already split from it
            base = re.match(r"P\d{3}", p).group(0)
            assert base in idx and p != base, "no block %s in the candidate" % p
            at = max(i for i, (q, _, _) in enumerate(blocks) if q == base or (q.startswith(base) and q < p))
            blocks.insert(at + 1, (p, g, b))
            idx = {q: i for i, (q, _, _) in enumerate(blocks)}
        shutil.copy(C, C.replace(".md", "-%s-before.md" % os.path.splitext(name)[0]))
        write(blocks)


if __name__ == "__main__":
    main()
