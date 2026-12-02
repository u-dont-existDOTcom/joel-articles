#!/usr/bin/env python3
"""edit_search.py - the first try for a paragraph that reads Human with a window below High (rule R-edit-search).

One round instead of one rewrite per try: about eight single edits per paragraph are proposed (by Codex, and by
the editor if it likes), every candidate is checked by itself in Pangram at once, and a fresh reader judges
whether each candidate that reads Human High still reads right. The editor takes one that does.
Evidence: research/pangram-data-20261202/t4-ablation (one small edit often decides) and t5-fast-loop (the trial).

  python3 tools/humanization/edit_search.py brief PARAS.json DIR
      PARAS.json: {id: paragraph text}. Writes DIR/BRIEF.md and DIR/paragraphs.json for the proposer; on the
      laptop, run it with:  codex exec --skip-git-repo-check -s workspace-write -c model_reasoning_effort=medium \\
                              -C DIR -o DIR/last.md - < DIR/BRIEF.md
      An editor's own edits go in DIR/edits-editor.json in the same form as Codex's DIR/edits.json.
  python3 tools/humanization/edit_search.py build DIR
      Applies every proposed edit; drops (and lists in DIR/DROPPED.json) any whose `old` isn't found exactly once
      or that changes a digit, a link or anything inside [...](...). Writes DIR/TEXTS.json (ID-S0 is the paragraph
      as it stands, ID-C1.. Codex's, ID-E1.. the editor's) for pangram_api.py check.
  python3 tools/humanization/edit_search.py passing DIR CHECK.log
      Lists the candidates that read Human with every window High in DIR/PASSING.json and writes DIR/BRIEF-SENSE.md
      for a fresh reader (Codex is enough), who writes DIR/SENSE.json.
  python3 tools/humanization/edit_search.py pick DIR
      Prints, per paragraph, the candidates that read Human High and that the reader kept, with their links.

While R-edit-search is on trial, record each search in the lane's own folder, in edit-search-log.md, one line each:
the date, the paragraph, the checks spent, found or not, and the edit taken.
"""
import json
import os
import re
import sys

LINK = re.compile(r'\[[^\]]*\]\([^)]*\)')

BRIEF = """# Propose single-edit fixes for paragraphs that just miss Human High

Each paragraph in `paragraphs.json` (id to text) is from one of Joel's Substack guides. Pangram read each one as Human, but part of it only at Medium or Low confidence; it has to read Human with every part at High confidence when checked by itself.

For each paragraph, propose **8 single edits**. A single edit changes one place in the paragraph: from one word to about eight words. Make the 8 edits different from each other, in different places where you can. Each edit has to leave the paragraph making full sense and reading naturally: a careful reader shouldn't notice that anything was changed.

Edits of these kinds turned paragraphs like these High in tests:
- a contraction: "did not" → "didn't"; "Not" → "It's not"
- two sentences joined with a connective: "is. That" → "is, because that"; "brain. There" → "brain, where"; "afterward. A" → "afterward, but a"
- a plainer or more concrete word or phrase: "content" → "signs"; "handle" → "take"; "this" → "shadow"; "it." → "the zeolite."; "its own threat level" → "the threat it feels"; "the doses used to end a trip" → "that dose"; "I'm fine trading" → "I don't mind"
- a technical aside cut: "solvent, via HDAC inhibition," → "solvent"; "U.C." → "UC"
- a shorter phrasing: "more of a gamble than a stabilizer" → "a gamble"
- a small connective or qualifier: "happy." → "happy, but"

Never change a fact, number, dose, unit, timing, warning, name, quotation, citation or link (leave anything inside `[...](...)` alone), and add nothing the paragraph doesn't already say. Keep the author's voice.

Write `edits.json` in this folder: an object mapping each id to a list of 8 objects `{"old": "...", "new": "..."}`, where `old` is copied exactly from the paragraph and occurs in it exactly once (include a word or two around it if needed to make it unique), and `new` is what replaces it. Reply with one line saying it is written. No commentary.
"""

SENSE = """# Does each single edit still read right?

`PASSING.json` lists single edits to paragraphs of Joel's Substack guides; the full paragraphs are in `paragraphs.json` (id to text; each edit's `paragraph` names its paragraph). Each edit replaces `old` with `new`, once.

For every edit, read the paragraph before and after it and judge:
1. **Meaning**: does every fact, claim, step, condition, hedge and warning stay exactly as it was? (A dropped "may", a changed subject, or a lost condition is a change.)
2. **Reading**: does the edited paragraph read naturally: grammatical, no seam, no awkward repetition, nothing a careful reader would trip on?
3. **Voice**: does it still sound like the same writer (not stiffer, not more generic)?

Give each edit a verdict: `keep` (all three hold), `doubtful` (one is borderline), or `reject` (one fails), and one short line saying why, quoting the words that matter. Judge each edit on its own; don't propose other edits.

Write `SENSE.json` (edit id → {"verdict": ..., "why": ...}) and `SENSE.md` (counts of each verdict, then every edit as a row: id, old → new, verdict, why). Reply with one line of counts.
"""

