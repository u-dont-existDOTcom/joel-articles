# Link changes on the live posts, 2026-12-02

What [the brief](RELINK-BRIEF.md) asked, and what the live posts show afterwards. Each change was an href only, made with [tools/substack/relink.js](https://github.com/u-dont-existDOTcom/joel-articles/blob/main/tools/substack/relink.js) (it refuses when the editor's text differs from the published text) and Update without email ([tools/humanization/substack_update.js](https://github.com/u-dont-existDOTcom/joel-articles/blob/main/tools/humanization/substack_update.js)). The read-back is `__relinkCheck` on `/api/v1/posts/by-id/<id>` for all 36 posts, after the last update.

**34 of 36 posts carry none of the old addresses now.** 172967203 by the lane itself (16:07 UTC); 23 by a Sonnet helper (16:09 to 16:23 UTC); 10 by the lane after the helper stopped at the Update dialog (below).

| Post | Still has | Why |
|---|---|---|
| [Holy Water much more powerful when ozonated!](https://ibogaqueen.substack.com/p/holy-water-much-more-powerful-when) (174697908) | zholy2o (works; opens the same post as zholy3o) | Substack refuses Update: "Please choose a section." The post has none. The new link waits in its draft. Questions page, Q8. |
| [Beyond the Standard of Care for Cancer & Adenomas](https://ibogaqueen.substack.com/p/beyond-the-standard-of-care-for-cancer) (177694270) | mindset, vagalblitz (both work) | Its draft holds an unpublished text edit ("I publish this article today" for "I post this article today"); Update would publish it. Untouched. Questions page, Q9. |

## The Update dialog's setting boxes

On 10 posts the Update dialog came up with a box already ticked: "Enable free subscribers to redeem their single-use unlock on this post" or "Add audio to podcast RSS feed". The helper's guard stopped there, as it was written to stop at any ticked box. Those boxes show a setting the post already has, and unticking them would change the post (take its audio out of the podcast feed, for one), so `substack_update.js` now leaves those two as they are and still stops at any other ticked box (email, the app, scheduling). The 10 were then updated: 169047070, 169603188, 169963829, 170108380, 172759331, 176569317, 177114052, 178803823, 198110178, 207610141.

## The deleted post's link

In 8 posts it now opens the inner child guide (innerchild.u-dont-exist.com). In 169047070 (the Haoma protocol) and 170108380 (the sleep guide), which already link the guide, the link was taken off and its words kept (questions page, Q5).

## Delegation record

- Sonnet helper (general-purpose agent, model sonnet): the 35 posts of the brief; check: the read-back above; outcome: 24 updated (one of them, 174697908, did not go live), 10 stopped at the dialog guard, 1 stopped at the text guard. The lane finished the 10 and found why 174697908 didn't go live.

## Second round: his answers to Q6, Q8 and Q9 (2026-12-02, after 17:36 UTC)

| Post | Change |
|---|---|
| [Inner Signal Guide to Self-Hypnosis](https://ibogaqueen.substack.com/p/guide-to-self-hypnosis-and-app-including) (202810155) | "Inner Signal app": innersignal.u-dont-exist.com to https://innerself.love |
| [Trip-Sitting (the bad trips guide)](https://ibogaqueen.substack.com/p/shadow-work-and-tripsitting-yourself) (170920118) | "I don't endorse MAPS as an organization": maps.u-dont-exist.com to https://youtu.be/T1cEBLxTius |
| [Beyond the Standard of Care for Cancer & Adenomas](https://ibogaqueen.substack.com/p/beyond-the-standard-of-care-for-cancer) (177694270) | mbsdt to his Google Doc, mindset to nibbana, vagalblitz to breathwork; his draft edit went live with them, as he said (Q9): "I publish this article today" and "co-" |
| [ZHoly3O](https://ibogaqueen.substack.com/p/here-is-why-everyone-should-use-zeocharge) (169963829) | Cut " at a Kenyan orphanage" (the orphanage was scamming). The sentence now reads: "I also gave Holy Water to a crying baby and a kid having a fit, and they both chilled out immediately, although..." |
| [Harmalas & Aya Teacher Plants compared](https://ibogaqueen.substack.com/p/harmalas-and-aya-teacher-plants-compared) (172075248) | Cut its last section, which was only the Signal group: the divider, the heading "Additional Discussion" and "Paid subscribers get access to my discussion group ... Here's the link to my entheos reviews Signal group." |
| [Chrunga](https://ibogaqueen.substack.com/p/chrunga-the-most-perfect-loving-vapable) (172671406) | Cut the heading "Delve Deeper into Chrunga as a Paid Subscriber", "Details below for paid subscribers only:" and the Signal group paragraph, which was everything behind the paywall. The paywall stays where it was, so free readers see what they saw before. |
| [Holy Water much more powerful when ozonated!](https://ibogaqueen.substack.com/p/holy-water-much-more-powerful-when) (174697908) | Put in the Psychedelics section (Q8), which Substack needed before it would update; zholy2o to zholy3o went live with it |

Read back on the live site after the last update: of the 102 posts, none has any of the 19 old or dead short addresses or the deleted post's link; the three posts have no "orphanage", "Signal group" or "Entheos" left; the Holy Water post is in Psychedelics; the cancer post has his edit.

The cuts were made with `__cut` in [relink.js](https://github.com/u-dont-existDOTcom/joel-articles/blob/main/tools/substack/relink.js) (exactly-once matches, published-text guard) or the same steps inline where a divider or the paywall had to be kept or taken along, each after reading the post's last blocks.
