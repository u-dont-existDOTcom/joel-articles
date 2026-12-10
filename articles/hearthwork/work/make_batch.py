"""Split a Hearthwork Markdown file into Pangram check chunks (heading + up to N paragraphs).

Plain text as a reader sees it: link targets, emphasis marks, block ids, image/embed notes and
pull quotes dropped. Writes a TEXTS-BATCH.json of [key, text, sha256] items and prints each
chunk's words and block ids.

usage: python3 -I make_batch.py IN.md OUT.json PREFIX [MAX_PARAS]
"""
import hashlib
import json
import re
import sys


def plain(s):
    s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s)
    s = s.replace("**", "").replace("<br>", "\n")
    s = re.sub(r"(?<![\w*])\*(?!\s)([^*]+?)\*(?![\w*])", r"\1", s)
    s = re.sub(r"^#+ ", "", s)
    s = re.sub(r"^> ", "", s)
    s = re.sub(r"^- ", "", s)
    return s.strip()


def blocks(md):
    out = []
    for chunk in re.split(r"\n\s*\n", md):
        chunk = chunk.strip()
        m = re.match(r"<!-- (B\d{3}) -->\n(.*)", chunk, re.S)
        if not m:
            continue
        bid, text = m.group(1), m.group(2).strip()
        if text.startswith("> PULLQUOTE"):
            continue
        kind = "h" if text.startswith("#") else "p"
        out.append((bid, kind, plain(text)))
    return out


def main(src, dst, prefix, maxp=6):
    bs = blocks(open(src, encoding="utf-8").read())
    chunks, cur, curh = [], [], None
    def flush():
        if any(k == "p" for _, k, _ in cur):
            chunks.append(list(cur))
    for b in bs:
        if b[1] == "h":
            flush(); cur = [b]; curh = b
        else:
            if sum(1 for _, k, _ in cur if k == "p") >= maxp:
                flush(); cur = [curh] if curh else []
            cur.append(b)
    flush()
    items = []
    for i, ch in enumerate(chunks, 1):
        text = "\n\n".join(t for _, _, t in ch)
        key = f"{prefix}{i:02d}"
        items.append([key, text, hashlib.sha256(text.encode()).hexdigest()])
        print(key, len(text.split()), "words", ch[0][0] + "-" + ch[-1][0])
    json.dump(items, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]) if len(sys.argv) > 4 else 6)
