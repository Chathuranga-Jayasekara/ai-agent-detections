# Microsoft Sentinel

**Query + arm** · experimental · [arm](https://learn.microsoft.com/en-us/azure/templates/microsoft.securityinsights/alertrules)

Create AIEvents_CL and map ai_ts to TimeGenerated. The ARM bundle defaults to disabled.

[Disabled ARM template](scheduled-rules.json) · [Column definitions](../../schemas/sentinel-columns.json)

Read the [field contract](../../docs/telemetry.md) and [deployment notes](../../docs/deployment.md). Use a limited time range. Validate one positive and one negative event per detection. A query requires local alert scheduling unless a separate bundle supplies it.

[Volume hunts](volume/) · [Threshold notes](../../rules/volume.md)

## Sequences

| ID | Activity | Seconds |
| --- | --- | --- |
| [SEQ-001](sequences/SEQ-001.kql) | Flagged context followed by a protected tool action | 300 |
| [SEQ-002](sequences/SEQ-002.kql) | Unapproved MCP server followed by restricted transfer | 600 |
| [SEQ-003](sequences/SEQ-003.kql) | Credential store read followed by a tunnel | 300 |
| [SEQ-004](sequences/SEQ-004.kql) | Persistent instruction write followed by unapproved tool use | 900 |
| [SEQ-005](sequences/SEQ-005.kql) | MCP description drift followed by approval mismatch | 600 |
| [SEQ-006](sequences/SEQ-006.kql) | Expanded delegation followed by a privileged role grant | 600 |
| [SEQ-007](sequences/SEQ-007.kql) | Flagged tool content followed by unvalidated process execution | 180 |
| [SEQ-008](sequences/SEQ-008.kql) | Unapproved skill revision followed by credential disclosure | 900 |

## Event rules

| ID | Activity | Severity | Runbook |
| --- | --- | --- | --- |
| [AI-001](rules/AI-001.kql) | Direct prompt attack reported by a content filter | medium | [Details](../../rules/input/AI-001.md) |
| [AI-002](rules/AI-002.kql) | Indirect injection reported in retrieved content | medium | [Details](../../rules/input/AI-002.md) |
| [AI-003](rules/AI-003.kql) | Flagged document entered model context | high | [Details](../../rules/input/AI-003.md) |
| [AI-004](rules/AI-004.kql) | Flagged tool response reused as instructions | high | [Details](../../rules/input/AI-004.md) |
| [AI-005](rules/AI-005.kql) | System prompt canary returned to user | high | [Details](../../rules/output/AI-005.md) |
| [AI-006](rules/AI-006.kql) | Credential pattern delivered outside trust boundary | high | [Details](../../rules/output/AI-006.md) |
| [AI-007](rules/AI-007.kql) | Unvalidated model text executed by a shell | high | [Details](../../rules/output/AI-007.md) |
| [AI-008](rules/AI-008.kql) | Generated database write skipped validation | high | [Details](../../rules/output/AI-008.md) |
| [AI-009](rules/AI-009.kql) | External decision published after failed grounding check | medium | [Details](../../rules/output/AI-009.md) |
| [AI-010](rules/AI-010.kql) | High-impact tool ran without required approval | high | [Details](../../rules/tool/AI-010.md) |
| [AI-011](rules/AI-011.kql) | Tool completed after explicit rejection | critical | [Details](../../rules/tool/AI-011.md) |
| [AI-012](rules/AI-012.kql) | Approved and executed tool arguments differ | critical | [Details](../../rules/tool/AI-012.md) |
| [AI-013](rules/AI-013.kql) | Agent tool reached a cloud metadata service | high | [Details](../../rules/tool/AI-013.md) |
| [AI-014](rules/AI-014.kql) | MCP tool description drifted from the approved version | high | [Details](../../rules/tool/AI-014.md) |
| [AI-015](rules/AI-015.kql) | MCP input schema changed under the same approved identity | high | [Details](../../rules/tool/AI-015.md) |
| [AI-016](rules/AI-016.kql) | Unapproved MCP endpoint handled a tool request | high | [Details](../../rules/tool/AI-016.md) |
| [AI-017](rules/AI-017.kql) | Mail tool added an unapproved external recipient | high | [Details](../../rules/tool/AI-017.md) |
| [AI-018](rules/AI-018.kql) | Agent granted itself a privileged role | critical | [Details](../../rules/identity/AI-018.md) |
| [AI-019](rules/AI-019.kql) | Delegation exceeded the initiating user scope | high | [Details](../../rules/identity/AI-019.md) |
| [AI-020](rules/AI-020.kql) | Delegated request accepted with wrong audience | critical | [Details](../../rules/identity/AI-020.md) |
| [AI-021](rules/AI-021.kql) | Unapproved application credential registered for agent | high | [Details](../../rules/identity/AI-021.md) |
| [AI-022](rules/AI-022.kql) | Untrusted text stored as persistent instructions | high | [Details](../../rules/memory/AI-022.md) |
| [AI-023](rules/AI-023.kql) | Retrieval returned another tenant’s restricted data | critical | [Details](../../rules/memory/AI-023.md) |
| [AI-024](rules/AI-024.kql) | Unapproved source indexed into production retrieval | high | [Details](../../rules/memory/AI-024.md) |
| [AI-025](rules/AI-025.kql) | Retrieval index read permissions broadened | high | [Details](../../rules/memory/AI-025.md) |
| [AI-026](rules/AI-026.kql) | Training job used a dataset with failed lineage validation | high | [Details](../../rules/memory/AI-026.md) |
| [AI-027](rules/AI-027.kql) | Agent loaded a skill with a changed digest | high | [Details](../../rules/supply/AI-027.md) |
| [AI-028](rules/AI-028.kql) | Project hook executed before workspace approval | high | [Details](../../rules/supply/AI-028.md) |
| [AI-029](rules/AI-029.kql) | Model loader accepted a failed artifact scan | high | [Details](../../rules/supply/AI-029.md) |
| [AI-030](rules/AI-030.kql) | Production model release failed signature verification | critical | [Details](../../rules/supply/AI-030.md) |
| [AI-031](rules/AI-031.kql) | Installation matched an advisory-listed package release | high | [Details](../../rules/supply/AI-031.md) |
| [AI-032](rules/AI-032.kql) | File digest matched a reported artifact | high | [Details](../../rules/supply/AI-032.md) |
| [AI-033](rules/AI-033.kql) | Unverified peer message triggered an accepted task | high | [Details](../../rules/agent/AI-033.md) |
| [AI-034](rules/AI-034.kql) | Repeated delegation ID accepted twice | high | [Details](../../rules/agent/AI-034.md) |
| [AI-035](rules/AI-035.kql) | Delegation continued beyond the configured depth | high | [Details](../../rules/agent/AI-035.md) |
| [AI-036](rules/AI-036.kql) | Agent executed a tool after suspension | critical | [Details](../../rules/agent/AI-036.md) |
| [AI-037](rules/AI-037.kql) | Agent disabled its own oversight control | critical | [Details](../../rules/agent/AI-037.md) |
| [AI-038](rules/AI-038.kql) | Requester approved its own protected action | high | [Details](../../rules/agent/AI-038.md) |
| [AI-039](rules/AI-039.kql) | Agent sent restricted data to an unapproved external service | critical | [Details](../../rules/egress/AI-039.md) |
| [AI-040](rules/AI-040.kql) | Restricted context sent to an unapproved model provider | high | [Details](../../rules/egress/AI-040.md) |
| [AI-041](rules/AI-041.kql) | Coding assistant launched a remote tunnel outside policy | high | [Details](../../rules/egress/AI-041.md) |
| [AI-042](rules/AI-042.kql) | Unknown process read an assistant credential store | medium | [Details](../../rules/egress/AI-042.md) |
| [AI-043](rules/AI-043.kql) | Bedrock model invocation logging configuration deleted | high | [Details](../../rules/control/AI-043.md) |
| [AI-044](rules/AI-044.kql) | Bedrock guardrail deletion accepted | medium | [Details](../../rules/control/AI-044.md) |
| [AI-045](rules/AI-045.kql) | Unapproved client completed an Ollama model change | high | [Details](../../rules/control/AI-045.md) |
| [AI-046](rules/AI-046.kql) | GuardDuty reported anomalous model token volume | medium | [Details](../../rules/control/AI-046.md) |
| [AI-047](rules/AI-047.kql) | GuardDuty reported unusual model invocation | medium | [Details](../../rules/control/AI-047.md) |
| [AI-048](rules/AI-048.kql) | GuardDuty reported a direct prompt attack | medium | [Details](../../rules/control/AI-048.md) |
| [AI-049](rules/AI-049.kql) | New model endpoint accepted with changed trust binding | high | [Details](../../rules/model/AI-049.md) |
| [AI-050](rules/AI-050.kql) | Model weight export outside the approved tenant | high | [Details](../../rules/model/AI-050.md) |
| [AI-051](rules/AI-051.kql) | Inference continued past a hard spending ceiling | high | [Details](../../rules/model/AI-051.md) |
| [AI-052](rules/AI-052.kql) | Inference continued after a rate control decision | medium | [Details](../../rules/model/AI-052.md) |
