# Splunk Enterprise / ES

**Query + saved search** · experimental · [spl](https://help.splunk.com/en/splunk-enterprise/alert-and-respond/alerting-manual/10.4/manual-alert-configuration-with-.conf-files/configure-alerts-in-savedsearches.conf)

Use index ai_events, sourcetype ai:audit, JSON extraction and event-time parsing. The saved searches are disabled.

[Disabled saved searches](savedsearches.conf)

Read the [field contract](../../docs/telemetry.md) and [deployment notes](../../docs/deployment.md). Use a limited time range. Validate one positive and one negative event per detection. A query requires local alert scheduling unless a separate bundle supplies it.

[Volume hunts](volume/) · [Threshold notes](../../rules/volume.md)

## Sequences

| ID | Activity | Seconds |
| --- | --- | --- |
| [SEQ-001](sequences/SEQ-001.spl) | Flagged context followed by a protected tool action | 300 |
| [SEQ-002](sequences/SEQ-002.spl) | Unapproved MCP server followed by restricted transfer | 600 |
| [SEQ-003](sequences/SEQ-003.spl) | Credential store read followed by a tunnel | 300 |
| [SEQ-004](sequences/SEQ-004.spl) | Persistent instruction write followed by unapproved tool use | 900 |
| [SEQ-005](sequences/SEQ-005.spl) | MCP description drift followed by approval mismatch | 600 |
| [SEQ-006](sequences/SEQ-006.spl) | Expanded delegation followed by a privileged role grant | 600 |
| [SEQ-007](sequences/SEQ-007.spl) | Flagged tool content followed by unvalidated process execution | 180 |
| [SEQ-008](sequences/SEQ-008.spl) | Unapproved skill revision followed by credential disclosure | 900 |

## Event rules

| ID | Activity | Severity | Runbook |
| --- | --- | --- | --- |
| [AI-001](rules/AI-001.spl) | Direct prompt attack reported by a content filter | medium | [Details](../../rules/input/AI-001.md) |
| [AI-002](rules/AI-002.spl) | Indirect injection reported in retrieved content | medium | [Details](../../rules/input/AI-002.md) |
| [AI-003](rules/AI-003.spl) | Flagged document entered model context | high | [Details](../../rules/input/AI-003.md) |
| [AI-004](rules/AI-004.spl) | Flagged tool response reused as instructions | high | [Details](../../rules/input/AI-004.md) |
| [AI-005](rules/AI-005.spl) | System prompt canary returned to user | high | [Details](../../rules/output/AI-005.md) |
| [AI-006](rules/AI-006.spl) | Credential pattern delivered outside trust boundary | high | [Details](../../rules/output/AI-006.md) |
| [AI-007](rules/AI-007.spl) | Unvalidated model text executed by a shell | high | [Details](../../rules/output/AI-007.md) |
| [AI-008](rules/AI-008.spl) | Generated database write skipped validation | high | [Details](../../rules/output/AI-008.md) |
| [AI-009](rules/AI-009.spl) | External decision published after failed grounding check | medium | [Details](../../rules/output/AI-009.md) |
| [AI-010](rules/AI-010.spl) | High-impact tool ran without required approval | high | [Details](../../rules/tool/AI-010.md) |
| [AI-011](rules/AI-011.spl) | Tool completed after explicit rejection | critical | [Details](../../rules/tool/AI-011.md) |
| [AI-012](rules/AI-012.spl) | Approved and executed tool arguments differ | critical | [Details](../../rules/tool/AI-012.md) |
| [AI-013](rules/AI-013.spl) | Agent tool reached a cloud metadata service | high | [Details](../../rules/tool/AI-013.md) |
| [AI-014](rules/AI-014.spl) | MCP tool description drifted from the approved version | high | [Details](../../rules/tool/AI-014.md) |
| [AI-015](rules/AI-015.spl) | MCP input schema changed under the same approved identity | high | [Details](../../rules/tool/AI-015.md) |
| [AI-016](rules/AI-016.spl) | Unapproved MCP endpoint handled a tool request | high | [Details](../../rules/tool/AI-016.md) |
| [AI-017](rules/AI-017.spl) | Mail tool added an unapproved external recipient | high | [Details](../../rules/tool/AI-017.md) |
| [AI-018](rules/AI-018.spl) | Agent granted itself a privileged role | critical | [Details](../../rules/identity/AI-018.md) |
| [AI-019](rules/AI-019.spl) | Delegation exceeded the initiating user scope | high | [Details](../../rules/identity/AI-019.md) |
| [AI-020](rules/AI-020.spl) | Delegated request accepted with wrong audience | critical | [Details](../../rules/identity/AI-020.md) |
| [AI-021](rules/AI-021.spl) | Unapproved application credential registered for agent | high | [Details](../../rules/identity/AI-021.md) |
| [AI-022](rules/AI-022.spl) | Untrusted text stored as persistent instructions | high | [Details](../../rules/memory/AI-022.md) |
| [AI-023](rules/AI-023.spl) | Retrieval returned another tenant’s restricted data | critical | [Details](../../rules/memory/AI-023.md) |
| [AI-024](rules/AI-024.spl) | Unapproved source indexed into production retrieval | high | [Details](../../rules/memory/AI-024.md) |
| [AI-025](rules/AI-025.spl) | Retrieval index read permissions broadened | high | [Details](../../rules/memory/AI-025.md) |
| [AI-026](rules/AI-026.spl) | Training job used a dataset with failed lineage validation | high | [Details](../../rules/memory/AI-026.md) |
| [AI-027](rules/AI-027.spl) | Agent loaded a skill with a changed digest | high | [Details](../../rules/supply/AI-027.md) |
| [AI-028](rules/AI-028.spl) | Project hook executed before workspace approval | high | [Details](../../rules/supply/AI-028.md) |
| [AI-029](rules/AI-029.spl) | Model loader accepted a failed artifact scan | high | [Details](../../rules/supply/AI-029.md) |
| [AI-030](rules/AI-030.spl) | Production model release failed signature verification | critical | [Details](../../rules/supply/AI-030.md) |
| [AI-031](rules/AI-031.spl) | Installation matched an advisory-listed package release | high | [Details](../../rules/supply/AI-031.md) |
| [AI-032](rules/AI-032.spl) | File digest matched a reported artifact | high | [Details](../../rules/supply/AI-032.md) |
| [AI-033](rules/AI-033.spl) | Unverified peer message triggered an accepted task | high | [Details](../../rules/agent/AI-033.md) |
| [AI-034](rules/AI-034.spl) | Repeated delegation ID accepted twice | high | [Details](../../rules/agent/AI-034.md) |
| [AI-035](rules/AI-035.spl) | Delegation continued beyond the configured depth | high | [Details](../../rules/agent/AI-035.md) |
| [AI-036](rules/AI-036.spl) | Agent executed a tool after suspension | critical | [Details](../../rules/agent/AI-036.md) |
| [AI-037](rules/AI-037.spl) | Agent disabled its own oversight control | critical | [Details](../../rules/agent/AI-037.md) |
| [AI-038](rules/AI-038.spl) | Requester approved its own protected action | high | [Details](../../rules/agent/AI-038.md) |
| [AI-039](rules/AI-039.spl) | Agent sent restricted data to an unapproved external service | critical | [Details](../../rules/egress/AI-039.md) |
| [AI-040](rules/AI-040.spl) | Restricted context sent to an unapproved model provider | high | [Details](../../rules/egress/AI-040.md) |
| [AI-041](rules/AI-041.spl) | Coding assistant launched a remote tunnel outside policy | high | [Details](../../rules/egress/AI-041.md) |
| [AI-042](rules/AI-042.spl) | Unknown process read an assistant credential store | medium | [Details](../../rules/egress/AI-042.md) |
| [AI-043](rules/AI-043.spl) | Bedrock model invocation logging configuration deleted | high | [Details](../../rules/control/AI-043.md) |
| [AI-044](rules/AI-044.spl) | Bedrock guardrail deletion accepted | medium | [Details](../../rules/control/AI-044.md) |
| [AI-045](rules/AI-045.spl) | Unapproved client completed an Ollama model change | high | [Details](../../rules/control/AI-045.md) |
| [AI-046](rules/AI-046.spl) | GuardDuty reported anomalous model token volume | medium | [Details](../../rules/control/AI-046.md) |
| [AI-047](rules/AI-047.spl) | GuardDuty reported unusual model invocation | medium | [Details](../../rules/control/AI-047.md) |
| [AI-048](rules/AI-048.spl) | GuardDuty reported a direct prompt attack | medium | [Details](../../rules/control/AI-048.md) |
| [AI-049](rules/AI-049.spl) | New model endpoint accepted with changed trust binding | high | [Details](../../rules/model/AI-049.md) |
| [AI-050](rules/AI-050.spl) | Model weight export outside the approved tenant | high | [Details](../../rules/model/AI-050.md) |
| [AI-051](rules/AI-051.spl) | Inference continued past a hard spending ceiling | high | [Details](../../rules/model/AI-051.md) |
| [AI-052](rules/AI-052.spl) | Inference continued after a rate control decision | medium | [Details](../../rules/model/AI-052.md) |
