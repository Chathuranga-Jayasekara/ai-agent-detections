# Platform support

Each row covers the same single-event catalog. SQL, Splunk and Sentinel also include [five volume hunts](../rules/volume.md). A filter, query, or rule written in a vendor language still needs data mapping. All remote engines are untested. SQL ran locally on SQLite. The [native hunts](../native/) have separate dependencies.

| Target | Delivery | Events | Sequences | Requirements | Reference |
| --- | --- | --- | --- | --- | --- |
| [Sigma](../platforms/sigma/) | rule | 52 | — | Custom product ai_audit and service normalized. Supply an index and field pipeline before conversion. | [sigma2](https://sigmahq.io/sigma-specification/specification/sigma-rules-specification.html) |
| [Microsoft Sentinel](../platforms/sentinel/) | query + ARM | 52 | 8 | Create AIEvents_CL and map ai_ts to TimeGenerated. The ARM bundle defaults to disabled. | [arm](https://learn.microsoft.com/en-us/azure/templates/microsoft.securityinsights/alertrules) |
| [Splunk Enterprise / ES](../platforms/splunk/) | query + saved search | 52 | 8 | Use index ai_events, sourcetype ai:audit, JSON extraction and event-time parsing. The saved searches are disabled. | [spl](https://help.splunk.com/en/splunk-enterprise/alert-and-respond/alerting-manual/10.4/manual-alert-configuration-with-.conf-files/configure-alerts-in-savedsearches.conf) |
| [Elastic Security](../platforms/elastic/) | rule payload | 52 | — | Map fields as keyword in ai-events-* with @timestamp. Use the detection rules API or trial import. | [elastic_1](https://www.elastic.co/docs/api/kibana/operation/operation-createrule) |
| [OpenSearch](../platforms/opensearch/) | search body | 52 | — | Use exact keyword mapping and supply an index and time filter in the monitor. | [open_1](https://docs.opensearch.org/latest/query-dsl/compound/bool/) |
| [Google Security Operations](../platforms/google-secops/) | YARA-L 2 rule | 52 | — | Map every predicate into UDM additional.fields as a string. Verify parser output before compiling. | [yadditional](https://docs.cloud.google.com/chronicle/docs/investigation/search-syntax-reference?hl=en) |
| [Wazuh 4.x XML](../platforms/wazuh/) | rule | 52 | — | Use the JSON decoder with unprefixed fields and reserve custom IDs 115001–115052. Load the bundle or selected files once. | [waz](https://documentation.wazuh.com/current/user-manual/ruleset/ruleset-xml-syntax/rules.html) |
| [IBM QRadar](../platforms/qradar/) | hunt | 52 | — | Define and optimize custom event properties with exact ai_ names. The final ten minutes are selected. Use CRE for continuous alerting. | [qradar](https://www.ibm.com/docs/en/qradar-on-cloud?topic=structure-quotation-marks) |
| [Cortex XSIAM / XDR](../platforms/cortex/) | hunt | 52 | — | Create the ai_events_raw dataset and expose the fields to XQL. Select the time range in the UI. | [cortex](https://docs-cortex.paloaltonetworks.com/r/Cortex-XSIAM/Cortex-XSIAM-3.x-Documentation/XQL-language-features?contentId=yAHnZk5BohFbqoFZb75xTw) |
| [CrowdStrike Falcon LogScale / Next-Gen SIEM](../platforms/crowdstrike/) | hunt | 52 | — | Select the correct repository with parsed fields. Adjacent filters are joined by pipeline stages. | [crowd](https://library.humio.com/crowdstrike-query-language/syntax.html) |
| [Rapid7 InsightIDR](../platforms/rapid7/) | hunt | 52 | — | Use a JSON log set with extracted top-level keys. Check property names before creating an alert. | [leql](https://docs.rapid7.com/insightidr/example-queries/) |
| [Sumo Logic](../platforms/sumo-logic/) | hunt | 52 | — | Set _sourceCategory to ai/audit and send one JSON event per line. Validate json auto extraction. | [sumo_1](https://www.sumologic.com/help/docs/search/search-query-language/search-operators/where/) |
| [Graylog](../platforms/graylog/) | filter | 52 | — | Use parsed unprefixed keyword fields in the appropriate stream and attach the filter to an event definition. | [gray](https://go2docs.graylog.org/current/making_sense_of_your_log_data/search_syntax_reference.htm) |
| [Datadog Cloud SIEM](../platforms/datadog/) | filter | 52 | — | Parse attributes at the event root. Apply a log detection rule with count above zero and test group-by settings. | [datadog](https://docs.datadoghq.com/logs/explorer/search_syntax/) |
| [DataSet / SentinelOne legacy PowerQuery](../platforms/dataset/) | hunt | 52 | — | Use DataSet field syntax with parsed attributes. This targets the legacy dialect. Check your tenant search editor. | [pw](https://support.dataset.com/hc/en-us/articles/360058669834-PowerQueries-Best-Practices) |
| [AWS CloudWatch Logs Insights](../platforms/cloudwatch/) | hunt | 52 | — | Select the JSON log groups and a limited time window. Ensure the fields are discovered. | [awslog](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CWL_QuerySyntax.html) |
| [Google Cloud Logging](../platforms/cloud-logging/) | filter | 52 | — | Write structured logs with ai_ fields under jsonPayload. Check scope before defining a log alert. | [logs](https://docs.cloud.google.com/logging/docs/view/logging-query-language) |
| [Grafana Loki](../platforms/loki/) | filter | 52 | — | Use job label ai-audit, JSON lines and no conflicting ai_ stream labels. Wrap in a time-window count for a Grafana alert. | [lq](https://grafana.com/docs/loki/latest/query/log_queries/) |
| [Coralogix DataPrime](../platforms/coralogix/) | hunt | 52 | — | Use a logs source with parsed event fields in $d. Test field type coercion. | [corf](https://coralogix.com/docs/dataprime/language-reference/commands-reference/filter/) |
| [Dynatrace Grail](../platforms/dynatrace/) | hunt | 52 | — | Select a time window with parsed top-level log attributes. | [dql](https://docs.dynatrace.com/docs/platform/grail/dynatrace-query-language/dql-guide) |
| [Axiom](../platforms/axiom/) | hunt | 52 | — | Set dataset ai-events with parsed event columns. | [axiom](https://axiom.co/docs/apl/tabular-operators/where-operator) |
| [SQL / security lake](../platforms/sql/) | hunt | 52 | 8 | Provide a time-bounded ai_events table or view. Tested on SQLite. Adapt catalog and partitions for your engine. | [sql](https://docs.snowflake.com/en/en/sql-reference/constructs/join) |

## Porting to other systems

The [catalog](../rules/detections.json) is authoritative. For each event rule require every match field to equal its scalar value on one event. Missing fields fail closed for matching. Choose string equality on exact fields. Map the event to the correct source before applying the predicate.

| Destination | Practical route | Verification required |
| --- | --- | --- |
| FortiSIEM, Logpoint, ArcSight ESM | Map the JSON fields in the local parser and reconstruct each selection in the rule editor. Use Sigma only where a compatible converter exists. | Verify the parsed values and rule compiler for your installed release. |
| LogRhythm SIEM | Start from the [Graylog filters](../platforms/graylog/) as Lucene examples. Replace field names and use the local search syntax. | [Search reference](https://docs.logrhythm.com/lrsiem/docs/lucene-search-syntax). Confirm field availability before relying on the query. |
| Exabeam, Securonix, Trellix, NetWitness and other SIEMs | Use the same-event predicates in the Markdown cards and the exact sequence conditions. Route matched event IDs from the local evaluator if your SIEM cannot express the join. | No vendor import file supplied. Rehearse complete and missing-field cases. |
| BigQuery, Athena, Snowflake, Databricks, ClickHouse | Start from the SQL folder with a normalized view, integer UTC seconds and a partition filter. | Check time limits, equality, nulls and join costs in that engine. |

These are porting suggestions. They do not establish tested product coverage.
