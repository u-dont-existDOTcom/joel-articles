#!/usr/bin/env python3
"""make_variants.py - one-change variants of fail->pass paragraph pairs (2026-12-02).

For each pair (a paragraph's last version below Human High and its next version, which read Human High),
the word-level differences are grouped into change units (differences one word apart or closer join).
For each unit i: F+i is the failing version with only that change made; P-i is the passing version with
only that change undone. Both versions are also checked again as they are (F0, P0), because Pangram's
reading can drift. Pairs with more than MAX_UNITS units are left out and listed.
"""
import difflib, json, sys

MAX_UNITS = 10


def units(a, b):
    ops = [o for o in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes() if o[0] != 'equal']
    merged = []
    for o in ops:
        if merged and o[1] - merged[-1][2] <= 1 and o[3] - merged[-1][4] <= 1:
            m = merged[-1]
            merged[-1] = ('replace', m[1], o[2], m[3], o[4])
        else:
            merged.append(o)
    return merged


def apply(a, b, chosen):
    """a with only the units in `chosen` changed to b's words."""
    out, pos = [], 0
    for _, i1, i2, j1, j2 in chosen:
        out += a[pos:i1] + b[j1:j2]
        pos = i2
    return ' '.join(out + a[pos:])


def main(src, dst, mapfile):
    pairs = json.load(open(src))
    texts, meta, skipped = {}, {}, []
    for p in pairs:
        a, b = p['fail']['text'].split(), p['pass']['text'].split()
        us = units(a, b)
        if not us or len(us) > MAX_UNITS:
            skipped.append({'id': p['id'], 'units': len(us)})
            continue
        texts[p['id'] + '-F0'] = ' '.join(a)
        texts[p['id'] + '-P0'] = ' '.join(b)
        for k, u in enumerate(us, 1):
            texts['%s-F+%d' % (p['id'], k)] = apply(a, b, [u])
            inv = (u[0], u[3], u[4], u[1], u[2])
            texts['%s-P-%d' % (p['id'], k)] = apply(b, a, [inv])
            meta['%s#%d' % (p['id'], k)] = {'fail_words': ' '.join(a[u[1]:u[2]]), 'pass_words': ' '.join(b[u[3]:u[4]])}
    json.dump(texts, open(dst, 'w'), ensure_ascii=False, indent=1)
    json.dump({'units': meta, 'skipped': skipped}, open(mapfile, 'w'), ensure_ascii=False, indent=1)
    print(len(texts), 'texts;', len(meta), 'units;', len(skipped), 'pairs skipped')


if __name__ == '__main__':
    main(*sys.argv[1:4])
