"""Build the innerself.love pages of both Hearthwork manuals from the finished text (Joel, 2026-12-23: "Yes replace").

  python3 articles/hearthwork/work/build_site_manuals.py INNERSELF_CLONE OUT_DIR ["2026-12-23T06:30:00.000Z"]

Reads checks/restore/CANDIDATE.md and checks/pairs/CANDIDATE.md (the text of GROUPS-/PAIRS-HUMANIZED.md) and July's page
in the site's repository, and writes for each manual the page body (NAME.html) and the Markdown the site also serves
(NAME.md). July's page keeps its styles, sidebar, script and section addresses. The contents list is made from the
headings, so it can't name a section the text doesn't have. The practice cards stay cards. The diagrams stay, with their
labels in the finished text's words and without July's captions: the paragraphs around each one say it now.
"""
import html, json, os, re, sys
from markdown_it import MarkdownIt

H = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
SLUG = {"groups": "hearthwork-peer-counseling-manual-for-groups", "pairs": "hearthwork-peer-counseling-pairs-manual"}
SRC = {"groups": "checks/restore/CANDIDATE.md", "pairs": "checks/pairs/CANDIDATE.md"}
JULY = {"groups": "manuals/GROUPS-ORIGINAL-20260722.md", "pairs": "manuals/PAIRS-ORIGINAL-20260722.md"}
MAIN = "https://ibogaqueen.substack.com/p/hearthwork-an-integrated-peer-counseling"
CARDS = {"groups": "appendix-j-practice-cards", "pairs": "practice-cards"}
md = MarkdownIt("commonmark", {"html": True, "xhtmlOut": True})

# diagram: (block it follows, keep July's title, [(July's label, new label)]); a label not named here stays
WINDOW = [("Hyper-arousal", "Above the window"), ("flooding · racing thoughts · panic", "flooded · racing thoughts · panic"),
          ("escalating affect · agitation", "breathing fast · more and more agitated"), ("The Window", "Inside the window"),
          ("titration in · resourced moments out · pendulation", "a little of what hurts, then settling down again"),
          ("Hypo-arousal", "Below the window"), ("shutdown · flat affect · dissociation", "shut down · flat voice · dissociating"),
          ("glazed eyes · sudden tiredness · collapse", "eyes glazed over · sleepy all of a sudden · collapse")]
RUPTURE = [("soon, not later", "as soon as you notice"), ("your part, accurately", "as much as was yours"),
           ("reflect before adding", "say back what you heard"), ("what each needs", "what you’d need to go on"),
           ("A rupture, named", "Partway through"), ("becomes a deepening rather than a dissolving", "you may be back at Name again")]
DIAGRAMS = {"groups": {
    "The tiered response model": ("G131", True, [
        ("Tier 1 · Pair-addressable", "Tier 1 · Most of what comes up in a pair"), ("ordinary distress, grief, stuck patterns — standard pair work", "grief, confusion, everyday upsets, old patterns"),
        ("Tier 2 · Pair with named tools", "Tier 2 · The two of you get stuck"), ("looping, dissociation, rigid content — locator, Gendlin Focusing, early close", "Gendlin’s Focusing, the locator, dropping the story or closing early"),
        ("Tier 3 · Group / coordinator-held", "Tier 3 · Bring it to the coordinator or the group"), ("patterns that don't shift, transference, beyond peer skill", "stuck for several sessions, transference, beyond your skill"),
        ("Tier 4 · External help + peer support", "Tier 4 · Look into outside help together"), ("acute crisis: suicidality, psychosis, addiction", "and go right on being there for them")]),
    "The shape of every session": ("G151", True, [
        ("settle in,", "3 to 5 minutes"), ("arrive together", "to get here"), ("teaching", "teaching"), ("orient to", "see how everybody’s"), ("today's work", "doing, then teach"),
        ("equal time,", "each of you gets as"), ("witnessed attention", "much time as the other"), ("return to", "attention back"), ("present time", "in the room")]),
    "The Window of Tolerance": ("G183", True, WINDOW),
    "The three-part structure of a Restorative Circle": ("G327", True, [
        ("facilitator meets each", "facilitator meets with"), ("party separately", "each person separately"), ("— clarify what happened", "what happened?"), ("— check consent", "do they want to meet?"), ("— screen for safety", "is it safe?"),
        ("parties + facilitator", "the people involved, a facilitator"), ("+ impacted community", "and others who’ve been affected"), ("— receiver speaks first", "whoever was harmed goes first"), ("— author reflects back", "the other says back what they heard"),
        ("— community witnesses", "the community witnesses"), ("— mutual understanding sought", "what could repair the harm?"), ("follow-through", "everybody meets"), ("meetings over time", "again afterward"),
        ("— have repair actions", "did they do what"), ("  been taken?", "they said they’d do?"), ("— is more work needed?", "what else has come up?")]),
    "Name · Own · Listen · Reconnect": ("G347", True, RUPTURE)},
  "pairs": {
    "The shape of a pair session": ("P082", False, [
        ("arrive,", "get here,"), ("roles flip ·", "change places,"), ("fresh time, fresh material", "just as much time"), ("grounding", "check out"), ("return to", "get your bearings"), ("present time", "in the room")]),
    "The Window of Tolerance": ("P121", False, WINDOW),
    "Name · Own · Listen · Reconnect": ("P420", False, RUPTURE)}}
