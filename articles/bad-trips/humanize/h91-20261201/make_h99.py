#!/usr/bin/env python3
"""make_h99.py - turn 99: his three rules (doer on every action, objects, direct links) and the two he named for B293
(redundancy, overcompression), applied clause by clause to every paragraph of model text still below Human High.
Writes TEST-<key>.txt and the PREDICT.json entries. The audit for each is in AUDIT-H99.md."""
import json, pathlib, re
HERE = pathlib.Path(__file__).resolve().parent
LED = [json.loads(l) for l in (HERE.parents[0] / 'pangram-ledger.jsonl').read_text(encoding='utf-8').splitlines() if l.strip()]

NEW = {}
NEW['B82'] = ('In practice, that means when they\'re crying, grieving, or touching a real wound, you give them your loving awareness. Don\'t interrogate them about it. And don\'t analyze what\'s going on every thirty seconds, or tell them "bro, you\'re purging ancestral karma" while they\'re white-knuckling the carpet.',
  ['four gerunds with no one crying ("Crying, grieving, remembering ... calls for")', 'nominalized don\'ts with no doer ("Interrogation, analysis ... are generally less helpful")', 'no link to the Zendo principles before it'],
  ['"In practice, that means" (a model writes a fresh topic sentence)', '"while they\'re white-knuckling the carpet" (a model writes "while somebody white-knuckles the carpet")'])
NEW['B83'] = ('Stay present with them, even when what they\'re going through starts stirring things up in you. If it helps, you can say to yourself: *This feeling is allowed to move through. I don\'t have to become it. I can love the part of me that feels it.* Or you can simply ask yourself: *Can I send love to the one who\'s suffering?*',
  ['"Stay present" with no one to stay with, and no link to why the helper needs words for themselves', '"Or simply:" with no doer'],
  ['"starts stirring things up in you" (a model writes "Stay present.")', '"Or you can simply ask yourself" (a model writes "Or simply:")'])
NEW['B87'] = ('So if a horrible thought comes up, don\'t take it for a revelation right away. First check what the body needs, since it may only want quiet, water, rest, or a calmer room. If it\'s overheating, cool it down, and if it\'s chilled, warm it up. Looking after the body this way is spiritual work too, because the body is part of the spiritual field.',
  ['no one taking the thought for a revelation', 'six needs packed in one sentence, cooling and warmth side by side', 'an aphorism with no link ("The body is part of the spiritual field.")'],
  ['"don\'t take it for a revelation right away" (a model writes "isn\'t automatically a revelation")', '"If it\'s overheating, cool it down, and if it\'s chilled, warm it up" (a model writes "cooling, warmth")'])
NEW['B97'] = ('- Their psychosis-like symptoms last after the trip has worn off\n- Sleep won\'t return\n- They become manic, or start thinking about suicide\n- Their panic won\'t settle\n- They can\'t function afterward\n- What comes up from their trauma is more than the people with them can handle',
  ['items with no person in them ("Psychosis-like symptoms outlast the acute state", "Mania or suicidal thinking appears")', '"bigger than the room can hold": a figure with no people'],
  ['"more than the people with them can handle" (a model writes "bigger than the room can hold")', '"last after the trip has worn off" (a model writes "outlast the acute state")'])
NEW['B258'] = ('> I\'m in an intense psychedelic or altered state right now, and I need help staying grounded. I don\'t need you to solve my life. Please just stay with me and talk to me slowly. Remind me where I am, and help me hold off on any big decisions until tomorrow.',
  ['four requests packed in one sentence', '"I need grounding": a noun for what the friend should do'],
  ['"Please just stay with me and talk to me slowly" (a model writes "Please stay with me, speak slowly")', '"help me hold off on any big decisions" (a model writes "help me not make any big decisions")'])
NEW['B272'] = ('Start by opening the [triage app](https://ibogaqueen.com/1625-2/), which has the stripped-down plan for 3 a.m. Turn on a lamp, put your keys away, and keep **"No big actions until morning"** where you can see it. After that, only use your phone to reach a calm person or a support service.',
  ['the app as subject with no reader in the sentence', 'three states with no one doing them ("Once the lamp is on, the keys are away, and ... is visible")'],
  ['"Start by opening the triage app" (a model writes "The triage app has")', '"After that, only use your phone" (a model writes "use the phone only")'])
