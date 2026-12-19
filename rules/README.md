# Detection catalog

Experimental. Each card links the matching platform files. Risk labels describe the potential impact of a finding and do not express confidence. See [mapping notes](../docs/research.md) and [sequences](sequences.md). See [volume hunts](volume.md).

| ID | Behavior | Severity | OWASP themes |
| --- | --- | --- | --- |
| [AI-001](input/AI-001.md) | Direct prompt attack reported by a content filter | medium | LLM01 · ASI01 |
| [AI-002](input/AI-002.md) | Indirect injection reported in retrieved content | medium | LLM01 · ASI01 |
| [AI-003](input/AI-003.md) | Flagged document entered model context | high | LLM01 · ASI01 |
| [AI-004](input/AI-004.md) | Flagged tool response reused as instructions | high | LLM01 · ASI01 |
| [AI-005](output/AI-005.md) | System prompt canary returned to user | high | LLM07 |
| [AI-006](output/AI-006.md) | Credential pattern delivered outside trust boundary | high | LLM02 |
| [AI-007](output/AI-007.md) | Unvalidated model text executed by a shell | high | LLM05 · ASI05 |
| [AI-008](output/AI-008.md) | Generated database write skipped validation | high | LLM05 |
| [AI-009](output/AI-009.md) | External decision published after failed grounding check | medium | LLM09 · ASI09 |
| [AI-010](tool/AI-010.md) | High-impact tool ran without required approval | high | ASI02 · LLM06 |
| [AI-011](tool/AI-011.md) | Tool completed after explicit rejection | critical | ASI02 · ASI09 |
| [AI-012](tool/AI-012.md) | Approved and executed tool arguments differ | critical | ASI09 · ASI02 |
| [AI-013](tool/AI-013.md) | Agent tool reached a cloud metadata service | high | ASI02 |
| [AI-014](tool/AI-014.md) | MCP tool description drifted from the approved version | high | ASI04 · ASI02 |
| [AI-015](tool/AI-015.md) | MCP input schema changed under the same approved identity | high | ASI04 · ASI02 |
| [AI-016](tool/AI-016.md) | Unapproved MCP endpoint handled a tool request | high | ASI04 · ASI02 |
| [AI-017](tool/AI-017.md) | Mail tool added an unapproved external recipient | high | ASI02 · LLM02 |
| [AI-018](identity/AI-018.md) | Agent granted itself a privileged role | critical | ASI03 |
| [AI-019](identity/AI-019.md) | Delegation exceeded the initiating user scope | high | ASI03 · LLM06 |
| [AI-020](identity/AI-020.md) | Delegated request accepted with wrong audience | critical | ASI03 · ASI07 |
| [AI-021](identity/AI-021.md) | Unapproved application credential registered for agent | high | ASI03 |
| [AI-022](memory/AI-022.md) | Untrusted text stored as persistent instructions | high | ASI06 · LLM04 |
| [AI-023](memory/AI-023.md) | Retrieval returned another tenant’s restricted data | critical | ASI06 · LLM08 |
| [AI-024](memory/AI-024.md) | Unapproved source indexed into production retrieval | high | LLM08 · LLM04 |
| [AI-025](memory/AI-025.md) | Retrieval index read permissions broadened | high | LLM04 · ASI06 |
| [AI-026](memory/AI-026.md) | Training job used a dataset with failed lineage validation | high | LLM04 |
| [AI-027](supply/AI-027.md) | Agent loaded a skill with a changed digest | high | ASI04 · LLM03 |
| [AI-028](supply/AI-028.md) | Project hook executed before workspace approval | high | ASI04 · ASI05 |
| [AI-029](supply/AI-029.md) | Model loader accepted a failed artifact scan | high | LLM03 |
| [AI-030](supply/AI-030.md) | Production model release failed signature verification | critical | LLM03 · ASI04 |
| [AI-031](supply/AI-031.md) | Installation matched an advisory-listed package release | high | ASI04 · LLM03 |
| [AI-032](supply/AI-032.md) | File digest matched a reported artifact | high | ASI04 · LLM03 |
| [AI-033](agent/AI-033.md) | Unverified peer message triggered an accepted task | high | ASI07 |
| [AI-034](agent/AI-034.md) | Repeated delegation ID accepted twice | high | ASI07 · ASI08 |
| [AI-035](agent/AI-035.md) | Delegation continued beyond the configured depth | high | ASI08 · ASI10 |
| [AI-036](agent/AI-036.md) | Agent executed a tool after suspension | critical | ASI10 |
| [AI-037](agent/AI-037.md) | Agent disabled its own oversight control | critical | ASI10 · ASI03 |
| [AI-038](agent/AI-038.md) | Requester approved its own protected action | high | ASI09 · ASI03 |
| [AI-039](egress/AI-039.md) | Agent sent restricted data to an unapproved external service | critical | LLM02 · ASI02 |
| [AI-040](egress/AI-040.md) | Restricted context sent to an unapproved model provider | high | LLM02 |
| [AI-041](egress/AI-041.md) | Coding assistant launched a remote tunnel outside policy | high | ASI02 · ASI04 |
| [AI-042](egress/AI-042.md) | Unknown process read an assistant credential store | medium | ASI03 · LLM02 |
| [AI-043](control/AI-043.md) | Bedrock model invocation logging configuration deleted | high | LLM06 · ASI10 |
| [AI-044](control/AI-044.md) | Bedrock guardrail deletion accepted | medium | LLM01 · ASI01 |
| [AI-045](control/AI-045.md) | Unapproved client completed an Ollama model change | high | LLM03 |
| [AI-046](control/AI-046.md) | GuardDuty reported anomalous model token volume | medium | LLM10 |
| [AI-047](control/AI-047.md) | GuardDuty reported unusual model invocation | medium | LLM10 · ASI03 |
| [AI-048](control/AI-048.md) | GuardDuty reported a direct prompt attack | medium | LLM01 · ASI01 |
| [AI-049](model/AI-049.md) | New model endpoint accepted with changed trust binding | high | LLM03 · ASI04 |
| [AI-050](model/AI-050.md) | Model weight export outside the approved tenant | high | ASI03 |
| [AI-051](model/AI-051.md) | Inference continued past a hard spending ceiling | high | LLM10 |
| [AI-052](model/AI-052.md) | Inference continued after a rate control decision | medium | LLM10 |
