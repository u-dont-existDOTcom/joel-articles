# Hearthwork pairs manual, fix round 2 (for GPT 6.3 Astra)

Fix round 1 checked: of the P1 and P2 blocks you changed, 41 of 61 now read Human High alone; of P3's, 27 of 43. Counting every block, **257 of the pairs manual's blocks now read High alone, 12 Medium, 10 Low and 24 AI**. Results: `articles/hearthwork/checks/pairs/RES-F1.json`, `RES-F3.json`.

## The finding, sharper

Pangram turns on very small changes to group wording that had passed:
- **P501** was G101 word for word except "admit it to yourself or bring it up in supervision" changed to "name what's happening". It read AI (Medium 50). G101 reads Human.
- **P553** was G643's six lines split under two headings. It read AI. G643 reads Human.
- **P211** was G220 with a sentence added to three of its four steps. It read AI High 177. G220 reads Human High.

I've carried those four back myself (P211 = G220, P500 = G100, P501 = G101 with only the supervision clause dropped, since July's pairs manual has no supervision there; P553 = G643 under its card heading): `articles/hearthwork/manuals/astra/Pairs-Claude-Carry1.md`, now in the candidate.

**So, for every block below that carries group blocks:** start from the group text word for word, and change only the words a pair can't use (a coordinator, the circle, the class, supervision). Don't split it, don't add a sentence, don't rephrase what already fits. Where the group manual has the same spoken lines (G181 and G186 for the window of tolerance, G207 for going in circles, G174 and G225 for the guard), carry its version of them. Where July's pairs manual has something the group text lacks, put it in a block of its own, not inside the carried one.

## Every block still below High alone