PROPOSERS = (('edits.json', 'C'), ('edits-editor.json', 'E'))


def protected(text):
    return (re.findall(r'\d', text), LINK.findall(text), re.findall(r'https?://\S+', text))


def apply_edit(text, old, new):
    """The candidate text, or (None, why) when the edit can't be used."""
    if not old or text.count(old) != 1:
        return None, 'old not found exactly once'
    out = text.replace(old, new, 1)
    if out == text:
        return None, 'no change'
    if protected(out) != protected(text):
        return None, 'changes a digit or a link'
    return out, None


def hh(row):
    w = row.get('windows') or []
    return bool(w) and all(x[0].startswith('Human') and x[1] == 'High' for x in w)


def rows_of(log):
    rows = {}
    for line in open(log, encoding='utf-8'):
        if line.startswith('{'):
            r = json.loads(line)
            rows[r['name']] = r
    return rows


def cmd_brief(paras_file, d):
    os.makedirs(d, exist_ok=True)
    paras = json.load(open(paras_file, encoding='utf-8'))
    json.dump(paras, open(os.path.join(d, 'paragraphs.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    open(os.path.join(d, 'BRIEF.md'), 'w', encoding='utf-8').write(BRIEF)
    print('wrote %s/BRIEF.md and paragraphs.json (%d paragraphs)' % (d, len(paras)))


def cmd_build(d):
    paras = json.load(open(os.path.join(d, 'paragraphs.json'), encoding='utf-8'))
    texts = {pid + '-S0': t for pid, t in paras.items()}
    dropped = []
    for fname, tag in PROPOSERS:
        f = os.path.join(d, fname)
        if not os.path.exists(f):
            continue
        for pid, lst in json.load(open(f, encoding='utf-8')).items():
            if pid not in paras:
                continue
            for k, e in enumerate(lst, 1):
                cand, why = apply_edit(paras[pid], e.get('old', ''), e.get('new', ''))
                key = '%s-%s%d' % (pid, tag, k)
                if why:
                    dropped.append({'id': key, 'old': e.get('old', ''), 'new': e.get('new', ''), 'why': why})
                else:
                    texts[key] = cand
    json.dump(texts, open(os.path.join(d, 'TEXTS.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    json.dump(dropped, open(os.path.join(d, 'DROPPED.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('%d texts to check (%d paragraphs as they stand), %d edits dropped' % (len(texts), len(paras), len(dropped)))


def cmd_passing(d, log):
    rows = rows_of(log)
    edits = {}
    for fname, tag in PROPOSERS:
        f = os.path.join(d, fname)
        if os.path.exists(f):
            edits[tag] = json.load(open(f, encoding='utf-8'))
    passing = []
    for name, r in sorted(rows.items()):
        pid, _, cand = name.rpartition('-')
        if cand == 'S0' or not hh(r) or cand[:1] not in edits:
            continue
        e = edits[cand[0]][pid][int(cand[1:]) - 1]
        start = rows.get(pid + '-S0')
        passing.append({'id': name, 'paragraph': pid, 'old': e['old'], 'new': e['new'], 'link': r.get('dashboard_link'),
                        'start_reads_high_now': bool(start and hh(start))})
    json.dump(passing, open(os.path.join(d, 'PASSING.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    open(os.path.join(d, 'BRIEF-SENSE.md'), 'w', encoding='utf-8').write(SENSE)
    print('%d candidates read Human High; for the reader: %s/BRIEF-SENSE.md' % (len(passing), d))


def cmd_pick(d):
    passing = json.load(open(os.path.join(d, 'PASSING.json'), encoding='utf-8'))
    sense = json.load(open(os.path.join(d, 'SENSE.json'), encoding='utf-8'))
    by = {}
    for p in passing:
        v = (sense.get(p['id']) or {}).get('verdict')
        if v == 'keep':
            by.setdefault(p['paragraph'], []).append(p)
    for pid in sorted(by):
        print(pid)
        for p in by[pid]:
            print('  %s: "%s" -> "%s"  %s' % (p['id'], p['old'], p['new'], p['link']))
    print('%d paragraphs have an edit that reads Human High and that the reader kept' % len(by))


def main(argv=None):
    a = sys.argv[1:] if argv is None else argv
    cmds = {'brief': (cmd_brief, 2), 'build': (cmd_build, 1), 'passing': (cmd_passing, 2), 'pick': (cmd_pick, 1)}
    if not a or a[0] not in cmds or len(a) - 1 != cmds[a[0]][1]:
        sys.exit(__doc__)
    cmds[a[0]][0](*a[1:])
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
