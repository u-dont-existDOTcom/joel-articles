# Round x1206b (2026-12-06, from 15:27 UTC): the PS part after his answers to 76 and 77

His answers: 76, "it can indicate high cortisol. other things can also cause it."; 77, "i only know about PS with scott,
i don't have info about PS + PA and the dose response curve there looks hard to predict so i'm recommending PS itself".
Asked in the chat which dose for plain PS (600 mg recommended, 800 mg, 400 mg, or Scott's), he picked 800 mg/day.

Checked before writing: plain PS at 800 mg a day for 10 days blunted ACTH and cortisol after hard exercise
([Monteleone 1992](https://pubmed.ncbi.nlm.nih.gov/1325348/)); 600 mg for 10 days lowered the cortisol peak after
moderate exercise, and its review reports 400 mg didn't ([Starks 2008](https://pmc.ncbi.nlm.nih.gov/articles/PMC2503954/));
a 400 mg soy PS formula did nothing to the endocrine response to resistance exercise
([PMC3210081](https://pmc.ncbi.nlm.nih.gov/articles/PMC3210081/)).

## What worked

A Fable writer taught with his 16 fixed pairs wrote the four changed paragraphs as one piece (BRIEF-PS.txt, version A).
The section read Human the first time (025610ba), with Medium and Low windows only over the catch's question-and-answer
hook. Then one change per check (lesson bad-trips-2026-12-06a):
- The hook as one sentence: the section's Low window went; by itself the catch's last sentence stayed Medium or Low.
- A reason clause after "a higher dose" ("since 800 mg is already the most the cortisol studies tested") turned the
  catch AI High (7724d523): a tacked-on justification.
- The last sentence with its doers ("the trials mostly didn't look at whether PS can leave you ...", "if you notice
  that, stop taking it rather than upping the dose"): the catch read High in one window (1c3f2f38).
- The hook point first ("PS probably won't do much for you if your cortisol isn't high"): the section read High but
  for the 3-word "Why 800 mg?" (008819df).
- After the comparison read (F1.6), "the only kind I know about, from Scott" became "the only kind I've seen work, with
  Scott": the dose by itself High (513993d4), the section the same (60d12684).

## Every check

| batch | key | text | windows | result |
|---|---|---|---|---|
| checks-1206h2 | feel | How you feel: 'can indicate high cortisol', other causes | Human High 134 | [f495381f](https://www.pangram.com/history/f495381f-472d-4c19-8e53-98762c6ff512) |
| checks-1206h2 | catch | Catch: the main trial named as the mix, the higher-dose clause cut | Human High 68; Human Medium 33 | [8a7862e4](https://www.pangram.com/history/8a7862e4-f6f6-42e7-854d-ff995b783f24) |
| checks-1206h2 | food | Food: 170g for the 800 mg dose | Human High 75 | [b65fcb64](https://www.pangram.com/history/b65fcb64-2e49-4eba-b0f7-58a91d51456f) |
| checks-1206h2 | dose | Dose: plain PS 800 mg (taught writer A) | Human High 197 | [3e043891](https://www.pangram.com/history/3e043891-7ceb-418d-8b48-b063b4914201) |
| checks-1206h2 | sec | PS section after his answers (taught writer A) | Human High 209; Human Medium 3; Human High 255; Human Medium 11; Human Low 9; Human High 215 | [025610ba](https://www.pangram.com/history/025610ba-f143-42be-ae1e-450bdf5fb95d) |
| checks-1206h3 | s2 | PS section, the catch hook as one plain sentence | Human High 209; Human Medium 3; Human High 255; Human Medium 18; Human High 215 | [2811d32a](https://www.pangram.com/history/2811d32a-7b6b-4924-b1ea-e0de1aa1aee5) |
| checks-1206h3 | c3 | Catch ending 'instead of raising the dose' | Human High 68; Human Medium 30 | [6a250c9a](https://www.pangram.com/history/6a250c9a-c285-4c85-9b15-36f14011542e) |
| checks-1206h3 | c2 | Catch with the hook as one sentence | Human High 66; Human Low 33 | [a6e397d6](https://www.pangram.com/history/a6e397d6-bc81-44c4-9d19-29918cd03630) |
| checks-1206h4 | c4 | Catch: hook as one sentence, the last clause with its reason | Human Low 66; AI High 44 | [7724d523](https://www.pangram.com/history/7724d523-75d1-48f6-a583-128b0845d6b8) |
| checks-1206h5 | c5 | Catch: hook as one sentence, the last sentence with its doers | Human High 98 | [1c3f2f38](https://www.pangram.com/history/1c3f2f38-286b-46e5-9f62-a7667cb9e9d8) |
| checks-1206h6 | s3 | PS section with the catch that reads High by itself | Human High 209; Human Medium 3; Human High 255; Human Medium 18; Human High 214 | [0ccda061](https://www.pangram.com/history/0ccda061-214f-4724-9cd8-a3181cabd20f) |
| checks-1206h7 | s4 | PS section with the hook point first | Human High 209; Human Medium 3; Human High 486 | [008819df](https://www.pangram.com/history/008819df-3136-4655-9060-797397f42121) |
| checks-1206h7 | c6 | Catch with its hook point first | Human High 97 | [f59ce019](https://www.pangram.com/history/f59ce019-e812-49c2-bf29-14a8458e2295) |
| checks-1206h8 | p5 | Weeks 1-2 supplement line with plain PS at 800 mg, and the zinc paragraph after it | Human High 166 | [604d0b14](https://www.pangram.com/history/604d0b14-acbe-45ec-9b0f-1062fa828ffc) |
| checks-1206h9 | p5b | Weeks 1-2 supplement line (plain PS 800 mg) with the zinc paragraph, as a pair | Human High 166 | [f1844c7f](https://www.pangram.com/history/f1844c7f-720f-4702-a6aa-4f34fdfa5022) |
| checks-1206h10 | s5 | PS section with the Scott sentence fixed | Human High 209; Human Medium 3; Human High 487 | [60d12684](https://www.pangram.com/history/60d12684-ea5e-424f-8ed2-69069915d728) |
| checks-1206h10 | d2 | Dose with 'the only kind I've seen work, with Scott' | Human High 198 | [513993d4](https://www.pangram.com/history/513993d4-14dd-4221-aeeb-5232bb5819f2) |
