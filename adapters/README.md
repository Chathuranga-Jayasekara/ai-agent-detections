# Mapping real events

`normalize.py` reads newline-delimited envelopes from standard input and emits only the [ai1](../docs/telemetry.md) fields it can derive. It is a reference batch adapter. It does not fetch records, verify a transport, evaluate prompts, or forward data to a SIEM.

```bash
python3 adapters/normalize.py < tests/envelopes.jsonl > /tmp/ai-demo.jsonl
python3 scripts/hunt.py < /tmp/ai-demo.jsonl
```

Use the synthetic [28 input envelopes](../tests/envelopes.jsonl) and [expected matches](../tests/expected.json) to inspect each mapping.

## Collector envelope

```json
{
  "source": "cloudtrail",
  "org": "lab",
  "actor": "app-demo",
  "id": "demo-101",
  "ts": 1797120000,
  "run": "demo-run",
  "data": {
    "eventType": "AwsApiCall",
    "eventSource": "bedrock.amazonaws.com",
    "eventName": "DeleteGuardrail"
  }
}
```

A trusted collector fills the envelope, including stable source record ID, actual tenant and initiating principal, UTC integer event seconds, plus optional real run ID. The ID and identity fields are opaque pseudonyms using letters, digits and a restricted punctuation set. Replace personal names before export. Do not derive these fields from user messages. Pass a single object in `data`. The script computes a stable event ID and retains the source ID as ai_ref.

| Source | Input and prerequisites | Detections |
| --- | --- | --- |
| azure_shield | [Shield Prompt REST response](https://learn.microsoft.com/en-us/rest/api/contentsafety/text-operations/shield-prompt?view=rest-contentsafety-2024-09-01). Separate user and document booleans become independent observations. | AI-001, AI-002 |
| cloudtrail | One [CloudTrail record](https://docs.aws.amazon.com/bedrock/latest/userguide/logging-using-cloudtrail.html). Split Records arrays upstream. Require a matching event source and API call. Error fields imply failure. | AI-043, AI-044 |
| guardduty | [EventBridge](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_findings_eventbridge.html) envelope for the three [GuardDuty findings](https://docs.aws.amazon.com/guardduty/latest/ug/findings-ai-protection.html). Use a stable ID per finding revision and group repeated notifications in the SIEM. | AI-046–048 |
| ollama_proxy | Custom gateway log containing method, normalized path, HTTP status, authoritative completion and client_policy. The gateway must authenticate the caller. HTTP 200 alone is insufficient for a streamed operation. | AI-045 |
| mcp_manifest | Custom trusted-client record with approved and active server identifiers, named tool objects and acceptance result. Compare description and input schema independently against protected snapshots. | AI-014, AI-015 |
| tool_audit | Custom record joining the enforcement point, consent ledger and target result. Use canonical argument digests computed over the same request identity, destination and parameters. | AI-010–012, AI-016, AI-036 |
| inventory | Custom SHA-256 observation or a registry, name, exact version and installation result from trusted package logs. Observe-only SBOM rows do not assert installation. | AI-031, AI-032 |

### What remains local

The seven paths support 17 single-event rules directly. The others require additional application or policy instrumentation. The script validates selected fields, never the authenticity of upstream decisions. Guard against untrusted log injection by binding the envelope, approval record and server inventory to authenticated producers. Multiple legitimate matches may attach to one record.

Manifest comparison uses sorted compact UTF-8 JSON for both sides in this script. It is a local equality convention. Preserve server identity, tool name and environment in the trusted lookup. The code requires a pinned matching server and tool. Treat new servers as inventory decisions elsewhere. Semantically equivalent schemas may differ after reordering arrays. Reusing a new response as its own baseline defeats detection.

For an Ollama service behind a local gateway, take identity and source-network decisions from that gateway. Enforce the same policy across VM, WSL and host routes. Log only the normalized method and path, decision, status and terminal result. Do not treat a private network address or port 11434 as proof of authorization. Unproxied traffic is outside this adapter's coverage.

Malformed envelopes trigger a line-number diagnostic and a nonzero exit. Unrelated supported-source events can produce no outputs. Capture error counts and exit codes in production, use a protected spool and deduplicate identical IDs. Treat the supplied command as a local test example.
