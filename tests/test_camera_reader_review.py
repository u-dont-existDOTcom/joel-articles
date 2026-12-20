"""Regression for the camera review that silently repaired its own quotation."""
import json
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'tools' / 'humanization'))
import early_read as E

OLD = "The camera under test has room for only one photograph."
NEW = "A camera can be built to hold only its latest photograph."
FINDINGS = [{"id": "test-context", "prefix": OLD, "quote": OLD,
             "objection": "What test? The reader has not been introduced to it."}]


def receipt(text):
    form = E.template(text)
    form.update(status='PASS', links=[[text, 'The storage limit makes the next image matter.']],
                cuts='The opening introduces the storage limit.', findings=FINDINGS,
                resolutions=[dict(id='test-context', decision='fixed', sentence=text,
                                  evidence=text, reason='Introduces the design without assuming a test.')])
    return form


class CameraRegression(unittest.TestCase):
    def test_existing_bad_review_cannot_hide_behind_paraphrase(self):
        form = receipt(OLD)
        form['sentence_quotes'] = ["A camera has room for only one photograph."]
        self.assertTrue(any('substituted paraphrase' in p for p in E.problems(OLD, form, FINDINGS)))
        form['sentence_quotes'] = [OLD]
        self.assertTrue(any('still unchanged' in p for p in E.problems(OLD, form, FINDINGS)))

    def test_reader_objection_cannot_disappear(self):
        form = receipt(NEW)
        form['findings'] = []
        form['resolutions'] = []
        self.assertTrue(any('omitted' in p for p in E.problems(NEW, form, FINDINGS)))
        form = receipt(NEW)
        form['resolutions'] = []
        self.assertTrue(any('no accepted disposition' in p for p in E.problems(NEW, form, FINDINGS)))

    def test_new_wording_and_resolved_objection(self):
        self.assertEqual(E.problems(NEW, receipt(NEW), FINDINGS), [])
        form = receipt(NEW)
        form['resolutions'][0]['evidence'] = 'A test explained later.'
        self.assertTrue(any('visible' in p for p in E.problems(NEW, form, FINDINGS)))

# The actual before/after pair supplied by Joel after PR 902. This regression
# checks information exposure, not a machine's judgment of prose quality.
OPENING = "The missing photographs\n\nA camera may take a photograph that is never saved."
AFTER = "\n\nIn a test of this arrangement, the recorder saved five files between 14:00 and 14:01, numbered 410, 411, 411, 414 and 415. Had the camera failed to take pictures 412 and 413, or had the pictures been lost?"
REJECTED = OPENING + " If the camera has room in memory for only one image, a separate recorder must copy it before the next exposure ends and the new image replaces it." + AFTER
OWNER = OPENING + " The mechanism to address this is to have a separate recorder copy the image the camera doesn't have room to store, before the next exposure ends and the new image replaces it." + AFTER


class ProspectiveCameraRegression(unittest.TestCase):
    def test_identical_prefix_before_the_divergent_sentence(self):
        self.assertEqual(E.before(REJECTED, 3), OPENING)
        self.assertEqual(E.before(OWNER, 3), OPENING)
        self.assertNotIn("recorder", E.before(REJECTED, 3))
        self.assertNotIn("14:00", E.before(OWNER, 3))

    def test_cue_reveal_keeps_later_mechanics_and_test_hidden(self):
        for version, cue in [(REJECTED, "a separate recorder must"),
                             (OWNER, "a separate recorder")]:
            form = E.template(version)
            form['links'][2][0] = cue
            shown = E.through(version, form, 3)
            self.assertEqual(shown, version[:version.index(cue) + len(cue)])
            self.assertNotIn("14:00", shown)

    def test_repeated_sentence_boundaries(self):
        text = "Same sentence. Same sentence. Following sentence."
        self.assertEqual(E.before(text, 1), "")
        self.assertEqual(E.before(text, 2), "Same sentence.")
        self.assertEqual(E.before(text, 3), "Same sentence. Same sentence.")
        with self.assertRaises(ValueError):
            E.before(text, 4)
