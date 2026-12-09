# x1209j: the whole article in a temporary draft for his extension; the post update made ready (2026-12-09, his "yes" of 17:13 UTC)

His message: "yes", to "Do you want me to update the live post? If yes, I'll first make a temporary Substack draft and
give you its preview link so you can check the whole article with your extension. Then I'll update the post and its
'Last update' date." Article **c107a9cd** (unchanged this round).

## The temporary draft

[substack/PASTED.json](substack/PASTED.json). The same temporary draft as on 4 and 6 November (223532178, "Neuro
de-armoring, draft A (temp, delete after)"), cleared and pasted with the whole article: 10,195 words in the editor,
equal to the payload's; the secret preview link (paid view) opened and its text checked against the payload's
(134 lines, the same text, with his line break in the dynorphin paragraph read as a space, as Substack shows it). The
pictures are left out, and so is the editor's placeholder line for the video ("Double click to interact with video"),
which the 6 November record said to leave out: the first paste of this round still had it, so
[make_payload.py](substack/make_payload.py) now drops it and the draft was pasted again. The link went to him in chat
at 17:26 UTC.

Prediction ND1209-whole#1329 (Human, 0.60): every paragraph of mine reads Human High by itself, his own versions went
in on cards, and what is left is how Pangram cuts 10,000 words into windows.

## The whole-article gate, and four results given their windows' text

The ledger first refused the prediction: six windows earlier checks had read AI or Low were still in the article. Five
had been cleared by later checks of the same words, but those checks were recorded with their High windows' text left
out, so the gate couldn't see it. [whole/correct_windows.py](whole/correct_windows.py) gave the four checks that clear
them their windows' full text, from Pangram's history (each window's start and end, [whole/WINDOWS-FROM-HISTORY.json](whole/WINDOWS-FROM-HISTORY.json),
sliced from the checked text with each paragraph break as one newline, as Pangram counts them), as correction lines:

| open window | cleared by |
|---|---|
| PS-WHO, AI Low, "My friend Scott has exactly this profile ..." | X1209H-SENSE-W12, one Human High window of 123 ([c11bf66c](https://www.pangram.com/history/c11bf66c-2317-4fa8-baba-889f955e0ee0)) |
| SWEEP-X1208E-05 and HEAD-P1D-X1208K-NOW, AI High, "In brain scans of people with PTSD ..." | X1209G-BIG-COL6, one Human High window of 1018 ([094976a1](https://www.pangram.com/history/094976a1-7454-4ad3-a371-78e392a1db33)) |
| X1209G-LAG, AI Low, "The Fix: If your brain is burning less sugar ..." | the same check |
| X1209H-SOLO-Q01, AI-Assisted Low, "Tetris works, but ..." | X1209H-V1 (V1b), one Human High window of 132 ([a29f31b4](https://www.pangram.com/history/a29f31b4-61d1-4f5f-9211-5e855a5ad320)) |

X1209G-LAG-BOUND ([fb990cf8](https://www.pangram.com/history/fb990cf8-d8f2-46fa-aa8d-ab6047136b56)) got its texts too.
The sixth, a Human Low over his sprouts line ("You can get enough of that by eating about a cup of the sprouts per
day."), is his own words, and his check with them after the sulforaphane paragraph read one Human High window of 147
([c2cb0a7a](https://www.pangram.com/history/c2cb0a7a-cf3c-460f-8843-a9323b59b8ad)); the prediction names it with
--windows-ok. So the recorder doesn't leave windows without their text again,
[record_gui.py](../../fix-20261104/checks/record_gui.py) now also takes a window as its start and end and fills in its
text from the checked text the same way.

## The post update, ready and not run

His post (181671197) was last changed on 2 December by the Substack system lane: one link ("music" now goes to
https://ibogaqueen.substack.com/p/some-of-my-favorite-music); otherwise its editor holds the 28 September text (126
blocks, read from the editor). Four other posts link to this one, all to its short address, none to a section, so the
renamed headings break no link from elsewhere.

[live/make_update.py](live/make_update.py) wrote [live/UPDATE-PLAN.json](live/UPDATE-PLAN.json) (SHA-256 921072fb...):
the editor's document becomes the article block for block, 174 blocks:

- 134 paragraphs and 25 headings, each the article's, with its links (142), italics and quote marks as the draft he
  checked showed them; the paragraphs' text equals the draft's, line for line;
- the post's own six pictures and its video, each where the article has its line for it;
- the post's eight dividers, each before the heading it comes before now;
- 33 labels in bold where the post shows them in bold now ("The Problem:", "The Fix:", "Who it's for:", the week labels
  of Part 5 ...);
- the 36 links to sections of this same post in the same-post form "#§<slug>", every one landing on a heading of the
  article; one of them, "the Glutamate Shield section" in the agmatine conflict line, was "#the-glutamate-shield",
  which lands nowhere on Substack (its headings carry "§"), and now has the "§";
- the post's lists become the article's paragraphs, as the article has them;
- the title's date: "(Sept 10, 2026)" becomes "(Dec 9, 2026)", and the social title the same.

[live/update.js](live/update.js) built the transaction in the post's editor and checked it without dispatching
anything: the editor was still the document the plan was made from; all 174 blocks equal the plan's; 142 links in the
plan's order; the six pictures and the video carried over once each; 8 dividers; headings 2, 6, 12 and 5 by level.

Next: his extension's result. If it reads Human with no window below High (or only ones I can fix first), dispatch
(`__neuroDispatch()`), Update without email (`substack_update.js`, dry first), the social title's date, then read the
live post back as a reader, check that every "#§" link lands, and rebuild its section-link catalog.
