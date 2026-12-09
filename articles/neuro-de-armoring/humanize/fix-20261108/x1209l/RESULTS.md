# x1209l: real keto if the salts don't help; the two ketone tables; the post updated again (2026-12-09, his message of 19:25 UTC)

His message ([word for word](https://github.com/u-dont-existDOTcom/joel-articles/blob/main/articles/neuro-de-armoring/humanize/fix-20261108/joel-20261209-1925-message.txt)),
answering the question on the two ketone tables: keto, for everyone he knows, means clearer thinking ("but in a less
generous way. you start calling people out on their bs on keto"); research shows keto can heal various conditions in
body and brain, though effect sizes differ and studies often lack enough electrolytes and fat; keto energy is "way more
stable than the carb energy"; the BHB salts he goes by the Amazon reviews, since they do nothing for him; and "i'd
recommend people try real keto if they don't get much immediate benefit from BHB salts btw so need to fix that in the
article also if it doesn't say that". It didn't.

## His recommendation in Strategy A

| key | what | result | link |
|---|---|---|---|
| L1 | the recommendation joined to the Amazon sentence, by itself | Human High, one window of 131 | [155261d0](https://www.pangram.com/history/155261d0-d1cf-4d07-9194-052a7b8fb487) |
| L2 | the same in its section (Fixing ATP Signaling) | AI 14%: Strategy A's first two sentences AI Low and Medium, the new one Medium, Strategy B's first Low | [3a824066](https://www.pangram.com/history/3a824066-c941-4bbd-8d35-83a145b06f2f) |
| L3 | the section as it stood (baseline) | the same weak windows were there before: Human Low, AI Low, Human Low | [16499854](https://www.pangram.com/history/16499854-b521-485c-97d1-0eae1e0e407d) |
| L4 | V2, the recommendation as its own sentence ("I'd still try") | the new sentence Medium; the old windows as before | [c64455a9](https://www.pangram.com/history/c64455a9-c50b-4907-a24f-dfe7b8c179e2) |
| L5-L7 | V3, the reader's situation first in both strategies | section worse (AI High on Strategy A's crisis sentence); A alone High, B alone two Medium | [ac919449](https://www.pangram.com/history/ac919449-9037-4ed0-8f09-1c42b7d7433f), [701e0c54](https://www.pangram.com/history/701e0c54-4ccc-4d48-bf1d-3338e91bf51d), [0a233a3e](https://www.pangram.com/history/0a233a3e-5f64-443c-9509-b756639e7c95) |
| L8-L10 | V4, the why given with each instruction | **section one High window of 474**; **A alone one High window of 180**; B alone Low and Medium on its unchanged middle and end | [23d2a98e](https://www.pangram.com/history/23d2a98e-234e-40b5-8839-f5366ce45e54), [5d5d35b4](https://www.pangram.com/history/5d5d35b4-b94c-49d6-86c9-9415bca427ed), [93c56dcd](https://www.pangram.com/history/93c56dcd-92f9-4711-b02f-d2aefcc089d8) |
| L11-L12 | B V5 (its protein sentence and last line reworked) | B alone worse (AI 48%); section High | [d6b8af7f](https://www.pangram.com/history/d6b8af7f-98c5-49e8-9605-1cebcc20571a), [908afa56](https://www.pangram.com/history/908afa56-fd5a-49a2-85e5-91b78bd8ed29) |
| L13 | A V4 with Strategy B as it stands, in the section | **one High window of 464** | [36ca840b](https://www.pangram.com/history/36ca840b-adef-4849-8e46-0a285dfd702b) |
| L14 | Strategy B as it stands, by itself | **one High window of 148** | [eb7e975a](https://www.pangram.com/history/eb7e975a-650e-465d-aaab-248a3183a252) |

**In** (apply_x1209l.py, through the apply gate; 880f0b08 -> 1db56869): Strategy A V4. It says why the salts in a crisis
(you can't wait the few days a keto diet takes to get your liver making ketones), and why his recommendation (the
ketones from one drink of the salts are gone from your blood within 3-4 hours, [Stubbs, et al,
2017](https://pmc.ncbi.nlm.nih.gov/articles/PMC5670148/), while a keto diet keeps them up all day), then: "so if you
don't notice much from the salts right away, I'd still try the real keto diet (Strategy B, below) before giving up on
ketones." Strategy B stays as it was. Compare read read-1209ap: no finding.

What the checks taught: a section check can read weak windows that his whole check reads High (L3), and they were
older than this round; the fix that held was his way of giving the why with the instruction (V4), not reordering it
(V3). Strategy B by itself read High only unchanged: each rework of its middle read worse alone.

## The two ketone tables

His views went into what stays: keto's clearer thinking, stable energy and healing claims hold for him, and the BHB
claims go by the reviews. ChatGPT (his account) changed only what the article now says otherwise, each checked word
for word against the original ([UPLOADED.json](UPLOADED.json)):

- **BHB salts** ([new file](pictures/neuro-bhb-table-x1209l.png), [chat](https://chatgpt.com/c/6b19b1f6-f648-83e9-b13b-db4951eed6b5)):
  a new last row, "Response": "Mixed Reviews. Many Amazon reviewers say their thinking gets clearer." / "Not for
  Everyone. If the salts don't do much for you right away, try the real keto diet (Strategy B) instead." The first
  version lost the bold "not"; the second brought back the stray link icon of the original; the third is clean.
- **Keto diet** ([new file](pictures/neuro-keto-table-x1209l.png), [chat](https://chatgpt.com/c/6b19b214-0b3c-83e9-ba50-8467ee7352b2)):
  autophagy as the article defines it ("turns up the recycling of your cells' worn-out proteins", not "senescent
  (zombie) cells"), and the keto flu: "Requires plenty of electrolytes (Sodium/Potassium) and fat to prevent crashing;
  see my Keto Adaptation Guide." (it said "the massive electrolyte protocol ... discussed earlier", which comes later
  now, and his point on electrolytes and fat).

His observation that keto thinking is "less generous" (calling people out on their BS) isn't in the article or the
tables; asked whether it belongs there.

## The post, updated again (no email)

The same route as x1209k: update.js with [UPDATE-PLAN.json](UPDATE-PLAN.json) (175 blocks, base: the editor as x1209k
left it, doc SHA-256 f8b825b4), the two tables swapped in their own picture blocks, Update at 20:15:36 UTC (one box,
"Schedule time to publish", unticked). Read back on the public page: exactly the plan's text (135 lines, 59,246
characters), the Stubbs link in, all 36 section links land, the six pictures in order. The date stays "(Dec 9, 2026)".
The pictures came from jsDelivr this time: raw.githubusercontent.com failed to fetch them in the browser pane.
