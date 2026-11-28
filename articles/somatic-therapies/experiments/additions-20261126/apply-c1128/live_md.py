#!/usr/bin/env python3
"""live_md.py - a saved fetch of the live somatic guide (LIVE-SOMATIC-POST-20261128<SUFFIX>.json, the public post API
read through his laptop) as Markdown, with the lane's converter (../live_markdown.py), so two fetches can be diffed.
  python3 articles/somatic-therapies/experiments/additions-20261126/apply-c1128/live_md.py [SUFFIX]
Writes LIVE-SOMATIC-20261128<SUFFIX>.md beside this file. SUFFIX "b" is the fetch after the SR-A2 and SR-A3 fixes went
live (19:30 UTC)."""
import importlib.util, json, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('lm', HERE.parent / 'live_markdown.py')
lm = importlib.util.module_from_spec(spec); spec.loader.exec_module(lm)
SUF = sys.argv[1] if len(sys.argv) > 1 else ''
body = json.loads((HERE / f'LIVE-SOMATIC-POST-20261128{SUF}.json').read_text(encoding='utf-8'))['post']['body_html']
md = lm.convert(body)
(HERE / f'LIVE-SOMATIC-20261128{SUF}.md').write_text(md, encoding='utf-8')
print(f'LIVE-SOMATIC-20261128{SUF}.md:', len(md.split()), 'words')
