"""Regression coverage for the last editorial pass, including cuts and moves."""
import contextlib
import io
import json
import pathlib
import sys
import subprocess
import tempfile
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'tools' / 'humanization'))
import early_read as E
import pangram_ledger as L
import suggestion_review as R

TEXT = 'The tray was weighed twice. The difference gives the mass removed.'


def checked():
    return dict(E.template(TEXT), status='PASS', cuts='The second weighing explains the subtraction.',
                links=[['tray', 'Identifies the object weighed'], ['difference', 'Uses the two weights']])


class EarlyRead(unittest.TestCase):
    def test_cue_and_coverage(self):
        good = checked()
        self.assertEqual(E.problems(TEXT, good), [])
        rows = good['links']
        for bad in (None, [], {}, E.template(TEXT), dict(good, status='FAIL'), dict(good, cuts=''),
                    dict(good, links=rows[:1]), dict(good, links=rows[::-1]),
                    dict(good, links=[rows[0], ['difference', 'PASS']]),
                    dict(good, links=[rows[0], ['difference', rows[0][1]]]),
                    dict(good, links=[rows[0], ['difference', 1]])):
            with self.subTest(bad=bad):
                self.assertTrue(E.problems(TEXT, bad))
        self.assertTrue(E.problems(TEXT.replace('twice', 'again'), good))
        self.assertTrue(E.problems(TEXT.replace('. ', '.\n\n'), good))

    def test_line_with_no_word_is_quoted_whole(self):
        text = 'The command prints a separator.\n--\nThe second match follows.'
        rows = [['separator', 'Says what comes between the matches'], ['--', 'The separator itself'],
                ['second match', 'What the separator sets apart']]
        good = dict(E.template(text), status='PASS', cuts='The separator stays between the two matches.', links=rows)
        self.assertEqual(E.problems(text, good), [])
        for cue in ('', '-'):
            with self.subTest(cue=cue):
                self.assertTrue(E.problems(text, dict(good, links=[rows[0], [cue, rows[1][1]], rows[2]])))
        self.assertTrue(E.problems(TEXT, dict(checked(), links=[['.', 'Identifies the object weighed'], checked()['links'][1]])))

    def test_blind_view_hides_the_answer_and_the_review(self):
        self.assertEqual(E.through(TEXT, checked(), 2), 'The tray was weighed twice. The difference')
        with self.assertRaises(ValueError):
            E.through(TEXT, checked(), 0)

    def test_pending_view_uses_only_the_target_sentence_and_first_exact_cue(self):
        text = 'The tray was weighed.\n\nThe tray and its tray liner were weighed. The tray was empty.'
        form = E.template(text)
        form['links'][1][0] = 'tray'
        self.assertEqual(E.through(text, form, 2), 'The tray was weighed.\n\nThe tray')
        form['links'][1][0] = 'empty'
        with self.assertRaises(ValueError):
            E.through(text, form, 2)  # Only the following sentence has that cue.

    def test_view_rejects_stale_or_invalid_inputs(self):
        form = E.template(TEXT)
        form['links'][0][0] = 'tray'
        for n in (None, True, 0, -1, 3, '1', 1.0):
            with self.subTest(n=n), self.assertRaises(ValueError):
                E.through(TEXT, form, n)
        for bad in (None, {}, dict(form, schema='unknown'), dict(form, status='FAIL'), dict(form, links=[]),
                    dict(form, links=[None, None]), dict(form, links=[['tray'], []])):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                E.through(TEXT, bad, 1)
        for cue in ('', ' ', '.', None, 1, 'difference', 'twice. The'):
            form['links'][0][0] = cue
            with self.subTest(cue=cue), self.assertRaises(ValueError):
                E.through(TEXT, form, 1)
        with self.assertRaises(ValueError):
            E.through(TEXT.replace('removed', 'lost'), checked(), 1)

    def test_show_precedes_pass_but_cannot_finalize_a_pending_read(self):
        with tempfile.TemporaryDirectory() as folder:
            page, record = pathlib.Path(folder)/'page.txt', pathlib.Path(folder)/'read.json'
            page.write_text(TEXT)
            form = E.template(TEXT)
            form['links'][0][0] = 'tray'
            record.write_text(json.dumps(form))

            def run(mode, *args):
                return subprocess.run([sys.executable, E.__file__, mode, str(page), str(record), *args],
                                      capture_output=True, text=True)

            result = run('show', '--through', '1')
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stdout, 'The tray\n')
            self.assertEqual(json.loads(record.read_text()), form)
            for args in ((), ('--through', '0'), ('--through', '2'), ('--through', '3')):
                refused = run('show', *args)
                self.assertEqual(refused.returncode, 2)
                self.assertEqual(refused.stdout, '')
            record.write_text(json.dumps(dict(checked(), status='PENDING')))
            self.assertEqual(run('show', '--through', '2').stdout, 'The tray was weighed twice. The difference\n')
            self.assertEqual(run('check').returncode, 2)
            record.write_text(json.dumps(checked()))
            self.assertEqual(run('check').returncode, 0)
            page.write_text(TEXT.replace('removed', 'lost'))
            stale = run('show', '--through', '1')
            self.assertEqual(stale.returncode, 2)
            self.assertEqual(stale.stdout, '')

    def test_missing_or_stale_form_writes_no_prediction(self):
        with tempfile.TemporaryDirectory() as folder:
            d = pathlib.Path(folder)
            page, log, form = d/'page.txt', d/'ledger', d/'read.json'
            page.write_text(TEXT)
            args = ['predict', str(log), '--lineage', 'test', '--scope', 'paragraph', '--text', str(page),
                    '--call', 'AI', '--chance', '0.4', '--tells', 'parallel syntax', '--humanized',
                    'Kept the reason for the two weighings explicit.']
            with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(L.main(args), 2)
                args += ['--early-read', str(form)]
                self.assertEqual(L.main(args), 2)
                form.write_text('[]')
                self.assertEqual(L.main(args), 2)
                form.write_text(json.dumps(checked()))
                page.write_text(TEXT.replace('twice', 'again'))
                self.assertEqual(L.main(args), 2)
                self.assertFalse(log.exists())
                page.write_text(TEXT + '\n')
                self.assertEqual(L.main(args), 0)
                row = L.read(log)[0]
                self.assertEqual(row['early_read'], checked())
                batch = d/'batch.json'
                batch.write_text(json.dumps({'test': TEXT}))
                self.assertEqual(L.main(['check', str(log), str(batch)]), 0)
                row.pop('early_read')
                log.write_text(json.dumps(row))
                self.assertEqual(L.main(['check', str(log), str(batch)]), 1)

    def test_deletion_changes_the_join_even_without_new_words(self):
        bl = R.blocks('First fact.\n\nAn explanation.\n\nLast fact.')
        card = {'edits': [{'block': 1, 'before': 'An explanation.', 'after': ''}]}
        joined = 'First fact.\n\nLast fact.'
        self.assertEqual(R.early_read_text(card, bl), joined)
        self.assertTrue(R.early_read_problems({}, card, bl))
        card['early_read'] = dict(E.template(joined), status='PASS', cuts='The second fact names the effect.',
                                  links=[['First', 'Sets the premise'], ['Last', 'States the result']])
        self.assertFalse(R.early_read_problems({}, card, bl))
        self.assertTrue(R.early_read_problems({}, card, R.blocks('Revised.\n\nAn explanation.\n\nLast fact.')))

    def test_batch_generator_checks_before_writing(self):
        script = pathlib.Path(L.__file__).with_name('pangram_batch_gen.py')
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder)
            draft, out = path / 'inputs.json', path / 'actions.json'
            draft.write_text(json.dumps({'page': TEXT}))
            args = [sys.executable, str(script), str(draft), str(out), 'page']
            refused = subprocess.run(args, capture_output=True, text=True)
            self.assertIn('REFUSED', refused.stderr)
            self.assertFalse(out.exists())
            L.append(path / 'pangram-ledger.jsonl',
                     dict(type='prediction', id='page', sha256=L.sha256(TEXT), early_read=checked()))
            passed = subprocess.run(args, capture_output=True, text=True)
            self.assertEqual(passed.returncode, 0, passed.stderr)
            self.assertTrue(out.exists())

    def test_move_and_insertion_require_the_result_in_order(self):
        bl = R.blocks('Left.\n\nMiddle.\n\nRight.')
        card = {'moves': [{'before': 0, 'blocks': [2]}], 'inserts': [{'before': 1, 'text': 'Extra.'}]}
        self.assertEqual(R.early_read_text(card, bl), 'Right.\n\nLeft.\n\nExtra.\n\nMiddle.')
        self.assertTrue(R.early_read_problems({'built': '2026-12-20'}, card, bl))
        self.assertFalse(R.early_read_problems({'built': '2026-12-19'}, card, bl))
        self.assertFalse(R.early_read_problems({}, {'advice': 'ask'}, bl))
