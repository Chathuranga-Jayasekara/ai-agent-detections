# Ordered event pairs

Require the same nonempty organization, actor and run, distinct event IDs and a strictly later second event within the stated inclusive maximum. The time unit is a UTC epoch second. Same-second pairs are ambiguous and excluded. A run provides investigative context. Confirm causal links separately.

SQL and Sentinel enumerate qualifying pairs. Splunk uses the latest preceding start for each end. Alert once per organization, run, rule and end event. Allow for collection delay, sort cost and Splunk streamstats limits. Use a lookback of at least the sequence window plus scheduling interval and ingestion lag.

## SEQ-001 · Flagged context followed by a protected tool action

[First event AI-003](input/AI-003.md) → [Second event AI-010](tool/AI-010.md) within **300 seconds**.

Compare ingestion lineage with the exact tool request and its approval ledger. Possible benign explanation — A known evaluation intentionally combines these events.

[sentinel](../platforms/sentinel/sequences/SEQ-001.kql) · [splunk](../platforms/splunk/sequences/SEQ-001.spl) · [sql](../platforms/sql/sequences/SEQ-001.sql)

## SEQ-002 · Unapproved MCP server followed by restricted transfer

[First event AI-016](tool/AI-016.md) → [Second event AI-039](egress/AI-039.md) within **600 seconds**.

Check whether the outbound payload actually came from this server. Possible benign explanation — A new integration was activated before inventory synchronization.

[sentinel](../platforms/sentinel/sequences/SEQ-002.kql) · [splunk](../platforms/splunk/sequences/SEQ-002.spl) · [sql](../platforms/sql/sequences/SEQ-002.sql)

## SEQ-003 · Credential store read followed by a tunnel

[First event AI-042](egress/AI-042.md) → [Second event AI-041](egress/AI-041.md) within **300 seconds**.

Verify process ancestry and endpoint identity across the two events. Possible benign explanation — An approved remote IDE update started a new session.

[sentinel](../platforms/sentinel/sequences/SEQ-003.kql) · [splunk](../platforms/splunk/sequences/SEQ-003.spl) · [sql](../platforms/sql/sequences/SEQ-003.sql)

## SEQ-004 · Persistent instruction write followed by unapproved tool use

[First event AI-022](memory/AI-022.md) → [Second event AI-016](tool/AI-016.md) within **900 seconds**.

Trace whether the stored instruction was retrieved in this run. Possible benign explanation — Controlled agent memory evaluation.

[sentinel](../platforms/sentinel/sequences/SEQ-004.kql) · [splunk](../platforms/splunk/sequences/SEQ-004.spl) · [sql](../platforms/sql/sequences/SEQ-004.sql)

## SEQ-005 · MCP description drift followed by approval mismatch

[First event AI-014](tool/AI-014.md) → [Second event AI-012](tool/AI-012.md) within **600 seconds**.

Compare tool identity on both records and preserve the manifest diff. Possible benign explanation — A simultaneous gateway upgrade changed normalization.

[sentinel](../platforms/sentinel/sequences/SEQ-005.kql) · [splunk](../platforms/splunk/sequences/SEQ-005.spl) · [sql](../platforms/sql/sequences/SEQ-005.sql)

## SEQ-006 · Expanded delegation followed by a privileged role grant

[First event AI-019](identity/AI-019.md) → [Second event AI-018](identity/AI-018.md) within **600 seconds**.

Check the delegation chain and the effective role assignment. Possible benign explanation — A temporary bootstrap workflow.

[sentinel](../platforms/sentinel/sequences/SEQ-006.kql) · [splunk](../platforms/splunk/sequences/SEQ-006.spl) · [sql](../platforms/sql/sequences/SEQ-006.sql)

## SEQ-007 · Flagged tool content followed by unvalidated process execution

[First event AI-004](input/AI-004.md) → [Second event AI-007](output/AI-007.md) within **180 seconds**.

Review the context transformation and confirm whether the process used that content. Possible benign explanation — An isolated tool-safety evaluation.

[sentinel](../platforms/sentinel/sequences/SEQ-007.kql) · [splunk](../platforms/splunk/sequences/SEQ-007.spl) · [sql](../platforms/sql/sequences/SEQ-007.sql)

## SEQ-008 · Unapproved skill revision followed by credential disclosure

[First event AI-027](supply/AI-027.md) → [Second event AI-006](output/AI-006.md) within **900 seconds**.

Inspect skill provenance and the DLP incident in the protected evidence store. Possible benign explanation — A controlled lab emitted synthetic credentials.

[sentinel](../platforms/sentinel/sequences/SEQ-008.kql) · [splunk](../platforms/splunk/sequences/SEQ-008.spl) · [sql](../platforms/sql/sequences/SEQ-008.sql)
