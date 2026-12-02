# Brief: change the links in 35 live Substack posts (no text changes, no email)

Joel's answers of 2026-12-02 (OWNER-QUESTIONS.md, Q3, Q5, Q7) approve these link changes in his published posts on ibogaqueen.substack.com. Done already: post 172967203 (checked live, 2026-12-02 16:07 UTC).

## The rules (the same list for every post)

```js
window.__RULES = [['hypnoisis','https://hypnosis.u-dont-exist.com'],['inner-child','https://innerchild.u-dont-exist.com'],['siboyorgut','https://siboyogurt.u-dont-exist.com'],['detox-vax','https://detoxvax.u-dont-exist.com'],['music','https://ibogaqueen.substack.com/p/some-of-my-favorite-music'],['lithium','https://ibogaqueen.substack.com/p/5mg-lithium-orotate-reverses-alzheimers'],['cannaroot','https://ibogaqueen.substack.com/p/cannabis-roots-contain-the-real-medicine'],['amdgut','https://ibogaqueen.substack.com/p/critical-analysis-of-amd-and-their'],['alreadyperfect','https://nibbana.u-dont-exist.com'],['haledenizden','https://haledenizden.substack.com'],['ceremony-training','https://ceremonies.u-dont-exist.com'],['mindset','https://nibbana.u-dont-exist.com'],['vagalblitz','https://breathwork.u-dont-exist.com'],['zholy2o','http://zholy3o.u-dont-exist.com'],['/inner-child-self-love-hack-discovered', TARGET]];
```

TARGET is `'https://innerchild.u-dont-exist.com'` for every post except 169047070 and 170108380, where it is `null` (those two already link the inner child guide, so the dead link is taken off and its words stay).

## The posts

168509015, 168626693, 169047070, 169376713, 169431470, 169431741, 169603188, 169887405, 169928087, 169963829, 170108380, 170634283, 170809139, 170916998, 170920118, 171684063, 171725573, 172085398, 172356722, 172357028, 172425863, 172759331, 174697908, 176569317, 177114052, 177169305, 177694270, 178285281, 178803823, 179001682, 181305715, 181671197, 198110178, 201523223, 207610141

## For each post

1. In the built-in browser, open `https://ibogaqueen.substack.com/publish/post/<id>` and wait about 3 seconds.
2. Run in that tab: `for (const f of ['substack/relink.js','humanization/substack_update.js']) eval(await (await fetch('https://raw.githubusercontent.com/u-dont-existDOTcom/joel-articles/main/tools/' + f, {cache:'no-store'})).text());` then set `window.__RULES` as above (with that post's TARGET), then `await window.__relink(window.__RULES, {dry: true})`.
3. If the report has any error (for instance "the editor's text is not the published post's"), change nothing in that post: record the error and go on to the next post. If `n` is 0, record "nothing to change".
4. Otherwise run `await window.__relink(window.__RULES)`. It must report `dispatched: true` and `saved: true`. Then `await window.__updateNow({dry: true})`: go on only if `would_click` is true and no box in `boxes` is ticked. Then `await window.__updateNow()`; the page moving to the share page is the sign it went (the script is cut off; don't run it again).
5. Never tick a box, never send an email, never change any text, title or setting, never press anything else.

## Check, at the end

On any `https://ibogaqueen.substack.com` page, load relink.js the same way, set `window.__RULES` (TARGET either value: the check only looks for the old addresses) and run `await window.__relinkCheck([...all 35 ids...], window.__RULES)`. Every post you changed must show `old_left: []` and an `updated_at` from today.

## Report

A table: post id, links changed (count), `old_left` after, `updated_at`, and any post skipped with the exact error.
