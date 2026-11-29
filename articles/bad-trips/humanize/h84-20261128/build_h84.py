"""build_h84.py - turn 78's texts (2026-11-28, his message of 18:52 UTC: "can try the human tell attempts after we finish
the bad trips post"), built from the guide's blocks in Git:

- B171: his round-63 wish that the guide not say he sells the plant ("i don't necessarily want to say i sell it in this
  guide since then it looks like a sales pitch"): "though as far as I know nobody else sells it" out. With it gone,
  "People still find it growing in some places" lost what "still" answered, and the fresh read of turn 75 (reads/READS-ns1.md
  in h83) found "some places" names nowhere a reader could look: his "ppl can find it in some places growing (railroad vine
  is one name used)" now says where (warm sandy beaches, which its name says). "the many relatives and cousins" (model
  text, turn 72) said one thing twice: "the other kinds".
- B173: "smooth psychedelic nausea and even smooth the trip": his word "smooth" is for the trip (round 63: "smooth the trip
  makes more sense, and is more accurate also"); the nausea's "smooth" was mine, kept beside his. Nausea settles: "settle".
- B211, B212: the no-sale cut ("although I supply it") and what turn 75's fresh read found: "Flushing niacin" reads as
  flushing niacin out; the Latin name for the plant the line before calls beach morning glory; who orthomolecular doctors
  are; the book as the place that clinical work is written up.
"""
import json, pathlib
HERE = pathlib.Path(__file__).resolve().parent
ART = HERE.parents[1]
T0 = {x['id']: x['md'] for x in json.loads((ART / 'GUIDE-SO-FAR-blocks.json').read_text(encoding='utf-8'))}

B171_N2 = ("In my experience, beach morning glory is the ultimate sledgehammer for stopping a psychedelic trip cold and fast. "
           "By beach morning glory I mean *Ipomoea pes-caprae*, not morning glories in general, since none of the other kinds "
           "I tried worked the same way. People can find it growing wild on warm sandy beaches, sometimes under the name "
           "railroad vine.")
B173_N2 = T0['B173'].replace('A tiny nibble can sometimes smooth psychedelic nausea and even smooth the trip',
                             'A tiny nibble can sometimes settle psychedelic nausea and even smooth the trip')
assert B173_N2 != T0['B173']
B211_N2 = ("Plain niacin, the kind that makes your skin flush, has aborted trips for me and friends, though I like it less "
           "than [beach morning glory](#§beach-morning-glory). I include it because most people can't get that plant.")
B212_N2 = ("Niacin seems to act both like a natural benzodiazepine and like an antipsychotic. Orthomolecular doctors, who "
           "treat illness with high doses of vitamins, have used it for decades for psychotic conditions, and the "
           "psychiatrist Abram Hoffer wrote up that work in *Niacin: The Real Story*.")
SEC_BMG = '\n\n'.join([T0['B170'].lstrip('# ').strip(), B171_N2, B173_N2, T0['B174'], T0['B176'], T0['B178']])
TESTS = {'ns2-b171': B171_N2, 'ns2-b173': B173_N2, 'ns2-sec-bmg': SEC_BMG, 'ns2-b211-b212': B211_N2 + '\n\n' + B212_N2}

if __name__ == '__main__':
    for k, v in TESTS.items():
        (HERE / ('TEST-%s.txt' % k)).write_text(v + '\n', encoding='utf-8')
        print(k, len(v.split()), 'words')

# After batch h84a (b0426828: Medium 44, Low 16; f48a19c7: High 21, Medium 16, High 51; ce28ef7b: High 49, Medium 32):
# B171's new last sentence read Low and the first two Medium, where try 3 read High 69 in one window (0e0bd36d). Two
# minimal pairs from try 3, both without the sale clause: t5 keeps his own words for where ("ppl can find it in some places
# growing (railroad vine is one name used)") without "still", which answered the cut clause; t6 says where to look.
# "the many relatives and cousins" stays in both (try 3 read High with it), so the pair tells what the last sentence did.
# B173's "settle" read Medium 16 by itself where his "smooth ... smooth" read High 88 (9bae6cd1): his version stays.
B171_T3_S12 = ("In my experience, beach morning glory is the ultimate sledgehammer for stopping a psychedelic trip cold and "
               "fast. By beach morning glory I mean *Ipomoea pes-caprae*, not morning glories in general, since none of the "
               "many relatives and cousins I tried worked the same way.")
B171_T5 = B171_T3_S12 + " People can find it growing in some places, under names like railroad vine."
B171_T6 = B171_T3_S12 + " To find it, look on warm sandy beaches, where it also goes by railroad vine."
# Niacin: the Medium window was the long orthomolecular sentence, a definition and two clauses in one: split, the book his.
B212_N3 = ("Niacin seems to act both like a natural benzodiazepine and like an antipsychotic. Orthomolecular doctors, who "
           "use high doses of vitamins, have given it for psychosis for decades. The psychiatrist Abram Hoffer wrote about "
           "that in his book *Niacin: The Real Story*.")
TESTS2 = {'ns3-b171-t5': B171_T5, 'ns3-b171-t6': B171_T6, 'ns3-b211-b212': B211_N2 + '\n\n' + B212_N3}

if __name__ == '__main__':
    for k, v in TESTS2.items():
        (HERE / ('TEST-%s.txt' % k)).write_text(v + '\n', encoding='utf-8')
        print(k, len(v.split()), 'words')

