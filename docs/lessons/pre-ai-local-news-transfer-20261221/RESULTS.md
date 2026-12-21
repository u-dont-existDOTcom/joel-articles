# Results: pre-generative-AI local reporting transfer

All tested texts are original fictional exercises, not real news. Reviewed six genuine local articles dated 2014–2016 plus one national paper's local reporting, see [STUDY.md](STUDY.md). Current publisher archives contain pre-ChatGPT dated bylines, era-specific reported evidence and contemporary comments/updates. No independent historical byte-identical snapshot or detector authorship certification. Study analyzed structure, no real source prose submitted or copied.

## Measurements

| Source family | Try | Forecast of fully Human | Outcome | Detector windows | Exact Pangram record |
| --- | --- | --- | --- | --- | --- |
| bus | 1 | 0.56 | AI Generated, 0% Human | 175 High AI-Generated | [history](https://www.pangram.com/history/67d12c5e-d2f3-4b40-9f95-736dcabec031) |
| clock | 1 | 0.54 | Human Written, 100% Human | 165 High Human Written | [history](https://www.pangram.com/history/7cbae616-e451-42f2-b16c-7e0a72294171) |
| collection | 1 | 0.46 | Human Written, 100% Human | 53 High Human Written; 22 Medium Human Written; 70 High Human Written | [history](https://www.pangram.com/history/762072e5-0a2d-4e8b-be57-cbbedddf0391) |
| collection-alternate | 2 | 0.72 | Human Written, 100% Human | 149 High Human Written | [history](https://www.pangram.com/history/62fdda71-b9a2-49e6-89ae-348fb52a5563) |

Pangram API 4.1, four new measured scans, no duplicate exact hash, each first reading frozen before observing any scores. Result link URLs returned by API matched exact hash and returned HTTP 200 on the laptop; did not separately authenticate or visually inspect the dashboard. Word counts from provider windows. Two of three initial specimens read entirely Human (one all High); one targeted second attempt upgraded the routine notice from 123 of 145 words High to 149/149 High. Two distinct subject families now pass Human High, 1/3 first attempt High and 2/3 eventual High; bus 0/175 High and AI throughout. Binary forecasts for full Human correct 2/4 (clock, notice alternate); two incorrect (bus and first notice). The earlier batch was 0/2 news specimens with any full Human result. These are descriptive observations, different sources and no controlled comparison.

## The exact editable change in routine notice

First check's two adjacent sentences in Human Medium: “The days for other rubbish and recycling are unchanged. The council's collection supervisor said the Thursday round had to be split.” The broader paragraph explained the cause later and repeated 'round'. No proof that the window itself caused the rating.

[First input](inputs.json) retained practical detail and specific address boundaries, not a fake disagreement. [Revised input](alternate.json) retains the first sentence and moves the actual depot-trip consequence ahead of the attributed decision: “Since the new houses on Mill Field were added, the Thursday lorry has had to go back to the depot to empty its load part-way through the round. The council's collection supervisor said this was why the round was being split.” A fresh reader of the intermediate repair objected that the split was merely implicit. Restored it explicitly before the fourth scan and rechecked each sentence against the fixture. No new source facts. No further scan needed.

## Interpretation
- The clock opening establishes why a market visitor might want to know; the repair story naturally answers why the working clock had not struck and how the specific physical obstacle was overcome. Funding and late-night silence are separately relevant. The evidence is about the complete text, not a claim about the effect of any one phrase or structure.
- A routine service announcement can pass without invented drama, a quote, or elaborate anecdotes. The upgraded notice connects a concrete operational problem to the decision rather than stating the decision and repeating what the reader already understands. This is one successful aligned same-facts model repair and a teaching example consistent with R-connect, not a new universal rule requiring all causes before decisions.
- The bus story has rider-specific stakes and actual evidence within the fictional packet, but still fails at AI High. This falsifies the simplistic claim that attribution, human stakes, and richer source notes are sufficient. Do not reroll its wording without a specific unresolved problem. No reliable general news predictor or generator cure yet. Further study: distinguish primary-record-driven genuine reporting from invented bullet fixtures and compare independently sourced matched genres. Owner did not intervene or supply rewrites during this batch; synthetic names and facts were author decisions, not interview transcripts.
- No registered article changed or published. No detector authorship claim, no style assessment based solely on detector. These outputs are model-generated, including those classified Human. No model weights changed.
- Exact frozen packet and independent-reader observations/resolutions: [packet.json](packet.json), [initial predictions](pangram-ledger.jsonl), [alternate prediction](alternate-ledger.jsonl). Results: [bus](bus-result.json), [clock](clock-result.json), [collection](collection-result.json), [collection-alternate](collection-alternate-result.json).
