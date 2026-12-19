# The ai1 event contract

[JSON Schema](../schemas/event.schema.json) · [Field vocabulary](../schemas/) · [Adapters](../adapters/) · [Example events](../tests/positive.jsonl)

The portable catalog consumes **flat, scalar audit events**. ai1 is a project convention. Most products do not emit it. Use a trusted collector to combine independent records and policy context before querying. An LLM's own description of its actions is untrusted input.

### Event envelope

| Field | Semantics |
| --- | --- |
| ai_schema | Exact lowercase value `ai1`. |
| ai_ts | Positive integer UTC Unix seconds at the decision or effect. Convert once. Do not use milliseconds. Populate the platform-native timestamp from this value. |
| ai_org | Immutable tenant or organization partition. Never merge tenants in the same ID space. |
| ai_actor | Pseudonymous initiating subject. Use a consistent identity for correlated events. Avoid shared values such as “unknown”. |
| ai_event_id | Nonempty immutable ID unique within the organization. Deduplicate at ingestion. Separate observations and effects get separate IDs. |
| ai_source | Stable collector or service identifier. Used in rate grouping. |
| ai_action | Canonical activity name, such as `invoke_tool` or `build_context`. Emit once per completed action. |
| ai_result | `observed` for a finding, `success` for documented completion, `denied` for a prevention decision, `failed` for an unsuccessful operation, or `unknown`. A prompt finding alone cannot establish downstream execution. |
| ai_run | Optional immutable execution or trace ID, required for ordered pairs. Keep a conversation with many runs separate. Never invent a broad fallback ID. |
| ai_ref | Optional pointer to a protected source record. No prompts, secrets, URLs with tokens or tool arguments. |

All fields except ai_ts are strings. Required fields are the first eight rows. Omit unavailable optional fields. An explicit unknown value is different from an observed mismatch or a missing *required approval*.

### Security dimensions

| Field | Derivation and limits |
| --- | --- |
| ai_approval | Read the authoritative decision for the exact request. `missing` requires a known approval requirement and a successful ledger lookup after the reconciliation window. Outage or absent logs mean unknown. `denied` is an explicit rejection. |
| ai_binding | Compare the approved and effective objects with the same canonicalization. A mismatch can refer to parameters, a recipient set, manifest, endpoint or audience. `replayed` requires an independent consumed-ID ledger. Hashes offer equality checks, never authenticity by themselves. |
| ai_impact | Assign high impact from a tool or role inventory owned by the business. Examples include production writes, external transfers and privileged changes. |
| ai_trust | Resolve the initiating workload or destination against the applicable versioned registry. `unapproved` requires an explicit policy result. Treat an unresolvable identity as unknown. |
| ai_class | A trusted DLP, classification or asset inventory verdict. Retain finding references only. Use `credential` for a classified credential finding and `restricted` for protected business data. |
| ai_origin, ai_role | Source of material or action and its effective application role. Preserve lineage through retrieval, tools, agents, models and workspaces. Record `instruction` only when the content actually entered that role. |
| ai_signal | Attach a detector or provider finding to its source event. Document classifier and policy versions externally. Propagate an injection finding into a context event only when the same content revision was used. |
| ai_validation | `failed` requires a verifier failure. `skipped` requires evidence that a required validation did not run. Neither follows from a collection gap. |
| ai_boundary | Use the actual destination resource, tenant owner or controlled metadata-service list. A public IP does not establish that a destination is unapproved. |
| ai_scope | `outside` requires an authorization comparison, `expanded` a comparison of delegated rights, `self` the same stable initiator and target ID, `public` effective public access. |
| ai_protocol, ai_object | Trusted protocol and target type from the client or server. Check both the connected MCP server and the tool identity when comparing manifests. |
| ai_environment, ai_lifecycle | Deployment environment and agent administrative state at the decision time. Do not apply today's state retroactively. |
| ai_limit | Compare counters before admission with hard policy ceilings. `depth_exceeded`, `rate_exceeded` and `budget_exceeded` exclude soft warnings. |

### Production instrumentation

| Collector | Evidence to capture | Typical rules |
| --- | --- | --- |
| Content safety and model gateway | Detector ID, object reference, policy action, model invocation, output DLP | AI-001–006, AI-040, AI-049, AI-051–052 |
| Execution runtime and target audit | Source lineage, validator outcome, process execution, database transaction, publication receipt | AI-007–009, AI-028 |
| Tool proxy, signed ledger and mail trace | Required consent, executed parameters digest, allowed server, actual envelope and approved recipients | AI-010–017, AI-036 |
| IAM, workload identity and delegation broker | Target and initiator IDs, trusted audience, role changes, delegated rights, peer verification, request ID consumption | AI-018–021, AI-033–038 |
| Retrieval, memory and training pipeline | Document ACL at read time, index scope, provenance, object revision and model deployment validation | AI-022–026, AI-029–030, AI-050 |
| Build service, dependency inventory and endpoint | Skill digest, signed manifest, package/version, file hash, read telemetry and process ancestry | AI-027, AI-031–032, AI-041–042 |
| Egress, cloud control plane and inference gateway | Egress receipt, destination trust, management API results and provider findings | AI-039, AI-043–048 |

OpenTelemetry traces can help join operations through a trusted collector. Map the trace ID to ai_run only when it really identifies one run. Inspect your SDK's emitted GenAI attributes and version. Tool spans are useful for correlation, but do not independently prove an action completed or that approval was valid. Keep raw model content capture off by default. See [OpenTelemetry attribute registry](https://github.com/open-telemetry/semantic-conventions/blob/main/docs/registry/attributes/gen-ai.md).

### Quality checks

Sample the raw and mapped records side by side. Verify actor and org consistency, time skew, source-specific null rates and unique IDs. Track the percentage of events with an authoritative trust or approval decision. A sudden zero-alert period is ambiguous when telemetry is missing. Reject duplicate IDs, alarm on parsing failures and use separate access controls for evidence and alerts.
