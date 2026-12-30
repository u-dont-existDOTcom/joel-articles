# Enforcing the existing editorial checks at the output boundary

**Scope:** operational enforcement of R-payoff-first, R-start-from-near-miss, and the existing owner delivery gate. No new prose rule, detector requirement, claim/preservation change, or mandatory reviewer panel is introduced. The model must still perform the real reader/semantic judgment; a receipt validates coverage and exact evidence, not understanding.

## Before sending text to the detector

1. Freeze the literal candidate (and read it in its real neighboring section). Use `early_read.py init` and complete its sentence cues/connections and changed joins based on the actual words. Preserve any prior reader concerns and their literal dispositions. A pending form is not a pass.
2. Use `pangram_ledger.py predict` on that exact text with `--early-read FORM.json`. Following a checked try, use the same lineage and the existing `--reader` diagnosis/repair record. Do not create new lineages merely to evade the retry check. Owner/unchanged exceptions are the existing provenance exceptions, not a shortcut for an edited draft.
3. For a browser check, make a JSON map of names to the exact texts, then run:

   ```sh
   python3 tools/humanization/pangram_ledger.py prepare LEDGER.jsonl INPUTS.json --out ADMITTED.json
   ```

   For one text in an ordinary UI (including ChatGPT's browser or an extension), append `--text-out ADMITTED.txt` and use that exact file's contents rather than the working draft. Both outputs must be new paths. The receipt prints the prediction ID and exact SHA-256. Generate it immediately before the action; re-run on a new path if the text changes. Never put private work or its receipt in a public repo just to use this route.

   The current page helper accepts the generated JSON object, not a raw array: `__run(name,payload)` / `__runNet(name,payload)`. History-only readers still accept `payload.items`. All items' hashes are checked before the first page action. `pangram_gate.py` and `pangram_batch_gen.py` require the same open ledger (default next to the text input; explicit `--ledger` is supported). `pangram_round.py` forwards `--ledger`. The retired ungated API sender now refuses live use; use `pangram_api.py check`. The two-tab `pangram_js.py` launcher additionally checks the pushed script against its generated admission sidecar and the still-open predictions, so a historical ungated script is refused. Its `--read-only` mode remains available for past results. The older round generator may first write its internal draft map and then refuse script generation; register the exact predictions and rerun.

4. Record results before making the next try. A locally good paragraph still needs the actual section check required by R-no-hiding-paragraphs. Do not treat a matched unrelated excerpt or whole-article score as the section.

## Before sending model-written article prose to the owner

Use the existing [owner delivery gate](HUMANIZATION-OWNER-DELIVERY-GATE.md) for model-written replacement prose, or the existing gated suggestion-page route for edit cards. The exact delivered text and its proof go together. When later copying a previously exported plain-text candidate, run `owner_delivery_gate.py verify --show` with the original source, context, manifest, output and proof; it revalidates the evidence and emits only the admitted text. Report its proof/hash or the gated card outcome in the handoff. No new detector check is required for an editorial task unless the owner requested one.

## What is and is not enforceable

The repository's API/batch generators and current browser helper block the missing/stale review path and the delivery gate blocks unchecked exported model text. A repo script cannot intercept an arbitrary message typed into ChatGPT, a native browser click, an old locally copied script, or deliberately fabricated review metadata. The generated payload is not a cryptographic signature. Therefore use the gated route for manual actions too, and make the receipt visible; if executable access is actually missing, do not substitute an unchecked output or claim admission. The reader still must judge meaning from its literal text. The next reliable improvement, if another omission is observed despite real receipts, is to diagnose the review quality rather than add more receipt fields.

No Pangram credits are required by these boundary checks or their synthetic regressions.