NEW['B278'] = ('Call your local emergency number (911 in the US) if somebody is in immediate danger or needs medical help, or if there\'s a weapon or a crime in progress. If nobody\'s in physical danger but someone is in a mental-health crisis, you can call or text 988 in the US, and the people who answer can talk you through calming things down and connect you with local services. Outside the US, look up your own emergency number and [crisis line](#§who-to-contact) before you ever need them.',
  ['category nouns with no one in danger ("for immediate danger, a medical emergency")', '988 as the doer of three nominalized services', '"emergency" three times, "In the United States" twice, "immediate" twice'],
  ['"the people who answer can talk you through calming things down" (a model writes "988 can provide mental-health crisis guidance, de-escalation")', '"If nobody\'s in physical danger" (a model writes "when no immediate physical emergency exists")'])
NEW['B282'] = ('- Ask them simple questions, like "Would less light help?" "Music or quiet?" "Closer or farther away?" "Water?" (in small sips) "Need the bathroom?"\n- If you need to set a limit on what they do, say it without humiliating them: "I won\'t help anybody hurt themselves or another person. We are keeping every body safe."',
  ['"Set behavioral boundaries without humiliation": a category and a nominalization with no one humiliated', '"Ask simple questions" with no one asked'],
  ['"If you need to set a limit on what they do, say it without humiliating them" (a model writes "Set behavioral boundaries without humiliation")'])
NEW['B289'] = ('You can also say other things that start from what they believe, like "Maybe you are touching something divine. The divine doesn\'t need you to test it with violence." Or, "Tonight the only commandment is to not hurt anyone, and to sleep first. There\'s nothing to prove and no mission to go on."',
  ['"Other useful lines:" with no one using them and no link to the paragraph before', 'a four-item slogan ("no harm, no proof, no mission, sleep first")'],
  ['"start from what they believe" (a model writes "Other useful lines:")', '"There\'s nothing to prove and no mission to go on" (a model writes "no proof, no mission")'])
NEW['B321'] = ('**Whatever you saw, and however real it felt, it\'s never a reason to hurt anyone tonight, including yourself.** Murder and assault are the obvious ones, but it also means you don\'t pressure anyone into anything, cross someone\'s sexual boundaries, or drive recklessly. If what you saw would mean doing something to a person without their consent, or hurting them, write it in the notebook and leave it there for now.',
  ['"No revelation makes ... safe": an abstract doer, and six harms in one sentence', '"Anything requiring violated consent" passive', '"review it with a clear head" repeats the bold line above the paragraph'],
  ['"Murder and assault are the obvious ones, but" (a model writes a list of six)', '"leave it there for now" (a model writes "until you can review it with a clear head")'])
NEW['B324'] = ('You need to hold off on big actions even more when you feel blissful, and you\'re thinking things like *I am God. I am chosen. Everybody must hear this tonight. I finally understand everything.* Feeling that good doesn\'t mean you\'re safe, and in that state, you probably won\'t want anyone grounding you.',
  ['"The action lock matters": an abstract doer', '"Bliss is not proof of safety, and it often makes grounding less welcome": abstract doers, no one doing the grounding'],
  ['"you probably won\'t want anyone grounding you" (a model writes "it often makes grounding less welcome")', '"Feeling that good doesn\'t mean you\'re safe" (a model writes "Bliss is not proof of safety")'])
NEW['B327'] = ('1. **Have I slept?** Sleep comes before mission.\n2. **Has this happened before, and how did it end?** If you\'ve been through this before, with lost sleep, racing thoughts, pressured speech, or everyone telling you you\'re not yourself, get someone grounded to help you before you act on anything.',
  ['"A recurring pattern ... needs grounded support before action": abstract doer and nominalizations'],
  ['"get someone grounded to help you before you act on anything" (a model writes "needs grounded support before action")'])
NEW['B336'] = ('When we\'re practicing, we say love is here too, and then we act on it. We make the room safer for that person in the corner, and we call for help if they need it. We stop pretending, and we stay with the experience without becoming it.',
  ['"Practice says": an abstract doer', 'four actions in one sentence, "when needed" with no one needing'],
  ['"and then we act on it" (a model writes "so we make the room safer, call for help when needed, stop pretending")', '"for that person in the corner" (a model writes nothing pointing back)'])
NEW['B337'] = ('Doing that is what tripsitting and shadow work come down to, and it\'s how we make the spiritual path practical.',
  ['"the path becoming practical": no one making it so', '"That is" with nothing named'],
  ['"come down to" (a model writes "That is tripsitting, shadow work")'])
NEW['B399'] = ('Where most people go wrong is fighting the terrifying thing with the same energy it feeds on, which only gives it more to hook into. If you meet panic with panic, or hatred with hatred, you end up with a small war going on inside your own mind.',
  ['"The common mistake is fighting": no one fighting', '"Panic fights panic, hatred fights hatred, pride fights pride": abstract doers in a triple', '"a small war is running inside consciousness"'],
  ['"Where most people go wrong" (a model writes "The common mistake")', '"inside your own mind" (a model writes "inside consciousness")'])
