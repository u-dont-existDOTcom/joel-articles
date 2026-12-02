"""Tests for tools/substack/inventory.py, the Substack system lane's inventory of posts and links."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools' / 'substack'))

import inventory  # noqa: E402

POSTS = ('id\tdate\tslug\ttype\taudience\tsection\twords\ttitle\n'
         '2\t2026-02-01\tguide\tnewsletter\teveryone\tHealth\t5000\tThe Guide\n'
         '1\t2026-01-01\tshort\tpodcast\tonly_paid\tHealth\t100\tA Short One\n')


def _folder(short, links='1: 2\n'):
    d = Path(tempfile.mkdtemp())
    (d / 'data').mkdir()
    (d / 'data' / 'posts-20260101.tsv').write_text(POSTS, encoding='utf-8')
    (d / 'data' / 'short-addresses-20260101.json').write_text(json.dumps(short), encoding='utf-8')
    (d / 'data' / 'cross-links-20260101.txt').write_text('# test\n' + links, encoding='utf-8')
    return d


GOOD = {'dns': 'Porkbun', 'addresses': {
    'guide': {'post': 2, 'posts': 1}, 'guidetoo': {'post': 2, 'posts': 3},
    'gone': {'dead': True, 'posts': 1, 'texts': ['here']},
    'plain': {'post': 1, 'posts': 1, 'http_only': True}},
    'dead_in_posts': {'gone': [1]}}


class InventoryTest(unittest.TestCase):
    def test_build_then_check_agree(self):
        d = _folder(GOOD)
        self.assertEqual(inventory.main(['build', '--dir', str(d), '--date', '20260101']), 0)
        self.assertEqual(inventory.main(['check', '--dir', str(d), '--date', '20260101']), 0)
        inv = (d / 'INVENTORY.md').read_text(encoding='utf-8')
        self.assertIn('2 posts (1 long posts', inv)
        self.assertIn('[The Guide](https://ibogaqueen.substack.com/p/guide)', inv)
        findings = (d / 'LINK-FINDINGS.md').read_text(encoding='utf-8')
        self.assertIn('gone.u-dont-exist.com', findings)
        self.assertIn('(1 addresses, in 1 posts)', findings)
        self.assertIn('[guide](https://guide.u-dont-exist.com) (1), [guidetoo](https://guidetoo.u-dont-exist.com) (3)', findings)
        self.assertIn('[plain](http://plain.u-dont-exist.com)', findings)

    def test_check_fails_when_a_page_is_stale(self):
        d = _folder(GOOD)
        inventory.main(['build', '--dir', str(d), '--date', '20260101'])
        (d / 'INVENTORY.md').write_text('edited by hand', encoding='utf-8')
        self.assertEqual(inventory.main(['check', '--dir', str(d), '--date', '20260101']), 1)

    def test_unknown_post_is_a_problem(self):
        bad = json.loads(json.dumps(GOOD))
        bad['addresses']['ghost'] = {'post': 99, 'posts': 1}
        d = _folder(bad, links='1: 2,77\n')
        posts, short, links = inventory.load(d, '20260101')
        found = inventory.problems(posts, short, links)
        self.assertTrue(any('ghost' in f for f in found))
        self.assertTrue(any('77' in f for f in found))
        self.assertEqual(inventory.main(['build', '--dir', str(d), '--date', '20260101']), 1)


if __name__ == '__main__':
    unittest.main()
