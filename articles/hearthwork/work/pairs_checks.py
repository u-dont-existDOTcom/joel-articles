"""Pangram checks for a batch of GPT 6.3 Astra's pairs manual (manuals/astra/Pairs-PN.md), run on my side.

A batch file has an id line before every block: `<!-- P014 -->`, or `<!-- P014 | G120 -->` when the block carries the
finished group manual's G120 (manuals/GROUPS-HUMANIZED.md) fitted to a pair.

Writes checks/pairs/R-PN.json for round.py:
  singles   every block that isn't a heading, alone; a block under 50 words goes with the next block in its section (or
            the one before it, at a section's end). A block whose words are exactly its group block's, already checked
            there, is listed as carried and not checked again.
  sections  each section's paragraphs in order, no headings, in stretches of about five or six paragraphs (at most about
            600 words), the way his extension reads a page.

  python3 articles/hearthwork/work/pairs_checks.py P1 SHA_PREFIX
"""
import hashlib, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import apply_restore as a

H = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
MARK = re.compile(r"^<!-- (P\d{3}[a-z]{0,2})(?: \| (G\d{3}[a-z]{0,2}(?:[ ,]+G\d{3}[a-z]{0,2})*))? -->\s*$", re.M)


def parse(text):
    """[(pid, [gids], body)] in order."""
    out, marks = [], list(MARK.finditer(text))
    for i, m in enumerate(marks):
        end = marks[i + 1].start() if i + 1 < len(marks) else len(text)
        gids = re.findall(r"G\d{3}[a-z]{0,2}", m.group(2) or "")
        out.append((m.group(1), gids, text[m.end():end].strip("\n")))
    ids = [p for p, _, _ in out]
    assert len(ids) == len(set(ids)), "duplicate id"
    return out


def is_heading(t):
    """A heading, or a horizontal rule between parts: a break, never checked as text."""
    return t.lstrip().startswith("#") or t.strip() in ("---", "***", "___")


def plain(t):
    t = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", t)
    t = re.sub(r"\*{1,2}([^*\n]+)\*{1,2}", r"\1", t)
    lines = []
    for ln in t.split("\n"):
        ln = re.sub(r"^\s*(?:[-*]|\d+\.)\s+", "", ln)
        ln = re.sub(r"^\s*>\s?", "", ln)
        ln = ln.rstrip().rstrip("\\").rstrip()
        if ln.strip():
            lines.append(ln.strip())
    return "\n".join(lines)


def main():
    """Batch mode: pairs_checks.py P1 SHA. Fix mode: pairs_checks.py --fix Pairs-Fix1.md SHA PREFIX, which reads the
    candidate (checks/pairs/CANDIDATE.md, after pairs_apply.py fix) and checks only the fixed blocks, and the stretches
    of the sections they are in."""
    changed = None
    if sys.argv[1] == "--fix":
        name, sha, batch = sys.argv[2], sys.argv[3], sys.argv[4]
        src = open(os.path.join(H, "manuals/astra", name), encoding="utf-8").read()
        assert hashlib.sha256(src.encode()).hexdigest().startswith(sha), name + " changed"
        changed = {p for p, _, _ in parse(src)}
        blocks = parse(open(os.path.join(H, "checks/pairs/CANDIDATE.md"), encoding="utf-8").read())
    else:
        batch, sha = sys.argv[1], sys.argv[2]
        src = open(os.path.join(H, "manuals/astra/Pairs-%s.md" % batch), encoding="utf-8").read()
        assert hashlib.sha256(src.encode()).hexdigest().startswith(sha), "Pairs-%s.md changed" % batch
        blocks = parse(src)
    _, g = a.parse_blocks(open(os.path.join(H, "manuals/GROUPS-HUMANIZED.md"), encoding="utf-8").read())
    g = dict(g)
    common = {"call": "Human", "chance": 0.6, "humanized": "GPT 6.3 Astra, pairs %s (%s)" % (batch, sha),
              "short_ok": "headings, item numbers and blanks, which aren't sentences",
              "reader": "read against the July pairs manual and the finished group manual first",
              "fix": "if it reads below High: send it back to Astra with the window"}
    tries, carried = [], []
    # sections: runs of non-heading blocks between headings
    sections, cur = [], []
    for pid, gids, body in blocks:
        if is_heading(body):
            if cur:
                sections.append(cur)
            cur = []
        else:
            cur.append((pid, gids, body))
    if cur:
        sections.append(cur)
    for sec in sections:
        if changed is not None and not any(p in changed for p, _, _ in sec):
            continue
        for k, (pid, gids, body) in enumerate(sec):
            if changed is not None and pid not in changed:
                continue
            text = plain(body)
            if gids and len(gids) == 1 and gids[0] in g and plain(g[gids[0]]) == text:
                carried.append(pid)
                continue
            key = "hwp-%s-%s" % (batch, pid)
            if len(text.split()) < 50 and len(sec) > 1:
                if k + 1 < len(sec):
                    nb = sec[k + 1]
                    text = text + "\n" + plain(nb[2])
                else:
                    nb = sec[k - 1]
                    text = plain(nb[2]) + "\n" + text
                key += "+" + nb[0]
            tries.append(dict(common, key=key, lineage="hwp-" + pid, text=text,
                              diag="pairs block %s alone%s" % (pid, " (from %s)" % ", ".join(gids) if gids else "")))
        # stretches of five or six paragraphs, at most about 600 words
        run, words, n = [], 0, 0
        for pid, gids, body in sec + [(None, None, None)]:  # the sentinel closes the last stretch (Astra found the bug)
            t = plain(body) if body else ""
            if body is None or (run and (len(run) >= 6 or words + len(t.split()) > 600)):
                if len(run) >= 2:
                    n += 1
                    tries.append(dict(common, key="hwpS-%s-%s" % (batch, run[0][0]), lineage="hwpS-%s" % run[0][0],
                                      scope="section", chance=0.55, text="\n".join(x[1] for x in run),
                                      diag="pairs %s to %s in context, paragraphs only" % (run[0][0], run[-1][0])))
                run, words = [], 0
            if body is not None:
                run.append((pid, t))
                words += len(t.split())
    seen, uniq = set(), []
    for t in tries:  # a block with its neighbour can be word for word a two-paragraph stretch, or the neighbour's pair
        if t["text"] in seen:
            continue
        seen.add(t["text"])
        uniq.append(t)
    tries = uniq
    os.makedirs(os.path.join(H, "checks/pairs"), exist_ok=True)
    out = os.path.join(H, "checks/pairs/R-%s.json" % batch)
    json.dump({"batch": "pairs-" + batch, "tries": tries, "carried": carried}, open(out, "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    singles = [t for t in tries if t.get("scope") != "section"]
    print("%d blocks; %d checked alone (%d words), %d carried unchanged, %d stretches (%d words)" % (
        len(blocks), len(singles), sum(len(t["text"].split()) for t in singles), len(carried),
        len(tries) - len(singles), sum(len(t["text"].split()) for t in tries if t.get("scope") == "section")))


if __name__ == "__main__":
    main()
