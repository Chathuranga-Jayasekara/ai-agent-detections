# AI & agentic AI detections

Defensive analytics for model gateways, autonomous agents, developer assistants, MCP servers and AI software supply chains.

**Experimental · 19 December 2026 · Local regression tests included**

[Rule catalog](rules/) · [Native hunts](native/) · [Platform matrix](docs/coverage.md) · [Indicators](intelligence/indicators.md) · [Research notes](docs/research.md)

## Start with the logs you have

| Available data | First action |
| --- | --- |
| Microsoft Defender XDR | Try [endpoint hunts and Agent 365 queries](native/). Ten endpoint queries preserve the event fields needed to evaluate custom detection eligibility. |
| CloudTrail, GuardDuty or Entra | Start with [Sentinel](native/sentinel/), [Splunk](native/splunk/) or [CloudWatch](native/cloudwatch/) queries. |
| Sysmon or Elastic ECS | Start with [Windows Sigma](native/sigma-windows/) or [Elastic](native/elastic/) and verify your collection settings. |
| Agent gateway, orchestrator or policy service | Read the [event contract](docs/telemetry.md), run the [adapters](adapters/) on sample records, then choose a [platform](docs/coverage.md). |
| Package inventory, endpoint hashes or incident evidence | Read the [handling policy](intelligence/) before using the [CSV](intelligence/indicators.csv) or [JSON](intelligence/indicators.json). |

## What this project detects

| Content | Scope |
| --- | --- |
| [52 event rules](rules/) | Prompt injection signals, approvals, tool drift, delegation, memory, retrieval, data disclosure, supply chains, runtime and control-plane changes |
| [8 ordered pairs](rules/sequences.md) | Related events across the same organization, actor and run |
| [5 volume hunts](rules/volume.md) | Prompt findings, denied calls, model traffic, delegation and retrieval bursts |
| [22 output targets](docs/coverage.md) | 1,144 renderings of the 52 event rules. SQL, Sentinel and Splunk also have sequence and volume queries. Targets include rule formats and log analytics backends. |
| [28 source-specific files](native/) | Queries and Windows Sigma rules for existing log schemas. Some overlap the portable logic. |
| [269 observables](intelligence/) | 25 primary references. Exact hunt candidates are separated from contextual, historical and research entries. |

**Important limitations.** There is no universal SIEM schema. The portable rules assume a trusted producer supplies the fields in [ai1](docs/telemetry.md), a local convention for this project. Provider-specific hunts have their own requirements. Only the SQLite evaluator and offline checks have run. The vendor artifacts require tenant testing. Coverage is selective, and a finding does not establish attack success or AI authorship.

## Local demonstration

Run from this directory with Python 3.10 or later. The demonstration reads the supplied JSONL files locally. It requires no provider tokens, model, SIEM account or third-party Python package.

```bash
python3 scripts/hunt.py < tests/positive.jsonl
python3 scripts/hunt.py < tests/negative.jsonl
python3 scripts/hunt.py < tests/pairs.jsonl
python3 adapters/normalize.py < tests/envelopes.jsonl | python3 scripts/hunt.py
```

Expected results are 52 single-event matches, zero matches, 16 component hits plus eight pairs, and 17 matches from the adapter examples. All sample times are historical. Set a matching time picker or rebase timestamps when replaying in a lab.

## Example investigation

A retrieval gateway detects a document injection. [AI-002](rules/input/AI-002.md) is an observation. If the application actually inserted the flagged content, [AI-003](rules/input/AI-003.md) records a different event. If a protected tool subsequently completed without approval, [SEQ-001](platforms/sentinel/sequences/SEQ-001.kql) links the latter two events within five minutes. Check the policy ledger and target side effect before declaring an incident.

## Deployment and maintenance

1. Read [deployment and tuning](docs/deployment.md) and choose a small pilot.
2. Review [data requirements](docs/telemetry.md), [threat model](docs/research.md) and [source index](docs/references.md).
3. Run the [test suite](tests/) before editing generated outputs. Change the source definitions and rebuild.
4. Follow the [publication checklist](docs/publishing.md) and [contribution guide](CONTRIBUTING.md).

No remote changes, response actions, active scanning or sample downloads are part of this repository. The indicators are a dated public-source snapshot and should never be imported wholesale as a denylist.