- **P020** · AI Generated · carries G017 · [Pangram](https://www.pangram.com/history/d7de0c19-aa29-48b2-801d-5f3f9baa71fd) · AI-Generated, Medium, 33; AI-Generated, High, 62; AI-Generated, Medium, 18; AI-Generated, Low, 12
- **P059** · Human Written · carries G608ba, G611b, G402 · [Pangram](https://www.pangram.com/history/bf8fd30c-dd09-42b1-8491-0548a6b50e17) · Human, Low, 36; Human, High, 42; Human, Medium, 62
- **P061** · AI Generated · carries G611a · [Pangram](https://www.pangram.com/history/82475707-0ee0-4ef6-8014-6f530c9e0ae2) · AI-Generated, Medium, 26; AI-Generated, High, 33; AI-Generated, Medium, 9; AI-Generated, High, 22
- **P062** · Human Written · carries G611d, G611e, G366, G376 · [Pangram](https://www.pangram.com/history/c778b165-8561-44b4-81e6-82cdd01c4e36) · Human, High, 106; Human, Medium, 20; Human, Low, 39
- **P071** · AI Generated · pairs only · [Pangram](https://www.pangram.com/history/cd3c9289-35ce-405d-8233-72f60121deda) · AI-Generated, Medium, 31; AI-Generated, Low, 9; AI-Generated, Low, 24
- **P074** · AI Detected · carries G125, G156 · [Pangram](https://www.pangram.com/history/2a5bf4c9-252d-442c-b731-5080aefc293c) · Human, Medium, 29; Human, Low, 9; AI-Generated, Low, 55
- **P122** · AI Detected · carries G182 · [Pangram](https://www.pangram.com/history/3b6e294e-95df-4b8e-a2c7-08194ed99b40) · Human, High, 42; AI-Generated, Low, 14; AI-Generated, Medium, 19
- **P143** · AI Detected · carries G207 · [Pangram](https://www.pangram.com/history/f7424ccf-f8b6-4bec-ba9f-19c1e6fa6898) · Human, Medium, 41; AI-Generated, Low, 8; AI-Generated, High, 52; AI-Generated, Low, 3
- **P144** · AI Generated · carries G207 · [Pangram](https://www.pangram.com/history/85eaee71-a3a1-4f6a-a070-ae826df6945a) · AI-Generated, High, 60; AI-Generated, Medium, 3
- **P145** · AI Generated · carries G125 · [Pangram](https://www.pangram.com/history/d149e598-0dd1-4b88-9f1d-b3adbc1c515a) · AI-Generated, High, 88
- **P147** · Human Written · carries G208 · [Pangram](https://www.pangram.com/history/a46057a2-92d3-4fac-b5eb-c80b5a4beb36) · Human, Low, 20; Human, High, 45
- **P219** · AI Generated · carries G169, G176 · [Pangram](https://www.pangram.com/history/0763f252-c804-4282-ba4e-475eb593b89c) · AI-Generated, High, 74
- **P220** · AI Generated · pairs only · [Pangram](https://www.pangram.com/history/ba58d52a-3537-433e-9bd5-2c241e70126c) · AI-Generated, High, 60
- **P232** · AI Generated · carries G174, G225 · [Pangram](https://www.pangram.com/history/ba45cf02-f85e-4b9b-9698-1977abe68b51) · AI-Generated, Medium, 34; AI-Generated, High, 23; AI-Generated, Low, 11; AI-Generated, Medium, 30; AI-Generated, Low, 12
- **P233** · Human Written · carries G174, G225 · [Pangram](https://www.pangram.com/history/0c2f7b8f-04bd-4cc4-adac-d3151ceca060) · Human, Low, 43; Human, High, 46; Human, Medium, 16
- **P234** · Human Written · carries G214, G643 · [Pangram](https://www.pangram.com/history/16d7ba7c-03ca-4efa-b1a3-bbc2f18248b3) · Human, Medium, 22; Human, Low, 39
- **P435** · AI Detected · carries G450 · [Pangram](https://www.pangram.com/history/f8ae6fff-7aa1-48d5-af01-b7005715f409) · AI-Generated, Low, 41; Human, Low, 16; Human, High, 12; Human, Medium, 4; Human, High, 43; Human, Medium, 9; Human, High, 37; Human, Medium, 20; Human, Low, 67; Human, Medium, 41; Human, Low, 18; AI-Generated, Low, 48
- **P448** · AI Detected · carries G560, G562, G567 · [Pangram](https://www.pangram.com/history/0214502f-fae0-4540-a4f1-5d6bbdb752ed) · Human, Medium, 4; Human, High, 34; AI-Generated, Low, 24; AI-Generated, Low, 13; Human, High, 24; Human, Medium, 26; Human, High, 20; Human, Medium, 21; Human, Low, 13; Human, Low, 4; AI-Generated, High, 34
- **P473** · AI Generated · carries G624a, G624b, G471 · [Pangram](https://www.pangram.com/history/ff3a40e5-43b2-46b3-84dc-5fc8243a7aca) · AI-Generated, High, 118
- **P475** · Human Written · carries G473b, G626, G475 · [Pangram](https://www.pangram.com/history/3de36ac7-6237-420a-b47c-ebf17026039d) · Human, Medium, 30; Human, Low, 69
- **P477** · AI Detected · carries G404 · [Pangram](https://www.pangram.com/history/4e6f029b-ebd9-4ec7-a0fd-5349a1169be3) · Human, Medium, 28; Human, Low, 25; AI-Generated, Medium, 20; AI-Generated, High, 36
- **P484** · AI Detected · pairs only · [Pangram](https://www.pangram.com/history/10fec403-5b57-40ca-b616-8779f45857a8) · Human, Low, 19; Human, High, 34; Human, Low, 8; Human, Low, 11; AI-Generated, Medium, 28
- **P530** · AI Generated · carries G062, G063 · [Pangram](https://www.pangram.com/history/97dc9aeb-0bd5-464f-bf6c-e09fed4f6ca3) · AI-Generated, Medium, 30; AI-Generated, High, 18; AI-Generated, Medium, 12; AI-Generated, High, 32; AI-Generated, Low, 36
- **P543** · AI Detected · carries G641, G586 · [Pangram](https://www.pangram.com/history/6805e16f-5da9-47e9-ade1-5920f3545a9d) · Human, Medium, 34; AI-Generated, Low, 30; AI-Generated, Medium, 21; AI-Generated, Low, 22; Human, Low, 13
- **P550** · Mostly Human Written · carries G186, G181, G185 · [Pangram](https://www.pangram.com/history/f228060b-2415-4d17-aad1-302a4b29dfef) · Human, High, 47; Human, Low, 6; Human, Low, 10; Human, Low, 10; Human, High, 26; Human, Medium, 7; Human, Low, 25
- **P558** · Human Written · carries G647 · [Pangram](https://www.pangram.com/history/5f9cc88d-93fa-446a-9102-d4da5e0a8c36) · Human, Low, 11; Human, High, 75; Human, Medium, 5; Human, Low, 6

## This round

Those 26 blocks. Same rules as the pairs brief; every step, number and condition of the crisis protocol stays. Change nothing else. Base: `articles/hearthwork/checks/pairs/CANDIDATE.md` on main, the pairs manual as it now stands with every fix applied, block ids as before.

**Reply:** `articles/hearthwork/manuals/astra/Pairs-Fix2.md` holding only the changed blocks, each with its id line, and a short review, on a new branch `astra/hearthwork-pairs-fix2` from main, not merged, with the commit link and both SHA-256s. No Pangram on your side.
