# Collect texts for Pangram checks (data collection only)

You are working in this folder only. Write every output under `out/`. Do not call Pangram or any paid API. Do not edit anything outside this folder. Plain Python 3 standard library plus `curl` is enough; `pip install --user` a package only if you truly need one (say which in the report).

Plain text means: no HTML or XML tags, entities decoded, whitespace collapsed to single spaces, no Markdown. Keep the words, punctuation and citation markers exactly as the source has them.

## 1. The Hearthwork article and the guides it links to

a. Fetch `https://hearthwork.u-dont-exist.com/` (it redirects to a Substack post; follow redirects). Save the raw HTML as `out/hearthwork-post.html`. From the post body only (Substack puts it in the element with class `body markup` inside `available-content`; leave out the subscribe widgets, buttons, footers and comments), write `out/hearthwork-post.json`: a list, in page order, of `{"i": n, "kind": "h1|h2|h3|h4|p|li|blockquote", "text": "..."}`, one entry per block. Also write `out/hearthwork-post-links.json`: every link in the post body, `{"href": ..., "text": ...}`, in order.

b. Fetch the two guides the article links to: `https://hearthwork.tiiny.site/` and `https://coffee-hetti-13.tiiny.site/`. Save each raw HTML (`out/guide-hearthwork-tiiny.html`, `out/guide-coffee-hetti.html`) and write the same block list for each (`out/guide-hearthwork-tiiny.json`, `out/guide-coffee-hetti.json`), from the guide's main text only (no navigation, no scripts, no styles). Add the page's `<title>` and the first heading to the report. If a page needs JavaScript to show its text, or the text is inside an iframe, follow the iframe or say so in the report; don't guess the text.

c. If the live post body links to any other page on `tiiny.site`, `hearthwork.*` or a `u-dont-exist.com` subdomain other than `community.` and `innerchild.`, list it in the report (don't fetch it).

## 2. Ten paragraphs from polished research papers (pre-AI human writing)

Pick 5 different open-access research articles published 2012 to 2019 under a CC BY licence, from different fields (for example psychology, neuroscience, clinical medicine, ecology, public health), in journals known for careful editing (PLOS, eLife, BMC, Frontiers, Nature Communications, Scientific Reports and the like). Use Europe PMC: search `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=...&format=json&resultType=core` with `OPEN_ACCESS:y` and a year range, confirm the licence field says CC BY (not CC BY-NC, not "other"), then get the full text from `https://www.ebi.ac.uk/europepmc/webservices/rest/<PMCID>/fullTextXML`.

From each article take 2 paragraphs, one from the Introduction and one from the Discussion, each a single `<p>` of 100 to 200 words of running prose (not a figure legend, list, table or methods step). Write `out/research-paragraphs.json`: a list of `{"id": "R01"..."R10", "text": ..., "words": n, "doi": ..., "pmcid": ..., "year": ..., "journal": ..., "title": ..., "section": "Introduction|Discussion", "license": ..., "url": "https://europepmc.org/article/PMC/<PMCID>"}`.

## 3. Twenty paragraphs from Stack Exchange answers (pre-AI human writing, explanatory register)

From these five sites, 4 paragraphs each: `buddhism`, `parenting`, `health`, `psychology` (Psychology & Neuroscience), `interpersonal`. Use the public API (`https://api.stackexchange.com/2.3/answers?site=SITE&sort=votes&order=desc&todate=1609459200&filter=withbody&pagesize=50`; no key is needed at this volume; respect `backoff` if the response has it). Take answers created before 2021-01-01 with a score of 5 or more, one paragraph per answer, from 20 different answers by at least 15 different authors. A paragraph is one `<p>` of 60 to 200 words of the answerer's own prose: skip quotes (`<blockquote>`), code, lists, paragraphs that are mostly links, and paragraphs that only make sense with the one before them (no opening "This", "That", "It", "So", "Also" pointing back).

Write `out/se-paragraphs.json`: a list of `{"id": "S01"..."S20", "text": ..., "words": n, "site": ..., "answer_id": ..., "link": "https://SITE.stackexchange.com/a/ANSWER_ID", "author": display name, "created": ISO date, "score": n, "license": "CC BY-SA 4.0" (answers from 2018-05-02 on) or "CC BY-SA 3.0" (earlier)}`.

## 4. Report

Write `out/REPORT.md`: what you fetched, counts and total words per output, anything you couldn't get and why, and the SHA-256 of each output file. Then reply with one line of counts.
