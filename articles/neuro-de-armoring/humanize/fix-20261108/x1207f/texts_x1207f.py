"""Round x1207f (2026-12-07, his answers of 21:32 UTC): 85 (his Scenario A, ef829e3e), 86 (his agmatine paragraphs,
cc8635db), 87a (the timeline's agmatine add-on), and his Systema link wherever the article asks a reader to calm down
("i'd like to add that anywhere people need to relax (just a simple link is fine no need to explain it again)")."""
import pathlib, re, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import his_x1207f as H  # noqa: E402
ART = (HERE.parents[1] / 'HUMANIZED-SO-FAR.md').read_text(encoding='utf-8')
SECS = ART.split('\n\n')
plain = lambda s: re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', s)
SYS = 'https://systema.innerself.love/'
E_ = 'https://ibogaqueen.substack.com/i/181671197/e-the-save-button-memory-reconsolidation'
GOV = 'https://ibogaqueen.substack.com/i/181671197/b-the-overheating-cpu-glutamate-excitotoxicity'
VOID = 'https://ibogaqueen.substack.com/i/181671197/scenario-c-the-void'
WARN = 'https://ibogaqueen.substack.com/i/181671197/a-complete-guide-to-bio-de-armoring'
DSER = 'https://ibogaqueen.substack.com/i/181671197/d-serine-sessions'
SH = 'https://ibogaqueen.substack.com/i/181671197/2-the-glutamate-shield-anxiety'

# 85: Scenario A, from "Symptoms:" through "Step 3: ... visual memory" (the image after it stays)
a = ART.index('Symptoms: Anxiety, Rage, "Itchy" Brain'); b = ART.index('to overwrite the visual memory\n\n[image 5]') + len('to overwrite the visual memory')
SA_OLD = ART[a:b]
SA = '\n\n'.join(p.strip() for p in H.SA['ef829e3e']['text'].split('\n\n'))
SA = (SA.replace('(see section E)', '(see [section E](' + E_ + '))')
        .replace('[Systema breathing](systema.innerself.love)', '[Systema breathing](' + SYS + ')')
        .replace('the Color-Path Connect game we described earlier', 'the [Color-Path Connect game](' + E_ + ') we described earlier'))
# P46 pointed to "Scenario A's Steps 1 and 2"; his Scenario A has the heart rate back down after Step 1
P46_OLD = "'s Steps 1 and 2), pick a color"
P46_NEW = "'s Step 1), pick a color"

# 86: the agmatine paragraph as he fixed it, in two paragraphs; "feeling lack of motivation" gets its missing "a"
AGM_OLD = [p for p in SECS if p.startswith('Agmatine Sulfate (Optional Trial)')][0]
AGM = '\n\n'.join(p.strip() for p in H.AG['cc8635db']['text'].split('\n\n'))
AGM = (AGM.replace('described in The Governor section', 'described in [The Governor](' + GOV + ') section')
          .replace('(like in The Void section)', '(like in [The Void](' + VOID + ') section)')
          .replace('in the Agmatine Warning at the top', 'in [the Agmatine Warning at the top](' + WARN + ')')
          .replace('On a D-Serine session day', 'On a [D-Serine session](' + DSER + ') day')
          .replace("feeling lack of motivation", "feeling a lack of motivation"))

# 87a
T87_OLD = [p for p in SECS if p.startswith('Optional add-on: Agmatine Sulfate 250–500mg')][0]
T87 = ("Optional add-on: agmatine, dosed as in [the Glutamate Shield](" + SH + "). Don't add it on the same day you start "
       "PS, start D-Serine, change your NAC dose, begin keto, microdose, or start anything else major, so you can tell what "
       "each one does.")

# Systema, a simple link where the article asks the reader to calm down
SYSLINKS = [
    ('at least until your heart rate is back down to your usual resting rate, and under 90 BPM, since',
     'at least until your heart rate is back down to your usual resting rate, and under 90 BPM ([Systema breathing](' + SYS + ') helps), since'),
    ("In practice, I'd do something like 30 seconds of slow breathing, 20 times a day.",
     "In practice, I'd do something like 30 seconds of slow breathing or [Systema breathing](" + SYS + "), 20 times a day."),
    ('My [breathwork page](http://breathwork.u-dont-exist.com/) can help a lot with anxiety and mood too.',
     'My [breathwork page](http://breathwork.u-dont-exist.com/) and [Systema breathing](' + SYS + ') can help a lot with anxiety and mood too.'),
    ('Rescue: "The Fire" + [Chantress Seba]', 'Rescue: "The Fire" + [Systema breathing](' + SYS + ') + [Chantress Seba]'),
]
for o in [SA_OLD, P46_OLD, AGM_OLD, T87_OLD] + [x for x, _ in SYSLINKS]:
    assert ART.count(o) == 1, o[:60]