ARIA = {"The tiered response model": "The four tiers: most of what comes up in a pair, getting stuck, bringing it to the coordinator or the group, and looking into outside help together",
        "The shape of every session": "Every session: opening silence, check-in and teaching, pair work with a switch halfway, closing silence",
        "The three-part structure of a Restorative Circle": "The three parts of a Restorative Circle: pre-circles, the joined circle and post-circles",
        "Name · Own · Listen · Reconnect": "The four steps for a rupture, in a circle: name, own, listen, reconnect",
        "The shape of a pair session": "A pair session: opening silence, the client's half, the switch, the counselor's half, closing",
        "The Window of Tolerance": "The window of tolerance: a line going up and down inside the window, with flooding above it and shutting down below it"}


def parse(name):
    t = open(os.path.join(H, SRC[name]), encoding="utf-8").read()
    p = re.split(r"(?m)^<!-- ([GP]\d{3}[a-z]{0,2})(?: \|[^\n]*?)? -->\n", t)
    return [(p[i], p[i + 1].strip("\n")) for i in range(1, len(p), 2)]


def figure(name, title, page):
    after, keep, labels = DIAGRAMS[name][title]
    m = [f for f in re.findall(r'<figure class="hw-diagram">.*?</figure>', page, re.S) if ">%s</div>" % title in f]
    assert len(m) == 1, title
    f = re.sub(r"\n<figcaption>.*?</figcaption>", "", m[0], flags=re.S)
    if not keep:
        f = re.sub(r'<div class="hw-diagram-title">.*?</div>\n', "", f)
    for old, new in labels:
        assert f.count(">%s</text>" % old) == 1, (title, old)
        f = f.replace(">%s</text>" % old, ">%s</text>" % html.escape(new, quote=False))
    f = re.sub(r'<svg aria-label="[^"]*"', '<svg aria-label="%s"' % html.escape(ARIA[title]), f, count=1)
    # July's light text on the red tier came out dark: the class's colour won over the attribute
    f = f.replace('class="hw-label-small" fill="#f1e9d8"', 'class="hw-label-small" style="fill:#f1e9d8"')
    return re.sub(r"viewbox=", "viewBox=", f)


def heading(line):
    m = re.fullmatch(r"(#{1,6}) (.*?)(?:\[§\]\(#([^)]+)\))?", line)
    return m and (len(m.group(1)), m.group(2).strip(), m.group(3))


def inline(t):
    return links(md.renderInline(t))


def links(h):
    """Links out of the site open in a new tab, as on July's pages."""
    return re.sub(r'<a href="(https?://(?!innerself\.love)[^"]*)"', r'<a href="\1" rel="noopener" target="_blank"', h)


def render(body):
    """One block's Markdown as HTML, headings with their address and § link."""
    out, buf = [], []

    def flush():
        t = "\n".join(buf).strip("\n"); buf.clear()
        if t:
            h = links(md.render(t)).strip()
            # a long form set as a quote is read at length, so it isn't all in italics
            out.append(re.sub(r"<blockquote>(?=(?:(?!</blockquote>).)*?</p>(?:(?!</blockquote>).)*?<(?:p|ul|ol))", '<blockquote class="hw-form">', h, flags=re.S))
    for line in body.split("\n"):
        hd = heading(line)
        if hd:
            flush(); lv, text, aid = hd
            if lv == 1:
                out.append("<h1>%s</h1>" % inline(text))
            elif aid:
                out.append('<h%d id="%s">%s<a aria-hidden="true" class="hw-anchor-link" href="#%s">§</a></h%d>' % (lv, aid, inline(text), aid, lv))
            else:
                out.append("<h%d>%s</h%d>" % (lv, inline(text), lv))
        elif re.fullmatch(r'<a name="[^"]+"></a>', line.strip()):
            continue  # the heading above has the same address
        else:
            buf.append(line)
    flush()
    return "\n".join(out)


def cards(blocks, name):
    """The practice-cards section: its introduction, then each heading and what follows as a card."""
    out, card = [], None
    for bid, body in blocks:
        first = body.split("\n")[0]; hd = heading(first)
        if hd and hd[0] > 2 and hd[2] != CARDS[name]:
            if card:
                out.append(card)
            card = [hd, []]
            body = "\n".join(body.split("\n")[1:])
        if card:
            card[1].append(render(body))
        else:
            out.append(render(body))
    out.append(card)
    r = []
    for c in out:
        if isinstance(c, str):
            r.append(c); continue
        (lv, text, aid), parts = c
        at = ' id="%s"' % aid if aid else ""
        r.append('<div class="hw-card">\n<div aria-level="%d" class="hw-card-title" role="heading"%s>%s</div>\n<div class="hw-card-body">\n%s\n</div>\n</div>' % (lv, at, inline(text), "\n".join(p for p in parts if p)))
    return "\n".join(r)


