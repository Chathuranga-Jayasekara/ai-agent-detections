# Verification

Python 3.10 or later is required. Only generation and validation need external packages. Use a new virtual environment from the repository root.

```bash
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements-dev.txt
python3 tests/verify.py
```

To rebuild after editing definitions, run `python3 scripts/build.py` and then rerun verification. The verifier compares a temporary rebuild against committed files. It does not replace them. Keep the original catalog and fixtures under review when accepting regenerated files.

| Input | Expected evidence |
| --- | --- |
| [positive.jsonl](positive.jsonl) | 52 independent positive events. One match per row. |
| [negative.jsonl](negative.jsonl) | 52 nonmatching events. The action was denied. |
| [pairs.jsonl](pairs.jsonl) | Eight ordered pairs at their exact inclusive time boundaries, plus 16 component events. |
| [envelopes.jsonl](envelopes.jsonl) | 28 synthetic log envelopes produce 27 normalized events and 17 event-rule matches. Compare [expected.json](expected.json). |

The suite executes SQL in SQLite. It tests omitted attributes, wrong principal and tenant, missing or wrong run, reversed, simultaneous and late events, exact cutoffs, below-threshold groups and malformed inventory formats via assertions on the register. The synthetic fixtures are deliberately small. They test specification consistency, not the accuracy of vendor telemetry or the recall of real attacks.

Structural checks parse YAML, JSON, XML and saved searches. They verify key/value presence across platform files, deterministic builds, local Markdown paths and indicator uniqueness, lengths, format, source keys and handling. They cannot compile remote query dialects, validate deployment against a live tenant or establish current indicator ownership. A green workflow is only an offline result.

## Local hunt runner

`scripts/hunt.py` accepts ai1 events on standard input. It operates on a bounded batch in memory, uses parameterized inserts, rejects duplicate event IDs per organization, then executes the reviewed SQL files in this repository. It performs basic input checks. Validate incoming records against the full JSON Schema before production processing. It has no network functions or persistent event store. Run only trusted local SQL definitions. Its output is JSONL keyed by detection and source event identifiers.

## Tenant acceptance checklist

Record product/version, connector version, source sample ID, actual parsed fields, query compilation, positive and negative count, collection latency, baseline rate, analyst decision and owner. Replay a late event across two scheduler windows. Confirm entity mapping, permissions and alert deduplication. For multi-match rules compare the vendor engine's resolution order to the local reference. Remove test records using your normal retention process.
