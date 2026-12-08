"""R-title-length-marker (lesson bad-trips-2026-12-08g): the marking page's "Your version" box says whether a heading he
types fits the contents sidebar. His heading "Help by Anchoring, Not Guruing" went in from a box that could not tell him.
The measuring is done in the browser; this guards that the template still carries it and that its widths are the ones
toc_sidebar.py uses."""
import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
TEMPLATE = (ROOT / 'tools' / 'humanization' / 'suggestion_review_template.html').read_text(encoding='utf-8')
SIDEBAR = (ROOT / 'tools' / 'humanization' / 'toc_sidebar.py').read_text(encoding='utf-8')


class TitleLengthMarker(unittest.TestCase):
    def test_template_measures_headings_in_the_box(self):
        for needle in ('function tocFit(', 'function tocWidth(', 'TOC_ROOM', 'toc-fit'):
            self.assertIn(needle, TEMPLATE)

    def test_room_per_level_matches_the_sidebar_tool(self):
        m = re.search(r'TOC_ROOM\s*=\s*\{([^}]*)\}', TEMPLATE)
        self.assertIsNotNone(m)
        room = {int(k): int(v) for k, v in re.findall(r'(\d)\s*:\s*(\d+)', m.group(1))}
        self.assertEqual(room, {1: 217, 2: 205, 3: 193, 4: 181})
        for px in room.values():
            self.assertIn(str(px), SIDEBAR)

    def test_the_box_says_fits_or_cut(self):
        self.assertIn('fits the contents sidebar', TEMPLATE)
        self.assertIn('would cut this heading off', TEMPLATE)


if __name__ == '__main__':
    unittest.main()
