# The Substack system lane: state and handoff

Started 2026-12-02 from [the handoff](https://github.com/u-dont-existDOTcom/joel-articles/blob/main/docs/proposals/2026-11-20-substack-system-HANDOFF.md) (Joel: "Read ... and start the Substack system lane from it"). Branch `claude/substack-system-20261202`. This folder is the lane's home: this page, [the questions page](OWNER-QUESTIONS.md), [the promises](PROMISES.md), [the inventory](INVENTORY.md), [the link findings](LINK-FINDINGS.md) and the data they are built from (`data/`, built by `tools/substack/inventory.py`). It sits in `work/` because the validator checks only registered articles' folders, and the lane's registries (THINGS, the posts list) move to `articles/` as reserved files once the check that reads them exists.

## Resume in one line

Read this page and [the questions page](OWNER-QUESTIONS.md), merge main, then do the first open promise in [PROMISES.md](PROMISES.md).

## What is done

- **Inventory (handoff step 2).** All 102 posts on ibogaqueen.substack.com, read 2026-12-02 from the archive API (`/api/v1/archive?limit=12&cursor=...`; the old offset form now answers 400) in his signed-in built-in browser, which also gives the paid posts' bodies. Substack refuses this workspace and GitHub's servers, so data comes in through that browser. All 83 short addresses on u-dont-exist.com opened in that browser: 54 open one of his posts, 13 something else (Notes, Gemini Gems, Google Docs, a video, outside pages, ibogaqueen.com), 16 had no DNS record.
- **Findings** ([LINK-FINDINGS.md](LINK-FINDINGS.md)): the 16 dead short addresses in 17 posts; a deleted post linked from 10 posts; three posts with two short addresses each.
- **His answers** (first and second rounds, [OWNER-QUESTIONS.md](OWNER-QUESTIONS.md)): private repository for the copy (made: [substack-archive](https://github.com/u-dont-existDOTcom/substack-archive)); I run Substack's export (started 15:31 UTC); dead links are fixed in the posts, never by new Porkbun subdomains (limit 100, 83 used; never wildcard forwarding); nibbana, breathwork, zholy3o are the one address per post and the others are changed in the posts; BUILT-ON extended with everything he named.
- **BUILT-ON.json** has his new edges (iboga series, gut guide and gut posts, Haoma protocol, somatic guide in the inner child guide and to be mentioned in Hearthwork, meditation posts in the Nibbana guide, sleep guide in the detox guide). Unregistered posts are named `post-<id>`; its test now allows an unregistered source.
- **The movable copy** (handoff step 3): Joel uploaded Substack's export of 15:31 UTC himself (he declined giving this session his Downloads folder). [substack-archive](https://github.com/u-dont-existDOTcom/substack-archive) (private) now has the 102 published posts and 7 real drafts (the lanes' temp drafts left out), `posts.csv`, and every picture (364) and embed (237) listed per post by `tools/substack/archive_manifest.py`. The subscriber list was in the zip: it went nowhere and was deleted from the workspace; it belongs on his VPS.
- **Links changed on the live posts** ([RELINK-LOG.md](RELINK-LOG.md)): done. After his answers to Q6, Q8 and Q9, all 102 live posts read back with none of the old or dead addresses; the orphanage and Signal group references are cut (ZHoly3O, Harmalas, Chrunga); the Holy Water post is in Psychedelics. Substack now requires a section before it updates a post. [Issue 616](https://github.com/u-dont-existDOTcom/joel-articles/issues/616) asks the bad trips, gut, neuro de-armoring and inner child lanes to carry the same changes into their masters.
- **Tools**: `tools/substack/inventory.py` (the pages, computed; `check` for drift; tests in `tests/test_substack_inventory.py`) and `tools/substack/relink.js` (changes where links in a published post point without touching its text, guarded like `same_post_links.js`; Update with `tools/humanization/substack_update.js`, no email).

## Where things are on Substack

- The export: Settings, then Import / Export, "New export" (2026-12-02: created 15:31:21, finished 15:31:53 UTC; `/api/v1/publication_export` lists them, and each has a `/file` address). It includes the subscriber list.
- A post's editor: `https://ibogaqueen.substack.com/publish/post/<id>`. The scripts load in it from the repository: `eval(await (await fetch('https://raw.githubusercontent.com/u-dont-existDOTcom/joel-articles/main/tools/substack/relink.js')).text())` works there (checked 2026-12-02).

## Rules this lane keeps (beyond the handoff's)

- No new short address on Porkbun without his word: the account allows 100 subdomains and 83 are in use; never wildcard forwarding (Joel, 2026-12-02).
- A link change on a live post is an href change only: the text guard in `relink.js` refuses when the draft differs from the published text; Update never emails (`substack_update.js`). The live post is read back afterwards.
- The masters of registered articles carry the same link changes, so a lane that pushes its master doesn't bring a dead link back.
