# ΦLapis369 v0.1 — Concept and Model

**State:** experimental seed; no validated claims of personal transformation.

## Hypothesis classes

- **H-PHIL-01 (interpretive):** A human can be understood metaphorically as a self-modifying transmutation process.
- **H-PHIL-02 (operational):** For a narrowly specified task, feedback-guided revisions may improve an observable outcome relative to a fixed baseline. Requires controls, preregistered metrics and replication.
- **H-PHIL-03 (architectural):** An evidence-aware transformation ledger can separate intentions, actions, measured outcomes and revisions in a way compatible with other PHI369 Labs systems. Interoperability is prospective.

No hypothesis entails occult powers, chemical transmutation, clinical benefit or general claims about consciousness.

## Alchemical stage mapping

1. **Nigredo / identify failure:** Record the starting condition and contradictions.
2. **Albedo / discriminate:** Separate observations from interpretations and assumptions.
3. **Citrinitas / synthesize:** Form a revised explanatory hypothesis with an actionable prediction.
4. **Rubedo / demonstrate:** Execute an intervention and measure whether the prediction holds.

These are optional labels for a **loop**, not mandatory psychological stages. Individuals may skip, repeat or reject them.

## Event schema, version 0.1

A transition event contains:

- `event_id`: locally unique text identifier
- `stage`: one of `nigredo | albedo | citrinitas | rubedo`
- `claim`: explicit statement (may be a hypothetical scenario)
- `evidence_status`: `symbolic | proposed | observed | independently_verified`
- `observation`: raw observable statement or `null`
- `revision`: what changed or `null`
- `metric`: optional structured quantitative value
- `consent`: explicit true before processing *real-world personal* material
- `source`: provenance or simulation marker

Evidence statuses describe a submitted claim; they are not cryptographic attestations. A real independently verified claim requires evidence outside this package.

## Invariants

- Never promote `symbolic` or `proposed` to `observed` merely by running the program.
- Never conflate a model's numeric state with a person's value or wellbeing.
- Preserve the original claim and record revisions as new events.
- Never send events to external systems without an explicit contract and approval.
- Only process personal records with explicit, informed consent.
- Failure and non-improvement are legitimate results.

## Model limitations

The reference simulator exercises a small, deterministic scalar feedback rule. It does not model complex cognition, learning neuroscience, psychotherapy, bioengineering or alchemical practice.
