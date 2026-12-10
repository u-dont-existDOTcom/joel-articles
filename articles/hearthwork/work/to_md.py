"""Turn the Hearthwork post's Substack editor HTML into Markdown with block ids.

Keeps headings, italics, bold, links, blockquotes and pull quotes; pictures and the
embedded Substack note become IMAGE / EMBED notes on their own lines. Each prose
block gets an id comment (B001...) so later passes can name blocks.

usage: python3 -I to_md.py SOURCE.html OUT.md
"""
import sys
from html.parser import HTMLParser


class Conv(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.blocks = []          # (kind, text)
        self.buf = []
        self.kind = None
        self.skip = 0             # depth inside things we drop
        self.in_note = False
        self.note_href = None
        self.note_text = []
        self.links = []           # stack of hrefs
        self.quote = False
        self.pull = False
        self.list_item = False

    def flush(self):
        text = "".join(self.buf).strip()
        if text and self.kind:
            self.blocks.append((self.kind, text))
        self.buf = []
        self.kind = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        cls = a.get("class", "") or ""
        if self.in_note:
            if tag == "p":
                self.note_text.append("\n")
            return
        if tag == "div" and "comment" == cls.strip():
            self.in_note = True
            self.note_text = []
            return
        if tag == "a" and self.in_note is False and "note-" in cls:
            return
        if tag == "img":
            src = a.get("src", "")
            if "substackcdn" in src or "substack-post-media" in src:
                # original s3 url sits in data-attrs; fall back to src
                import json, html
                da = a.get("data-attrs")
                url = src
                if da:
                    try:
                        url = json.loads(da)["src"]
                    except Exception:
                        pass
                self.flush()
                self.blocks.append(("image", url))
            return
        if tag in ("h1", "h2", "h3", "h4"):
            self.flush()
            self.kind = tag
        elif tag == "p":
            if "button-wrapper" in cls:
                self.skip += 1
                return
            self.flush()
            self.kind = "pull" if self.pull else ("quote" if self.quote else ("li" if self.list_item else "p"))
        elif tag == "blockquote":
            self.flush()
            self.quote = True
        elif tag == "div" and "pullquote" in cls and "pullquote" == cls.split()[0]:
            self.flush()
            self.pull = True
        elif tag == "li":
            self.list_item = True
        elif tag == "hr":
            self.flush()
            self.blocks.append(("hr", "---"))
        elif tag == "br":
            if "ProseMirror-trailingBreak" not in cls and self.kind:
                self.buf.append("<br>")
        elif tag == "em":
            self.buf.append("*")
        elif tag == "strong":
            self.buf.append("**")
        elif tag == "a":
            href = a.get("href", "")
            self.links.append(href)
            self.buf.append("[")

    def handle_endtag(self, tag):
        if self.in_note:
            if tag == "div" and False:
                pass
            return
        if tag == "p" and self.skip:
            self.skip -= 1
            return
        if tag in ("h1", "h2", "h3", "h4", "p"):
            was_pull = self.kind == "pull"
            self.flush()
            if was_pull:
                self.pull = False
        elif tag == "blockquote":
            self.flush()
            self.quote = False
        elif tag == "li":
            self.list_item = False
        elif tag == "em":
            self.buf.append("*")
        elif tag == "strong":
            self.buf.append("**")
        elif tag == "a":
            href = self.links.pop() if self.links else ""
            self.buf.append(f"]({href})")

    def handle_data(self, data):
        if self.in_note:
            self.note_text.append(data)
            return
        if self.skip:
            return
        if self.kind:
            self.buf.append(data)


def main(src, out):
    raw = open(src, encoding="utf-8").read()
    # The note embed: cut it out by hand, keep its link and text as an EMBED note.
    start = raw.find('<div class="comment"')
    note = None
    if start != -1:
        end = raw.find('<div class="react-renderer node-pullquote">', start)
        chunk = raw[start:end]
        import re
        href = re.search(r'href="(https://substack.com/@[^"]+)"', chunk).group(1)
        txt = re.sub(r"<[^>]+>", " ", chunk[chunk.find("FeedProseMirror"):])
        txt = " ".join(txt.split())
        note = (href, txt)
        raw = raw[:start] + "<p>@@NOTE@@</p>" + raw[end:]
    c = Conv()
    c.feed(raw)
    c.flush()
    lines = []
    n = 0
    for kind, text in c.blocks:
        text = text.replace("**", "**").strip()
        if text == "@@NOTE@@" and note:
            lines.append(f"<!-- EMBED Substack note {note[0]} : {note[1][:400]} -->")
            continue
        if kind == "image":
            lines.append(f"<!-- IMAGE {text} -->")
            continue
        if kind == "hr":
            lines.append("---")
            continue
        n += 1
        bid = f"B{n:03d}"
        prefix = {"h1": "# ", "h2": "## ", "h3": "### ", "h4": "#### ", "quote": "> ", "pull": "> PULLQUOTE: ", "li": "- "}.get(kind, "")
        lines.append(f"<!-- {bid} -->\n{prefix}{text}")
    open(out, "w", encoding="utf-8").write("\n\n".join(lines) + "\n")
    print(f"{n} blocks -> {out}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
