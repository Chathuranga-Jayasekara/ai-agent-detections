# Contributing

1. Open a branch. For a proposed detection identify the authoritative log, failure mode, benign explanation and minimum fields. Provide sanitized examples and a source.
2. Change [event definitions](rules/detections.json), [pairs](rules/sequences.json), [volume criteria](rules/volume.json) or [source metadata](docs/sources.json). Keep IDs stable. Add synthetic positives, negatives and an edge case. New field semantics belong in [telemetry](docs/telemetry.md).
3. Edit [the generator](scripts/build.py) for platform rendering, generated Windows Sigma, digest queries and generated documentation. Handwritten native queries can be edited directly. Do not edit generated copies individually. Remove retired output files in the same reviewed change.
4. For IOC changes update the [CSV](intelligence/indicators.csv), record a direct report and handling policy, and document freshness and campaign scope. Reject internal customer data, active credentials, personal identifiers, executable samples, unverified infrastructure lists and generic service domains.
5. Rebuild, run [verification](tests/) and inspect the diff. Update the landing page, date, counts, handling guide and change log when scope changes. Include vendor test results only for engines actually exercised.

Use private disclosure channels for product security issues. Keep public discussions limited to defensive telemetry, redacted evidence and detection quality.
