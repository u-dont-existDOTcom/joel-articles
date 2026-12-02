# Questions for Joel: the Substack system lane

The lane's design is [the handoff](https://github.com/u-dont-existDOTcom/joel-articles/blob/main/docs/proposals/2026-11-20-substack-system-HANDOFF.md). What the first look at all 102 posts found is on [the link findings page](LINK-FINDINGS.md) and [the inventory](INVENTORY.md).

## Open

**Q6. Five short addresses I can't place (they open nothing now).** You chose to type them, and nothing came through, so here they are again. For each, the address it should be changed to in the post, or "drop the link" (the words stay):

| Address | Link text | Post |
|---|---|---|
| innersignal.u-dont-exist.com | "Inner Signal app" | [the Self-Hypnosis guide](https://ibogaqueen.substack.com/p/guide-to-self-hypnosis-and-app-including) |
| maps.u-dont-exist.com | "I don’t endorse MAPS as an organization" | [the bad trips guide](https://ibogaqueen.substack.com/p/shadow-work-and-tripsitting-yourself) |
| mbsdt.u-dont-exist.com | "full guide here" | [Beyond the Standard of Care for Cancer & Adenomas](https://ibogaqueen.substack.com/p/beyond-the-standard-of-care-for-cancer) |
| orphanage.u-dont-exist.com | "orphanage" | [ZHoly3O](https://ibogaqueen.substack.com/p/here-is-why-everyone-should-use-zeocharge) |
| entheos-signal.u-dont-exist.com | "link" / "Entheos-USA Signal group" | [Harmalas & Aya Teacher Plants compared](https://ibogaqueen.substack.com/p/harmalas-and-aya-teacher-plants-compared), [Chrunga](https://ibogaqueen.substack.com/p/chrunga-the-most-perfect-loving-vapable) |

My guess where I have one: innersignal could go to the app's own page, if it has one, or to the guide's app section; for the rest I have none.

**Q8. One post needs a section before Substack lets it update.** [Holy Water much more powerful when ozonated!](https://ibogaqueen.substack.com/p/holy-water-much-more-powerful-when) has no section, and Substack now refuses Update without one ("Please choose a section"). Its one change is zholy2o to zholy3o; zholy2o still opens the same post, so nothing is broken. My pick: Physical Health, where your other holy water and ZHoly3O posts sit; or leave it as it is.

**Q9. One post has an unpublished edit in its editor.** [Beyond the Standard of Care for Cancer & Adenomas](https://ibogaqueen.substack.com/p/beyond-the-standard-of-care-for-cancer): its draft says "I publish this article today (Dec. 9, 2025)" where the live post says "I post this article today". Pressing Update would publish that edit too, so I left the post alone (its mindset and vagalblitz links still work). Was that edit yours, and should it go live with the link changes? My pick: yes, if you made it.

## Answered

**Q1. Where the movable copy lives** (2026-12-02, first round): a new private GitHub repository. Made the same turn: [substack-archive](https://github.com/u-dont-existDOTcom/substack-archive) (private, since 38 posts are paid-only). The subscriber list goes on your VPS, never in a repository.

**Q2. Substack's export** (first round): I run it in the built-in browser. Started at 15:31 UTC (Settings, then "New export", without email stats); Substack emails you when it is ready, and I then download it and put the posts (not the subscriber list) in the archive.

**Q3. The dead short addresses** (first round, then the second): first "Add redirects at Porkbun", then, when I asked to OK the 11 targets: "no don't add any of them, just change the links to the right urls they are already there". Also: "porkbun had a limit of 100 subdomains and make sure not to use wildcard forwarding" (83 of the 100 are used). So the links in the posts are changed to addresses that already work; no new subdomain, no wildcard forwarding.

**Q4. Which posts are built on another** (first round): Iboga Guidance 2 and 3 on part 1; the gut guide and the smaller gut posts, each way; the Haoma protocol on ZHoly3O and the Loveyhuasca posts; and in your words: "inner child guide is core of hypnosis and heathwrok guides, hearthwrok is also inner child guide, somatic therapy guide is in inner child and hhypnosis and should be mentione d in hearthwork, my meditation posts are included in nibbana post, i have some from sleep post that's referenced in detox.u-dont-exist.com guide, forget what else". All of it is in [BUILT-ON.json](https://github.com/u-dont-existDOTcom/joel-articles/blob/main/articles/BUILT-ON.json) now; which Loveyhuasca and meditation posts, and which sections, a fresh reader pairs next.

**Q5. The post that no longer exists** (second round): "yeah i guess that post was deleted so just have them go to inner child guide if that's not already mentione dotherwise just delete the line mentioning it". In 8 of the 10 posts the link goes to the inner child guide. In the other 2 the post already links the guide, and the dead link sits on words that carry a step of their own (the sleep guide's "Love and talk your inner child", and the Haoma protocol's "bouncing your feet on your butt to send love to your inner child"), so I took off only the link and kept the words. Say if you meant the whole line to go there.

**Q7. One short address per post** (second round): nibbana, breathwork and zholy3o, "but make sure the other links are updated to those in the posts". So mindset becomes nibbana, vagalblitz becomes breathwork and zholy2o becomes zholy3o in every post that has them.