# After batch h84c (6d32671e: B171 try 5 High 59 in one window; 518caf2b: the split read Low 42, worse than try 1):
# B171 try 5 is the version to apply, so t6 is not sent. The section is checked again as sec3 (08dff6fa) had it, with only
# B171 changed (no heading, as in sec1 to sec3), so the window that read Medium 37 there (B173's first two sentences,
# beside B171) is read beside try 5. Niacin try 3 keeps try 1 (ce28ef7b) to "antipsychotic", which read High 49, and
# changes only the sentence that read Medium 32: try 2's three short statements read Low, so the sentence stays one,
# joined the way he talks (the ones who; if you want to read up on that), and the book is back in his words
# ("The clinical literature is discussed in *Niacin: The Real Story* by Abram Hoffer, M.D.").
SEC4 = '\n\n'.join([B171_T5, T0['B173'], T0['B174'], T0['B176'], T0['B178']])
B212_N4 = ("Niacin seems to act both like a natural benzodiazepine and like an antipsychotic. Orthomolecular doctors, the "
           "ones who treat illness with high doses of vitamins, have been using it for psychotic conditions for decades, "
           "and if you want to read up on that, Abram Hoffer, M.D., goes through the clinical literature in "
           "*Niacin: The Real Story*.")
TESTS3 = {'sec4-bmg': SEC4, 'ns4-b211-b212': B211_N2 + '\n\n' + B212_N4}

if __name__ == '__main__':
    for k, v in TESTS3.items():
        (HERE / ('TEST-%s.txt' % k)).write_text(v + '\n', encoding='utf-8')
        print(k, len(v.split()), 'words')

# After batch h84d (90092966: High 46, Medium 50, High 174, Medium 19, High 32; 6c29346c: niacin try 3 High 93 in one
# window): B171 try 5 and niacin try 3 went in (apply_h84.py). The section's Medium 50 window is B171's last sentence and
# B173's first two, which read Medium 37 beside the old B171 too (08dff6fa): those two sentences are mine, kept by him in
# round 63 with his one word, "smooth the trip" ("A whole leaf can easily end the trip and, in my experience, may keep you
# from tripping for days afterward. A tiny nibble can sometimes smooth psychedelic nausea and even smooth the trip ...").
# Turn 74's next step, way 8: the two joined with ", but", since the nibble is the other side of the whole leaf. By itself
# first. And Niacin "Flushes" Trips Out as a section, now that each of its paragraphs reads High by itself.
B173_J = T0['B173'].replace('for days afterward. A tiny nibble can sometimes',
                            'for days afterward, but a tiny nibble can sometimes')
assert B173_J != T0['B173']
B = {x['id']: x['md'] for x in json.loads((ART / 'GUIDE-SO-FAR-blocks.json').read_text(encoding='utf-8'))}
SEC_NIACIN = '\n\n'.join([B['B210'].lstrip('# ').strip(), B['B211'], B['B212'], B['B213'], B['B214'], B['B215']])
TESTS4 = {'b173-j': B173_J, 'sec1-niacin': SEC_NIACIN}

if __name__ == '__main__':
    for k, v in TESTS4.items():
        (HERE / ('TEST-%s.txt' % k)).write_text(v + '\n', encoding='utf-8')
        print(k, len(v.split()), 'words')

# After batch h84e (32220667: B173 joined, Human High 89 in one window by itself; 690dbc50: Niacin "Flushes" Trips Out,
# Human High 201 in one window, done): the section once more, as sec4 had it, with only B173 changed to the join.
SEC5 = '\n\n'.join([B['B171'], B173_J, B['B174'], B['B176'], B['B178']])
assert B['B171'] == B171_T5
TESTS5 = {'sec5-bmg': SEC5}

if __name__ == '__main__':
    for k, v in TESTS5.items():
        (HERE / ('TEST-%s.txt' % k)).write_text(v + '\n', encoding='utf-8')
        print(k, len(v.split()), 'words')

# After batch h84f (095d3a34: High 271, Medium 19, High 32): the join took the Medium 50 window. What is left is B176's
# last line, Medium 19, a whole sentence. In every check with B178 after it, every wording of that line reads High (7a332a1b,
# caae0369, 2dfaa7bb, 79f9e21f); with B174 before it, every wording reads Medium or Low in a window of its own (60554a64,
# e1ccdb68, 64cb7a2a), and in the section too (e1629a55, 3a2d2b12, 90092966, 095d3a34; only 08dff6fa read it High). It is
# a short tail after a long sentence, said again: his way 8 again, joined with ", but", in the order his post had it ("I was
# rushing to help and may have given more than I would now"; in round 62, "I was rushing to help her, so I may have given
# her more than I would give now."). Checked where it reads weak: after B174, and in the section.
B176_J = B['B176'].replace('she was very happy. I may have given her more than I would give now, though, since I was '
                           'rushing to help her.',
                           'she was very happy, but I was rushing to help her, so I may have given her more than I would '
                           'give now.')
assert B176_J != B['B176']
SEC6 = '\n\n'.join([B['B171'], B173_J, B['B174'], B176_J, B['B178']])
TESTS6 = {'b4-bmg-p3p4': B['B174'] + '\n\n' + B176_J, 'sec6-bmg': SEC6}

if __name__ == '__main__':
    for k, v in TESTS6.items():
        (HERE / ('TEST-%s.txt' % k)).write_text(v + '\n', encoding='utf-8')
        print(k, len(v.split()), 'words')
