# Reproducible experimental roadmap

## E0 — deterministic model sanity

Run `python -m unittest discover -s tests -v` and `python -m philapis demo`.

Expected: the fixed initial state is revised toward a target, events are stage-labeled, and simulated claims stay `proposed`. This proves only that the reference rules run as written.

## E1 — fixed vs feedback baseline

Preregister an objective toy task, metric, initial conditions and iteration budget. Compare a no-update rule against a feedback update on held-out target values. Report unsuccessful runs and sensitivity to parameters.

## E2 — human-centered pilot (not yet approved)

Develop a consent-first, non-clinical reflective exercise. Avoid any sensitive identifiers, mental-health scoring or judgments of a participant's human worth. Define a narrow observable artifact (e.g. a revised plan assessed against an explicit rubric), not a measure of enlightenment.

## E3 — provenance interoperability

Design a JSON schema, immutable revision references and test fixtures for ΦTrust / PhiDissent compatibility. Do not claim full tamper evidence until a real receipt system and verification have been tested.

## Reporting standard

Publish the protocol, baseline, actual results, limitations, adverse findings and a versioned code reference. A beautiful analogy is not a statistical result.
