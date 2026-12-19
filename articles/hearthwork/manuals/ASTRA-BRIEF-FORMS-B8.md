# Hearthwork forms, round B8 (for GPT 6.3 Astra)

B7 checked: **G613e still reads AI High** · [Pangram](https://www.pangram.com/history/6d11b03d-cd1e-4170-9962-336175cbd01b). This time the AI windows include plain prose with no blanks in it: "The coordinator may give you a quick call to talk over whether the class is right for you before either of you decides. Could you leave your name and the best way to get in touch with you?" (AI High) and "If you're taking part remotely, please confirm where you are at the start of each session..." (AI High).

What has passed and what hasn't, for this unit:

| Round | Wording | Result |
|---|---|---|
| B4 | emergency contact alone, heading "Someone You'd Want Called": "Who would you want called if there were a genuine emergency?" then the three blanks, then the permission question | Human High |
| B4 | the three contact fields as bare lines at the end of G613 | AI |
| B5 | contact fields moved into G613e as bare lines | AI High |
| B6 | "Could you give the coordinator your name, the best way to reach you and the city or region...?" | AI High |
| B7 | each field with its July reason, as polite requests ("Could you leave...", "please confirm...") | AI High |

The one that passed asks the person a direct question about their own life; the ones that failed are requests made of them ("Could you give", "Could you leave", "please confirm") or bare labels.

**This round, two versions of G613e at once, so the next check tells us which way works:**

- **Version B** (`<!-- G613e -->` in `Hearthwork-Forms-B8-B.md`): B4's emergency-contact unit word for word, its heading included, then the three contact fields after it, asked with direct questions about the person (the way "Who would you want called...?" asks), not as requests.
- **Version C** (`<!-- G613e -->` in `Hearthwork-Forms-B8-C.md`): your own best wording on the same finding, in whatever order you think reads most like a coordinator talking to someone.

Both keep all six blanks, the yes-or-no permission, and only reasons the July manual gives. Base: `articles/hearthwork/checks/restore/CANDIDATE.md` on main. No Pangram on your side.

**Reply:** both files and a short review, on a new branch `astra/hearthwork-manuals-forms-b8` from main, not merged, with the commit link and every SHA-256.
