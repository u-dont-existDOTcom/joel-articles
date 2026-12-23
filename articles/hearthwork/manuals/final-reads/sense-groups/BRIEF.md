# Brief: read one part of an article, word by word, for words that are wrong

You are reading one part of an article by Joel, a Substack writer. AI tools drafted and rewrote parts of his articles
before he edited them. In one of them he found this sentence:

> Tag questions, like "isn't it?" or "doesn't it?", can soften a sentence, but they get **oily** very quickly, so go easy
> on them.

He meant "they get **old** very quickly". "Oily" is a real word and the sentence is grammatical, so it got past every
check: the spell checks, the AI-text detector, the checks of whose words a sentence is. Only a reader who asks of each
word "is this the word meant?" catches it. Errors like that are what you are here to find. They are easy to read past:
the eye fills in the word that should be there. So read every word.

## The method (do it for every paragraph)

1. Read the paragraph one sentence at a time.
2. In each sentence, look at each content word (nouns, verbs, adjectives, adverbs) and ask: **is this the word a
   careful writer meant here, or a real word standing where a different one belongs?** Say the sentence to yourself with
   the word you'd expect; if the meaning changes, look hard at the word that's there.
3. Then ask of the whole sentence: can I say plainly what it means? Is anything missing, doubled, or garbled? Does it
   contradict the sentence before it?

## What counts

- **A wrong word**: a real word where another belongs ("oily" for "old"; "deceptive" where "receptive" is meant;
  "illicit" for "elicit"). These matter most.
- **A phrase that doesn't mean anything** when you ask what it says; a metaphor that doesn't work.
- **A broken sentence**: missing or doubled words, grammar that changes halfway, a pronoun with nothing to point at. A
  doubled word isn't only two in a row: it is also the same word, or two words doing one job, used twice in a sentence
  where the writer meant it once ("the example couple I really liked as an example", "can also be ... too"), and a
  comparison missing its "than" ("even better simply suppressing it").
- **A slip**: a typo, a wrong number or name, a stray mark, an unclosed bracket or quote, a word in the wrong language.
- **A contradiction** with the sentence before it or with the section.

## What is not wrong (this article's style; leave it alone)

# Hearthwork: what is not wrong here

The voice is Joel's: first person, conversational, often blunt or irreverent in argument and plainer in the personal
stretches. Casual grammar ("gonna" isn't used, but "kind of", "anyway", "a lot" are), rhetorical questions, asides in
brackets and the odd exclamation are his. Strong words ("damn", "the hell") are his. Don't report voice or style.

His coinages and terms, which are not errors:

- Hearthwork: his peer-counseling method, the subject of the article
- clienting: his word for turning a friend into your therapist without asking
- pl/ork: his coinage (play + work) for the deeper inner child therapy
- little one: the inner child; inner adult, Inner Adult: the grown-up part you develop; Nurturer, Protector, Guide: its three jobs
- the parent you inherited; guards (protective parts); the human doer
- reparenting, reparent; discharge (crying, trembling, laughing, in Re-evaluation Counseling's sense); co-regulation;
  window of tolerance; titration; parts work; shadow work; clearness committee
- RC: Re-evaluation Counseling
- kalyāṇa-mittatā (Pali: admirable friendship)
- Forum (a group practice in some intentional communities)
- ZEGG, Tamera, Kufunda, Bruderhof, Catholic Worker, kibbutzim, sangha(s)
- 5-MeO-DMT, Schema Therapy, Internal Family Systems, polyvagal
- H.: a friend's initial, used on purpose
- "MAPS-trained dark empaths" and "icing on the cake" (about abuse in therapy) are deliberate sarcasm
- "That's us." and "Suggestions are welcome." are his closing lines

More for the two manuals (2026-12-23):

- They speak to the reader as "you", in plain spoken English: "somebody", "till", "apt to", "a good deal", "figure on", "I'd", "who's", "their little one".
- guard, guards: the protective parts; the locator question; borrowed adulthood; the felt sense, a handle, resonate (Gendlin's Focusing); clearness committee; the Vow; the keeper, the host, the guardian (jobs in a circle); home pair; the four tiers; client and counselor as the two turns of a session
- Key: the person who developed parts of the method with him
- Forms and agreements in the back speak as "I" or "we", as the person signing them
- Links appear as [words](address); an address isn't text to read

## What you are given

Your part file has the blocks of the part, one per line, each starting with its number in square brackets: `[12] text`.
A line that starts with `#` after the number is a heading. Around the part there may be a few blocks of context before
and after it; read them for sense, but don't report on them and don't list them as read. The part to read is the section
headed "The part to read".

## What to write

Write one JSON file at the path in your task, and no other file; don't change anything else. Write it in one Write
call at the end, and keep your replies short.

```json
{"part": <your part number>,
 "read": [<every block number in "The part to read" that you read, in order: all of them, headings too>],
 "findings": [
  {"block": 12,
   "text": "<the exact words, copied character for character from the block, with a few words around them so a script can find them once>",
   "kind": "<wrong-word, meaningless, broken, slip or contradiction>",
   "what": "<what is wrong, in one sentence>",
   "fix": "<the same words with the smallest correction>",
   "confidence": "<sure or likely>"}
 ],
 "notes": "<anything else, in a sentence or two>"}
```

The "read" list is checked: a block missing from it counts as unread, however well the rest went. If you find nothing in
a block, you still list it.

Then reply with one line: how many findings, and how many you are sure of.
