# Volume hunts

These starting thresholds are illustrative. Group by organization, actor, source and UTC-aligned fixed window. Count distinct event IDs, including only records that meet every criterion in [the specifications](volume.json). Boundary splits can hide a burst. A hit can reflect many separate runs. Volume alone cannot establish intent, theft or model extraction.

Measure normal distributions per workload and environment before enabling an alert. Set a time range covering the complete bucket plus ingestion lag and deduplicate on the four grouping keys. Large batch actors need separate thresholds. Distinguish a single shield finding per user request from multiple document findings. Do not emit a separate invocation for every streamed token.

| ID | Behavior | At least | Seconds | Queries | Investigation |
| --- | --- | --- | --- | --- | --- |
| VOL-001 | Repeated user prompt injection findings | 8 | 300 | [sql](../platforms/sql/volume/VOL-001.sql) · [sentinel](../platforms/sentinel/volume/VOL-001.kql) · [splunk](../platforms/splunk/volume/VOL-001.spl) | Check the user and classifier versions. Group known evaluations separately. |
| VOL-002 | Denied tool call burst | 20 | 300 | [sql](../platforms/sql/volume/VOL-002.sql) · [sentinel](../platforms/sentinel/volume/VOL-002.kql) · [splunk](../platforms/splunk/volume/VOL-002.spl) | Check permission drift or an agent retrying a rejected operation. Confirm whether any action succeeded. |
| VOL-003 | High model request volume | 300 | 300 | [sql](../platforms/sql/volume/VOL-003.sql) · [sentinel](../platforms/sentinel/volume/VOL-003.kql) · [splunk](../platforms/splunk/volume/VOL-003.spl) | Separate service accounts, batch workloads and model evaluations. Check token totals, input diversity and model owners before treating this as possible extraction. |
| VOL-004 | Unusually frequent delegations | 40 | 60 | [sql](../platforms/sql/volume/VOL-004.sql) · [sentinel](../platforms/sentinel/volume/VOL-004.kql) · [splunk](../platforms/splunk/volume/VOL-004.spl) | Reconstruct parent runs. Check for cycles and compare breadth with the expected workflow graph. |
| VOL-005 | Repeated retrieval of restricted material | 80 | 300 | [sql](../platforms/sql/volume/VOL-005.sql) · [sentinel](../platforms/sentinel/volume/VOL-005.kql) · [splunk](../platforms/splunk/volume/VOL-005.spl) | Check document diversity and subsequent destinations. A nightly indexing process can create this pattern. |
