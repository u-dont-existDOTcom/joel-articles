"""Apply GPT 6.3 Astra's restoration pass (manuals/astra/Hearthwork-Restore.md) to manuals/GROUPS-BEFORE-RESTORE.md (GROUPS-HUMANIZED.md before 2026-12-19; the chain of
rounds that made the finished manual is checks/restore/CHAIN.md).

Joel, 2026-12-18 22:35 UTC, answering cards M1-M15: "so just humanize without changing claims" (brief:
manuals/ASTRA-BRIEF-RESTORE.md; his answers: manuals/review/ANSWERS-20261218-2235.md).

The restore file holds only the blocks that change, each under its id comment as in the base text:
  <!-- G197 -->        the block's new text follows
  <!-- G334: cut -->   the block goes
  <!-- after G333 --> a new block goes in after G333 (given the id G333a, G333b, ... in order)
My further fixes go in FIXES as (block id, old, new) and must each match once in that block.

  python3 articles/hearthwork/work/apply_restore.py RESTORE_SHA_PREFIX      writes GROUPS-HUMANIZED.md
  python3 articles/hearthwork/work/apply_restore.py RESTORE_SHA_PREFIX --dry  prints what would change
  ... --out PATH  writes the result to PATH instead
  ... --base PATH --restore NAME  applies manuals/astra/NAME (a later fix round) to PATH
"""
import hashlib, os, re, sys

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "manuals")
FIXES = [  # (block id, old, new)
    # Astra's link for Leerkes and Wong (2012) redirects to a page that fails; the same paper on PubMed Central:
    ("G235", "https://libres.uncg.edu/ir/uncg/f/E_Leerkes_Infant_2012.pdf", "https://pmc.ncbi.nlm.nih.gov/articles/PMC3422878/"),
]


def parse_blocks(text):
    """[(id, body)] in order, for a text whose blocks are each under '<!-- GNNN -->'."""
    parts = re.split(r"^<!-- (G\d{3}[a-z]{0,2}) -->\n", text, flags=re.M)
    head, out = parts[0], []
    for k in range(1, len(parts), 2):
        out.append((parts[k], parts[k + 1].rstrip("\n")))
    return head, out


def parse_restore(text):
    """[(kind, id, body)]: kind 'set', 'cut' or 'after'."""
    out = []
    for m in re.finditer(r"^<!-- (?:(after) )?(G\d{3}[a-z]{0,2})(: cut)? -->\n?(.*?)(?=^<!-- (?:after )?G\d{3}|\Z)", text, flags=re.M | re.S):
        after, bid, cut, body = m.groups()
        kind = "after" if after else ("cut" if cut else "set")
        out.append((kind, bid, body.strip("\n")))
    return out


def main():
    sha_prefix, dry = sys.argv[1], "--dry" in sys.argv
    base_path = sys.argv[sys.argv.index("--base") + 1] if "--base" in sys.argv else os.path.join(D, "GROUPS-BEFORE-RESTORE.md")
    rname = sys.argv[sys.argv.index("--restore") + 1] if "--restore" in sys.argv else "Hearthwork-Restore.md"
    out_path = sys.argv[sys.argv.index("--out") + 1] if "--out" in sys.argv else base_path
    base = open(base_path, encoding="utf-8").read()
    rest = open(os.path.join(D, "astra", rname), encoding="utf-8").read()
    assert hashlib.sha256(rest.encode()).hexdigest().startswith(sha_prefix), rname + " changed"
    head, blocks = parse_blocks(base)
    ids = [b for b, _ in blocks]
    body = dict(blocks)
    assert len(ids) == len(set(ids)), "duplicate block id in the base"
    order = list(ids)
    changes = parse_restore(rest)
    seen = set()
    last_after = {}
    for kind, bid, text in changes:
        assert bid in body, "no block %s in the base" % bid
        assert kind == "after" or (kind, bid) not in seen, "%s %s twice" % (kind, bid)  # several new blocks may follow one
        seen.add((kind, bid))
        if kind == "set":
            assert text.strip(), "empty block for " + bid
            body[bid] = text
        elif kind == "cut":
            order.remove(bid)
        else:
            # A new block goes right after bid, or right after the block this file last put after bid (so several
            # "after GNNN" lines keep their order); it is named bid plus the next free letter.
            anchor = last_after.get(bid, bid)
            # ids carry at most two letters (parse_blocks reads G\d{3}[a-z]{0,2}): after G647aa comes G647ab, never
            # G647aaa, which the next parse would fold into G647aa (2026-12-19).
            stem = bid[:-1] if re.search(r"\d[a-z]{2}$", bid) else bid
            n = ord(bid[-1]) - 96 if stem != bid else 0
            while stem + chr(97 + n) in body:
                n += 1
            nid = stem + chr(97 + n)
            body[nid] = text
            order.insert(order.index(anchor) + 1, nid)
            last_after[bid] = nid
    for bid, old, new in FIXES:
        if old not in body[bid] and new in body[bid]:
            continue  # already in the base (a later round applied to a candidate that has it)
        assert body[bid].count(old) == 1, (bid, old[:50])
        body[bid] = body[bid].replace(old, new)
    out = head + "\n".join("<!-- %s -->\n%s\n" % (b, body[b]) for b in order)
    if not out.endswith("\n"):
        out += "\n"
    if dry:
        print(len(changes), "changes;", sum(1 for c in changes if c[0] == "set"), "set,",
              sum(1 for c in changes if c[0] == "cut"), "cut,", sum(1 for c in changes if c[0] == "after"), "new")
        return
    open(out_path, "w", encoding="utf-8").write(out)
    print(hashlib.sha256(out.encode()).hexdigest(), len(out.split()))


if __name__ == "__main__":
    main()