NEW['B406'] = ('When you\'re on psychedelics or deep in an intense practice, what comes up might be real trauma. It might also be symbolic, a distorted fragment, a fear or a fantasy, an archetype or a past-life story, and often it\'s a mix of these. So don\'t dismiss what you see, but don\'t treat the certainty you feel in that state as evidence either.',
  ['"Psychedelics and intense practices can bring up": abstract doers with eight objects in one sentence', 'two "Don\'t" sentences with no link'],
  ['"So don\'t dismiss what you see, but" (a model writes "Don\'t dismiss what arises.")'])
NEW['B408'] = ('If you see or remember something like abuse, a betrayal or a murder, a past life, or a hidden crime or cosmic plot, write it down, and get yourself somewhere safe. Don\'t confront anybody about it while you\'re still intoxicated or destabilized. Once you\'ve slept, go back to it with someone grounded you trust, like a trauma-informed therapist or an integration specialist.',
  ['"while intoxicated or destabilized" with no one intoxicated', 'a six-item list and a three-item list'],
  ['"while you\'re still intoxicated or destabilized" (a model writes "while intoxicated or destabilized")', '"go back to it with someone grounded you trust" (a model writes "Return to it after sleep with")'])
NEW['B409'] = ('Putting it off doesn\'t mean what you saw is unimportant, and it may matter deeply. It could be true psychologically, or symbolically, or literally, or only partly true, or false in the form it first took. You don\'t have to work out which one it is tonight.',
  ['"The experience may matter deeply": an abstract doer with no link to "don\'t confront tonight"', '"You don\'t have to decide tonight": decide what'],
  ['"Putting it off doesn\'t mean" (a model writes "The experience may matter deeply.")', '"which one it is" (a model writes "decide tonight")'])
NEW['B428'] = ('While you\'re still destabilized, don\'t take more psychedelics, cannabis or ketamine. Hold off on intense breathwork and fasting too, and don\'t push kundalini, skip sleep, or take meditation or stretching to extremes. And don\'t book another ceremony to fix it. You can go back to deep practice once you feel the floor under you again.',
  ['one sentence with eight actions', '"while destabilized" with no one destabilized', '"Deep practice can wait until the floor is back": abstract doer'],
  ['"once you feel the floor under you again" (a model writes "until the floor is back")', '"Hold off on intense breathwork and fasting too" (a model writes one list)'])
NEW['B429'] = ('Then ask yourself what actually happened. Which parts came from your body or your surroundings, and which were emotional? Was some of it old trauma, or fantasy? What was useful, and did any of it change how you act? And what does each part need from you now: therapy, an apology, rest, or just some plain practical action?',
  ['seven questions in a row of one shape', '"Then ask" with no one asked', '"What changed behavior?" with no one behaving'],
  ['"did any of it change how you act" (a model writes "What changed behavior?")', '"Then ask yourself" (a model writes "Then ask")'])
NEW['R27-PFA2'] = ('But if they want to talk about it right now, don\'t try to win an argument with their visions, the entities they spoke to, the memories that surfaced, or whatever cosmic conclusions they reached ten minutes ago... At the same time, don\'t just stay quiet if they say something harmful, like a plan that ends with somebody getting hurt, because they might take your silence to mean you agree.',
  ['"don\'t let silence validate anything harmful": an abstract doer (silence) and a category ("anything harmful")', 'two sentences opening "But"'],
  ['"they might take your silence to mean you agree" (a model writes "don\'t let silence validate")'])
NEW['B144'] = ('1. **Use [DMSO](#§dmso) right away. Smell humic acid; if that doesn\'t help, take a 5mg lick of it.** (See [humic acid evidence here](http://humicacid.u-dont-exist.com).) **Smell the [Metta NMT sniffer](#§metta-sniffer-chill-love)** (described in [loveyhuasca guide](http://loveyhuasca.info)).\n2. **While the DMSO is working, ask what the symptoms actually are.** If you don\'t know what\'s wrong yet, don\'t tell them it\'s fine.\n3. **If they took a psychedelic, use [*Ipomoea pes-caprae*](#§beach-morning-glory) to stop the trip.** At this point, keeping them safe matters more than letting the trip finish.\n4. **If they took MDMA, switch to magnesium chloride and the other [electrolytes](#§mdma-magnesium-alarm) instead.**\n5. **Call for medical help at the same time** if you see neurological signs like the ones in the checks above, dangerous heat, a seizure that goes on or keeps coming back, trouble breathing, severe chest pain, or collapse, or if you can\'t get them stable.',
  ['"DMSO immediately" with no verb', '"while the DMSO is being used" passive', '"Do not manufacture reassurance from missing information": nominalizations', '"when basic stability cannot be established" passive'],
  ['"don\'t tell them it\'s fine" (a model writes "Do not manufacture reassurance from missing information")', '"if you can\'t get them stable" (a model writes "when basic stability cannot be established")'])
