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
