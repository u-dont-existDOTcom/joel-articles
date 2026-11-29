#!/usr/bin/env python3
"""live_md.py - the Self-Hypnosis guide as it is live (LIVE-HYPNOSIS-POST-20261128.json, fetched 2026-11-28 through his
laptop) as Markdown for the marking page: the somatic lane's converter
(articles/somatic-therapies/experiments/additions-20261126/live_markdown.py), with each top-level quote box opened so the
picture inside it is kept as an IMAGE note in its place instead of being left out.
  python3 articles/inner-signal/experiments/carry-c1128/live_md.py [SUFFIX]
Writes LIVE-HYPNOSIS-20261128<SUFFIX>.md beside this file, from LIVE-HYPNOSIS-POST-20261128<SUFFIX>.json (SUFFIX "b" is
the fetch after SH1 went live, 19:33 UTC). An argument that starts with a date (20261129) names the fetch by itself:
LIVE-HYPNOSIS-POST-20261129.json -> LIVE-HYPNOSIS-20261129.md (the fetch after SH2 and SH3 went live, 2026-11-29 03:01 UTC)."""
import importlib.util, json, pathlib, sys
from bs4 import BeautifulSoup
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[3]
spec = importlib.util.spec_from_file_location('lm', ROOT / 'articles/somatic-therapies/experiments/additions-20261126/live_markdown.py')
lm = importlib.util.module_from_spec(spec); spec.loader.exec_module(lm)
SUF = sys.argv[1] if len(sys.argv) > 1 else ''
TAG = SUF if SUF[:4].isdigit() else '20261128' + SUF
body = json.loads((HERE / f'LIVE-HYPNOSIS-POST-{TAG}.json').read_text(encoding='utf-8'))['post']['body_html']
soup = BeautifulSoup(body, 'html.parser')
opened = 0
for bq in [t for t in soup.children if getattr(t, 'name', None) == 'blockquote']:
    bq.unwrap(); opened += 1
md = lm.convert(str(soup))
(HERE / f'LIVE-HYPNOSIS-{TAG}.md').write_text(md, encoding='utf-8')
print(opened, 'quote boxes opened;', md.count('<!-- IMAGE'), 'pictures,', md.count('<!-- EMBED'), 'embeds,', len(md.split()), 'words')
