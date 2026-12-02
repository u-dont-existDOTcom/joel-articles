"""Tests for tools/substack/archive_manifest.py: the pictures and embeds listed for the movable copy."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools' / 'substack'))

import archive_manifest as M  # noqa: E402

HTML = ('<p>Hi <a href="https://innerchild.u-dont-exist.com">guide</a></p>'
        '<img src="https://substackcdn.com/image/fetch/w_1456,c_limit/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fabc.png">'
        '<div class="youtube-wrap" data-attrs=\'{"videoId":"Nar2-nvomAk"}\'></div>'
        '<div class="instagram" data-attrs=\'{"instagram_id":"XYZ"}\'></div>')


class ManifestTest(unittest.TestCase):
    def test_pictures_and_embeds(self):
        d = Path(tempfile.mkdtemp())
        (d / 'posts').mkdir()
        (d / 'posts' / '1.a-post.html').write_text(HTML, encoding='utf-8')
        (d / 'posts.csv').write_text('post_id,post_date,is_published,title,audience\n1.a-post,2026-01-02T00:00:00Z,true,A Post,everyone\n', encoding='utf-8')
        self.assertEqual(M.main([str(d / 'posts'), str(d / 'posts.csv'), str(d)]), 0)
        items = json.loads((d / 'MANIFEST.json').read_text(encoding='utf-8'))
        self.assertEqual(items[0]['images'], ['https://substack-post-media.s3.amazonaws.com/public/images/abc.png'])
        self.assertIn(['youtube', 'https://www.youtube.com/watch?v=Nar2-nvomAk'], items[0]['embeds'])
        self.assertIn(['instagram', 'https://www.instagram.com/p/XYZ/'], items[0]['embeds'])
        self.assertEqual(items[0]['links'], 1)
        self.assertIn('1 posts (1 published, 0 drafts); 1 pictures and 2 embeds', (d / 'MANIFEST.md').read_text(encoding='utf-8'))


if __name__ == '__main__':
    unittest.main()
