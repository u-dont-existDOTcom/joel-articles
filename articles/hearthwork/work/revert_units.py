"""Put chosen blocks of a candidate back to their wording in an earlier candidate.

Used when a round passes unit by unit but makes a stretch read worse (the whole-form round of 2026-12-19 made the
participant agreement and the informal agreement read AI as wholes, though each unit read High alone).

    python3 work/revert_units.py --from checks/restore/CANDIDATE-B5.md --into checks/restore/CANDIDATE.md G608aa G608b ...

Only blocks present in both files can be reverted; order and every other block stay as they are in --into.
"""
import hashlib, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import apply_restore as a


def main():
    src = sys.argv[sys.argv.index("--from") + 1]
    dst = sys.argv[sys.argv.index("--into") + 1]
    ids = [x for x in sys.argv[1:] if x not in ("--from", "--into", src, dst)]
    _, old = a.parse_blocks(open(src, encoding="utf-8").read())
    head, new = a.parse_blocks(open(dst, encoding="utf-8").read())
    old, order, body = dict(old), [b for b, _ in new], dict(new)
    for b in ids:
        assert b in old and b in body, "block %s missing in one file" % b
        body[b] = old[b]
    out = head + "\n".join("<!-- %s -->\n%s\n" % (b, body[b]) for b in order)
    if not out.endswith("\n"):
        out += "\n"
    open(dst, "w", encoding="utf-8").write(out)
    print(hashlib.sha256(out.encode()).hexdigest(), len(out.split()), "reverted", len(ids))


if __name__ == "__main__":
    main()
