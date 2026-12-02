#!/usr/bin/env python3
"""build.py - turn each arm's proposed single edits into texts to check (2026-12-02).

For each paragraph id and each arm (codex: C, opus: O), apply each {"old","new"} edit to the paragraph.
An edit is dropped, and listed, when `old` doesn't occur exactly once, or when the edit changes a digit,
a link or anything inside [...](...): the fidelity of facts and links is checked by code, the sense by a reader.
Writes TEXTS-FAST.json (the starting versions as ID-S0, the candidates as ID-C1.., ID-O1..) and DROPPED.json.
"""
import json, re, sys

LINK = re.compile(r'\[[^\]]*\]\([^)]*\)')


def protected(text):
    return (re.findall(r'\d', text), LINK.findall(text), re.findall(r'https?://\S+', text))


def main(folder):
    paras = json.load(open(folder + '/paragraphs.json'))
    texts, dropped = {}, []
    for pid, t in paras.items():
        texts[pid + '-S0'] = t
    for arm, tag in (('arm-codex', 'C'), ('arm-opus', 'O')):
        try:
            edits = json.load(open('%s/%s/edits.json' % (folder, arm)))
        except FileNotFoundError:
            print(arm, 'has no edits.json')
            continue
        for pid, lst in edits.items():
            if pid not in paras:
                continue
            t = paras[pid]
            for k, e in enumerate(lst, 1):
                old, new = e.get('old', ''), e.get('new', '')
                why = None
                if not old or t.count(old) != 1:
                    why = 'old not found exactly once'
                else:
                    c = t.replace(old, new, 1)
                    if c == t:
                        why = 'no change'
                    elif protected(c) != protected(t):
                        why = 'changes a digit or a link'
                if why:
                    dropped.append({'id': '%s-%s%d' % (pid, tag, k), 'old': old, 'new': new, 'why': why})
                else:
                    texts['%s-%s%d' % (pid, tag, k)] = c
    json.dump(texts, open(folder + '/TEXTS-FAST.json', 'w'), ensure_ascii=False, indent=1)
    json.dump(dropped, open(folder + '/DROPPED.json', 'w'), ensure_ascii=False, indent=1)
    print(len(texts), 'texts;', len(dropped), 'edits dropped')


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else '.')
