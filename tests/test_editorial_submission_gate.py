"""Exercise the real submission/export boundary, without a browser account or paid request."""
import json
import pathlib
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

TOOLS = pathlib.Path(__file__).resolve().parents[1] / 'tools' / 'humanization'
sys.path.insert(0, str(TOOLS))
import early_read as E
import pangram_ledger as L
import pangram_api as API

TEXT = 'The tray was weighed twice. The difference shows how much water was lost.'
BASE = 'The tray was weighed once. A second measurement is needed before comparing its weight.'


def form(text):
    f = E.template(text)
    f.update(status='PASS', cuts='The loss follows from the two measurements.',
             links=[[s, 'Fixture: premise %d and its relation to the measured difference' % n]
                    for n, s in enumerate(E.sentences(text), 1)])
    return f


def record(text, ident='tray#1', **kwargs):
    return dict(type='prediction', id=ident, lineage='tray', sha256=L.sha256(text),
                early_read=form(text), **kwargs)


class Boundary(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.d = pathlib.Path(self.temp.name)
        self.ledger = self.d / 'pangram-ledger.jsonl'
        self.items = self.d / 'drafts.json'
        self.items.write_text(json.dumps({'tray': TEXT}))
        self.out = self.d / 'admitted.json'
        self.text_out = self.d / 'admitted.txt'

    def prepare(self):
        return subprocess.run([sys.executable, str(TOOLS / 'pangram_ledger.py'), 'prepare',
                               str(self.ledger), str(self.items), '--out', str(self.out),
                               '--text-out', str(self.text_out)], capture_output=True, text=True)

    def assert_blocked(self):
        r = self.prepare()
        self.assertNotEqual(r.returncode, 0)
        self.assertIn('REFUSED', r.stderr)
        self.assertFalse(self.out.exists())
        self.assertFalse(self.text_out.exists())
        return r

    def test_no_prediction_and_pending_or_stale_review_do_not_export(self):
        self.assert_blocked()
        row = record(TEXT)
        row['early_read']['status'] = 'PENDING'
        L.append(self.ledger, row)
        self.assert_blocked()
        row['early_read'] = form(BASE)
        self.ledger.write_text(json.dumps(row) + '\n')
        self.assert_blocked()
        row['early_read'] = form(TEXT)
        row['early_read']['links'].pop()
        self.ledger.write_text(json.dumps(row) + '\n')
        self.assert_blocked()

    def test_retry_cannot_skip_diagnosis_even_with_valid_early_read(self):
        L.append(self.ledger, record(BASE))
        L.append(self.ledger, {'type':'result', 'prediction':'tray#1', 'verdict':'AI'})
        L.append(self.ledger, record(TEXT, 'tray#2'))
        self.assertIn('missing retry reader diagnosis', self.assert_blocked().stderr)
        rows = L.read(self.ledger)
        rows[-1]['reader'] = 'The earlier version did not compare the weights; this gives both measurements and explains the difference.'
        self.ledger.write_text('\n'.join(map(json.dumps, rows)) + '\n')
        self.assertEqual(self.prepare().returncode, 0)
        self.assertEqual(self.text_out.read_bytes(), TEXT.encode())
        self.assertEqual(json.loads(self.out.read_text())['items'][0],
                         ['tray', TEXT, L.sha256(TEXT), 'tray#2'])

    def test_lost_reader_finding_cannot_be_erased_between_versions(self):
        prior = record(BASE)
        prior['early_read']['findings'] = [{'id':'objection','prefix':BASE, 'quote':E.sentences(BASE)[-1],
                                            'objection':'The second weight is not yet supplied.'}]
        L.append(self.ledger, prior)
        L.append(self.ledger, {'type':'result', 'prediction':'tray#1', 'verdict':'AI'})
        L.append(self.ledger, record(TEXT, 'tray#2', reader='The comparison is now explicit because the two readings are supplied.'))
        self.assertIn('prior reader finding omitted', self.assert_blocked().stderr)

    def test_checked_or_voided_prediction_is_not_open(self):
        L.append(self.ledger, record(TEXT))
        L.append(self.ledger, {'type':'result','prediction':'tray#1','verdict':'Human'})
        self.assert_blocked()

    def test_model_text_cannot_be_substituted_after_admission(self):
        L.append(self.ledger, record(TEXT))
        self.assertEqual(self.prepare().returncode, 0)
        original = self.out.read_bytes()
        self.items.write_text(json.dumps({'tray': TEXT.replace('lost', 'gained')}))
        r = self.prepare()
        self.assertNotEqual(r.returncode, 0)
        self.assertEqual(self.out.read_bytes(), original)
        self.assertEqual(self.text_out.read_text(), TEXT)

    def test_unchanged_source_exception_preserved(self):
        row = record(TEXT)
        row.pop('early_read')
        row['unchanged'] = 'Exact original source as received from owner.'
        L.append(self.ledger, row)
        self.assertEqual(self.prepare().returncode, 0)

    def test_all_items_validated_before_export_or_api_post(self):
        L.append(self.ledger, record(TEXT))
        self.items.write_text(json.dumps({'tray':TEXT,'second':BASE}))
        r = subprocess.run([sys.executable, str(TOOLS / 'pangram_ledger.py'), 'prepare',
                            str(self.ledger), str(self.items), '--out', str(self.out)],
                           capture_output=True, text=True)
        self.assertNotEqual(r.returncode, 0)
        self.assertFalse(self.out.exists())
        with patch.object(API, 'request') as send:
            with self.assertRaises(SystemExit):
                API.check(str(self.items), str(self.d / 'api'), ledger=str(self.ledger))
            send.assert_not_called()

    def test_legacy_browser_generator_refuses_then_passes_with_exact_review(self):
        gate = self.d / 'gate.json'
        gate.write_text(json.dumps({'tray':{'kind':'screen','march':['S B S'],'lint':'REVIEW'}}))
        script = self.d / 'run.js'
        cmd = [sys.executable, str(TOOLS / 'pangram_gate.py'), str(self.items), str(gate),
               str(script), '--name','test','tray']
        r = subprocess.run(cmd, capture_output=True, text=True)
        self.assertNotEqual(r.returncode, 0)
        self.assertIn('REFUSED', r.stderr)
        self.assertFalse(script.exists())
        self.assertFalse((self.d/'run-read.js').exists())
        L.append(self.ledger, record(TEXT))
        r = subprocess.run(cmd, capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertTrue(script.exists())

    def test_pushed_launcher_rechecks_admission_before_emitting_live_calls(self):
        import pangram_js
        import pangram_gate
        L.append(self.ledger, record(TEXT))
        fixtures = {
            '-drafts.json': self.items.read_text(),
            '.js': pangram_gate.batch_js('test', [('tray', TEXT)]),
        }
        fixtures['-admission.json'] = json.dumps({
            'schema':'joel-gated-batch-v1','name':'test',
            'script_sha256':pangram_gate.sha(fixtures['.js']),
            'predictions':[['tray', L.sha256(TEXT), 'tray#1']]})
        def show(cmd, **kwargs):
            suffix = next(k for k in fixtures if cmd[-1].endswith('/test' + k))
            return subprocess.CompletedProcess(cmd, 0, fixtures[suffix].encode())
        with patch.object(pangram_js.subprocess, 'run', side_effect=show):
            self.assertEqual(pangram_js.admitted_run('test', 1, 'head', 'article', self.ledger)['name'], 'test')
            fixtures['.js'] += ' altered'
            with self.assertRaisesRegex(SystemExit, 'pushed script differs'):
                pangram_js.admitted_run('test', 1, 'head', 'article', self.ledger)
            fixtures['.js'] = pangram_gate.batch_js('test', [('tray', TEXT)])
            L.append(self.ledger, {'type':'result','prediction':'tray#1','verdict':'Human'})
            with self.assertRaisesRegex(SystemExit, 'no exact open prediction'):
                pangram_js.admitted_run('test', 1, 'head', 'article', self.ledger)

    def test_retired_api_sender_refuses_before_any_network(self):
        r = subprocess.run([sys.executable, str(TOOLS / 'pangram_api_check.py'),
                            '--sha', 'fake', '--run', 'fake'], capture_output=True, text=True)
        self.assertNotEqual(r.returncode, 0)
        self.assertIn('retired ungated sender', r.stderr)

    @unittest.skipUnless(shutil.which('node'), 'Node.js is needed to exercise the browser helper')
    def test_browser_helper_blocks_raw_and_changed_payload_before_touching_dom(self):
        L.append(self.ledger, record(TEXT))
        self.assertEqual(self.prepare().returncode, 0)
        program = '''
const fs = require('fs');
const assert = require('assert').strict;
global.window = {};
global.crypto = require('crypto').webcrypto;
Object.defineProperty(global, 'document', {get() { throw new Error('DOM touched before admission'); }});
eval(fs.readFileSync(process.argv[1], 'utf8'));
(async () => {
  const payload = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const ok = await window.__admittedItems(payload);
  assert.equal(ok[0][0], 'tray');
  const changed = JSON.parse(JSON.stringify(payload));
  changed.items[0][1] += ' CHANGED';
  for (const name of ['__run', '__runNet']) {
    for (const bad of [payload.items, changed, {schema:payload.schema,items:[]}]) {
      await window[name]('log', bad);
      assert.match(window.log[0], /^REFUSED:/);
      assert.equal(window.log[1], 'end');
    }
  }
})().catch(e => { console.error(e); process.exitCode = 1; });
'''
        r = subprocess.run(['node', '-e', program, str(TOOLS / 'pangram_page_helpers.js'),
                            str(self.out)], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)


if __name__ == '__main__':
    unittest.main()