def build(name, site, when):
    P = {p["slug"]: p for p in json.load(open(os.path.join(site, "content/ghost/source/posts.json"), encoding="utf-8"))["posts"]}
    page = P[SLUG[name]]["html"]
    blocks = parse(name)
    first = {"groups": ("G001", "G002", "G003"), "pairs": ("P001", "P002", "P003")}[name]
    assert [b for b, _ in blocks[:3]] == list(first)
    follow = {}
    for title, (after, _, _) in DIAGRAMS[name].items():
        follow[after] = figure(name, title, page)
    ids = [b for b, _ in blocks]
    assert all(a in ids for a in follow), "a diagram's block is gone"
    out, toc, i = [], [], 0
    july_nav = page[page.index('<nav class="hw-sidebar-toc">'):page.index("</nav>")]
    while i < len(blocks):
        bid, body = blocks[i]
        hd = heading(body.split("\n")[0])
        for line in body.split("\n"):
            x = heading(line)
            # July's contents list also named some smaller sections; those stay in it
            if x and x[2] and (x[0] in (2, 3) or 'href="#%s">' % x[2] in july_nav):
                toc.append((min(x[0], 3), re.sub(r"<[^>]+>", "", inline(x[1])), x[2]))
        if hd and hd[2] == CARDS[name]:
            out.append(render(body)); j = i + 1
            while blocks[j][1].strip() != "---" and not (heading(blocks[j][1].split("\n")[0]) or (9,))[0] <= 2:
                j += 1
            out.append(cards(blocks[i + 1:j], name)); i = j; continue
        if bid == first[1]:
            out.append(render(body).replace("<p>", '<p class="hw-manual-switcher">', 1))
        elif bid == first[2]:
            m = re.fullmatch(r"\[(.*?)\s*→\]\((.*?)\)", body.strip()); assert m, body
            out.append('<a class="hw-content-banner" href="%s" rel="noopener" target="_blank">%s<span class="hw-content-banner-arrow">→</span></a>' % (m.group(2), inline(m.group(1))))
        else:
            out.append(render(body))
        if bid in follow:
            out.append(follow[bid])
        i += 1
    a = page.index('<ul><li><a class="hw-toc-h2"'); b = page.index("</ul>", a) + 5
    nav = "<ul>" + "".join('<li><a class="hw-toc-h%d" href="#%s">%s</a></li>' % (lv, aid, t) for lv, t, aid in toc) + "</ul>"
    m0 = page.index('<div class="hw-manual-audience">'); m0 = page.index("</div>", m0) + 6
    m1 = page.index("</div></main>")
    root = re.search(r'<div id="(hw-ghost[^"]*)"', page).group(1)
    css = "\n<style>\n#%s .hw-content blockquote.hw-form { font-style: normal; color: var(--ink); }\n#%s .hw-content h5 { font-family: 'Fraunces', serif; font-size: 1.04rem; font-weight: 600; margin: 1.6rem 0 0.5rem; color: var(--ink); scroll-margin-top: 2rem; }\n</style>" % (root, root)
    k = page.index("</style>") + 8
    html_out = page[:k] + css + page[k:a] + nav + page[b:m0] + "\n" + "\n".join(x for x in out if x) + "\n" + page[m1:]
    old = open(os.path.join(H, JULY[name]), encoding="utf-8").read()
    head = old[:old.index("### Contents")]
    head, n = re.subn(r"(?m)^- Updated: .*$", "- Updated: " + when, head); assert n == 1
    text = "\n\n".join(re.sub(r'\n<a name="[^"]*"></a>', "", b) for _, b in blocks)
    md_out = head + "### Contents\n\n" + "\n".join("- [%s](#%s)" % (html.unescape(t), aid) for _, t, aid in toc) + "\n\n" + {"groups": "For groups and communities", "pairs": "For pairs"}[name] + "\n\n" + text + "\n"
    return html_out, md_out


if __name__ == "__main__":
    site, out = sys.argv[1], sys.argv[2]
    when = sys.argv[3] if len(sys.argv) > 3 else "2026-12-23T06:30:00.000Z"
    os.makedirs(out, exist_ok=True)
    for n in ("groups", "pairs"):
        h, m = build(n, site, when)
        open(os.path.join(out, n + ".html"), "w", encoding="utf-8").write(h); open(os.path.join(out, n + ".md"), "w", encoding="utf-8").write(m)
        print(n, len(h), len(m), h.count("<h2"), h.count("<h3"), h.count('class="hw-card"'), h.count("<figure"))