NEW['B387'] = ('Put one hand on your heart and the other on your solar plexus just below it, and send love to your inner child. Sometimes you\'ll feel the whole field shift when you do that. Once you feel the love reaching your inner child, send it out toward all the beings who are suffering right now. When you realize you\'re not the only one suffering, your awareness can open up in a way that feels liberating, and that\'s real heart magic.',
  ['"Once love reaches the inner child": an abstract doer', '"Recognizing ... can open awareness": a gerund doing the opening', '"the heart", "the inner child" with no one\'s heart'],
  ['"Sometimes you\'ll feel the whole field shift" (a model writes "Sometimes that shifts the whole field.")', '"When you realize you\'re not the only one suffering" (a model writes "Recognizing that you are not the only one suffering")'])
NEW['B95'] = ('You can start [the remedies below](#§medical-and-brain-rescue) while you wait for help to arrive.',
  ['two passives and an abstract doer ("The remedies below can begin while help is being arranged")'],
  ['"while you wait for help to arrive" (a model writes "while help is being arranged")'])

def lineage(bid):
    for r in reversed(LED):
        if r.get('type') == 'prediction' and re.search(r': %s as the guide has it' % re.escape(bid), r.get('lineage', '')):
            return r['lineage']
    raise SystemExit('no lineage for ' + bid)

P = json.loads((HERE / 'PREDICT.json').read_text(encoding='utf-8'))
keys = []
for bid, (text, tells, human) in NEW.items():
    k = bid.lower().replace('-', '') + 'ca'
    (HERE / ('TEST-%s.txt' % k)).write_text(text + '\n', encoding='utf-8')
    P[k] = {'lineage': lineage(bid), 'scope': 'paragraph', 'call': 'Human', 'chance': 0.6,
            'decides': 'whether his three rules of 2026-12-05 (a doer on every action, every object named, a direct link between sentences) and the two he named for B293 (no idea said twice, no sentence packed with three claims), applied clause by clause, move a paragraph the edit search could not',
            'tells': tells, 'human': human,
            'humanized': 'rewritten from the clause audit (AUDIT-H99.md, tools/humanization/clause_audit_brief.md): every action given its doer, every object named, each sentence linked to the one before, repeats cut, packed sentences split; his locked words untouched',
            'diagnosis': 'the as-it-stands check read AI; his fixes of B291 and B293 show the defect sits in every clause, which a one-edit search cannot reach',
            'after_fix': 'as the guide has it, AI', 'first_fix': 'the clause audit, all clauses at once'}
    keys.append(k)
(HERE / 'PREDICT.json').write_text(json.dumps(P, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
# the blind writer's two (lesson romance-2026-11-22h): new lineages
for k, bid, sec in (('b291blind', 'B291', 'When Talk Turns to Harm'), ('b293blind', 'B293', 'When Talk Turns to Harm')):
    src = HERE / 'blind-h99' / ('TEST-%s-blind.txt' % bid.lower())
    (HERE / ('TEST-%s.txt' % k)).write_text(src.read_text(encoding='utf-8').strip() + '\n', encoding='utf-8')
    P[k] = {'lineage': 'bad-trips %s: %s blind rewrite from the clause audit (h99)' % (sec, bid), 'scope': 'paragraph', 'call': 'AI', 'chance': 0.55,
            'decides': 'whether the clause audit, given to a fresh writer that never saw his version, reaches Human High on the paragraph he fixed (lesson romance-2026-11-22h)',
            'tells': ['a fresh Fable writer\'s text; the neuro lane\'s 20 such rewrites read 0 of 20 Human High'], 'human': ['"without a fuss" (a model writes "quietly")'] if bid == 'B291' else ['"if you have them" (a model writes "if available")'],
            'humanized': 'a fresh Fable writer\'s rewrite of my version, from blind-h99/BRIEF-CLAUSE-AUDIT-BLIND.md and the section as it stood, without his version (blind-h99/WRITER.md)',
            'diagnosis': 'the blind test of lesson bad-trips-2026-12-05a', 'after_fix': 'my version: AI High', 'first_fix': 'the clause audit, by a fresh writer'}
    keys.append(k)
(HERE / 'PREDICT.json').write_text(json.dumps(P, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
print(' '.join(keys))
