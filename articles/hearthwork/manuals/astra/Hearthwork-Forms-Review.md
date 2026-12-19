# Hearthwork forms for review

**Pangram unchecked.** I prepared 44 individual texts locally. Each version starts from the same [round 6 candidate](../../checks/restore/CANDIDATE.md) at `b3bdac03`. Apply them separately.

- [A](Hearthwork-Forms-A.md) has seven units. Fields, terms and prompts replace the running explanation.
- [B](Hearthwork-Forms-B.md) has 30 units. Each bold heading stays with the passage it introduces. The smaller units test whether the repeated rhythm across topics was the problem.
- [C](Hearthwork-Forms-C.md) has seven units. Keep each introduction with its template for the check. Each gives the reason once, before the instructions.

## Applying B

The current [restore script](../../work/apply_restore.py) stops at the second `after G473`. In a temporary copy I changed only the start of the duplicate check from `assert (kind, bid) not in seen,` to `assert kind == "after" or (kind, bid) not in seen,`. This lets its existing lettering code assign the new IDs in order. Six passes with the unchanged script, adding at most one unit per original ID per pass, gave identical bytes.

| Original | July lines | B units | Where C's introduction comes from |
| --- | --- | --- | --- |
| G448 | 1316–1318 | G448–G448a | G444–G446 and G448, location and company on a call |
| G473 | 1383–1384 | G473–G473b | G473 and G626, whose story gets told and whose words to keep |
| G608 | 1840–1876 | G608–G608f | G402 and M14, why someone might want a recording |
| G611 | 1878–1900 | G611–G611e | G372, the hand on the shoulder |
| G613 | 1902–1917 | G613–G613d | G389–G390, the applicant's turn to ask |
| G624 | 1935–1943 | G624–G624b | G471 and G624, a complaint about the coordinator |
| G647 | 2050–2060 | G647–G647c | G450 and G647, company making the call |

All three preserve 29 blanks, 10 link occurrences and the order of the safety steps and questions. The other 654 blocks stayed unchanged. [Joel's answers](../review/ANSWERS-20261218-2235.md) govern complaints, recording and private notice after a reading. G473 points to the full committee rules in G633a. G448 ends at step 3 and G450 continues at 4.

My prediction is that B has the best chance on the agreements. The seven questions in G613 and the four spoken questions common to G448 and G647 still have the most repetitive wording.
