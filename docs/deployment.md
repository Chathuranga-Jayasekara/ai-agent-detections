# Deployment and tuning

## Start small

Pick one event rule and identify a source that records the required facts. If that producer does not exist, begin with the [source-specific hunts](../native/). The normalized files are useful only after a trusted collector produces the [documented fields](telemetry.md).

1. In a development index replay one matching and one nonmatching record. Compare parsed names, casing, type and event time. Confirm the detector can see the correct tenant's data.
2. Check an absent optional field, an explicitly denied operation, and an approved maintenance change. Log collection outages separately. If a rule expects a mismatch, missing data should never satisfy it.
3. Backtest a representative business cycle including batch jobs, maintenance and security exercises. Measure unique affected identities, confirmed findings and analyst volume. Tune using the narrowest stable owner, service, environment and expiry.
4. Enable a small subset in observation mode. Deduplicate overlapping windows by organization, rule and event ID. Route severity to the owning team. No automated suspension or network blocking is included.
5. For production record data owner, version, query hash, deployment scope, exclusions, review date and rollback procedure. Keep previous configuration snapshots. Disable the specific rule and restore its prior query if alert quality degrades.

### Microsoft Sentinel

Create an [Azure Monitor custom table](https://learn.microsoft.com/en-us/azure/azure-monitor/logs/create-custom-table) named `AIEvents_CL` using the [column manifest](../schemas/sentinel-columns.json). It is a column list, not a complete ingestion deployment. Configure your data collection rule and identity with local access boundaries. Derive `TimeGenerated` from `ai_ts` at ingestion. Do not append legacy type suffixes to the specified column names.

```kusto
AIEvents_CL
| where TimeGenerated > ago(24h)
| summarize events=count(), actors=dcount(ai_actor), missingRun=countif(isempty(ai_run)),
    oldest=min(TimeGenerated), newest=max(TimeGenerated) by ai_source, ai_schema
```

Test an [individual query](../platforms/sentinel/rules/AI-010.kql). If mappings are correct, review [the scheduled rule template](../platforms/sentinel/scheduled-rules.json) in an isolated resource group with Sentinel enabled. Supply workspaceName. Review ARM what-if before deployment. The template has stable resource names and can modify an earlier deployment with the same IDs. Select desired resources before use. It creates disabled scheduled-rule definitions only. Review query periods, grouping, alert details, incident behavior and entity mapping before enabling any rule. Configure entity fields for your tenant only when IDs resolve correctly. [Resource reference](https://learn.microsoft.com/en-us/azure/templates/microsoft.securityinsights/alertrules).

### Microsoft Defender XDR

Start in [the native Microsoft folder](../native/) with queries appropriate to your tables. Defender endpoint rules use a different schema from the Sentinel custom table. For a pilot try XDR-09 with a historical interval, review how often SHA256 is populated and test a lab-only copy with a known benign test digest. Restore the original list before saving. Check the alert entity and detection frequency in the portal. The aggregated HUNT queries are investigation aids. No Graph credentials, imports or automated changes are included.

### Splunk Enterprise and ES

Configure JSON extraction at one layer and ensure `_time` uses the event time. Change `index=ai_events sourcetype=ai:audit` if needed. Check duplicate multivalue fields. Run one [SPL file](../platforms/splunk/rules/AI-014.spl) in Search, then copy selected stanzas from [savedsearches.conf](../platforms/splunk/savedsearches.conf) into a dedicated test app. Never overwrite an existing configuration. Verify effective settings, access and schedule before enabling. The saved searches have no response action. ES correlation search metadata and risk objects are site-specific. For ordered pairs restrict the time range before sorting and check row and streamstats limits.

### Elastic Security, OpenSearch and Wazuh

- Elastic and OpenSearch require exact keyword fields. Review the [example index template](../schemas/index-template.json) for naming conflicts before indexing. Add a real @timestamp. Do not change a live mapping blindly. Elastic [individual query-rule bodies](../platforms/elastic/rules/) are for the [create rule API](https://www.elastic.co/docs/api/kibana/operation/operation-createrule). The NDJSON bundle is a trial import candidate, with no saved object export metadata. Check your Kibana version and validate per-rule import results. Rules are disabled by default. Choose one route.
- OpenSearch files are search request bodies. Add a bounded time filter under bool.filter, define a monitor schedule and select a trigger only after the query matches expected fixtures.
- Wazuh XML targets 4.x deployments using the JSON decoder. Inspect actual decoded field names. Reserve 115001–115052 or renumber consistently. Test using wazuh-logtest in a nonproduction manager. Select one file or the combined pack. Loaded XML rules can alert immediately. Multiple matching rules may be handled differently from independent SIEM searches. Confirm rule order and grouping.

### Google SecOps, QRadar and other targets

- Map the individual ai1 string attributes into UDM additional.fields, populate mandatory UDM metadata through the parser and compile a [single-event rule](../platforms/google-secops/rules/AI-010.yaral). Confirm the expected string values in UDM search first. Test rule behavior with multi-valued data. Each event should have one value per predicate.
- For QRadar extract and optimize custom properties, then run AQL on a short window. Translate confirmed conditions into the local rule engine and test offenses separately.
- Each remaining folder documents the expected data source and artifact type. Many are filters or hunts requiring an alert schedule, threshold and routing policy. [Full coverage matrix](coverage.md).

### Time and deduplication

The scheduled examples evaluate ten minutes every five minutes. Deduplicate overlapping results before paging. Revisit for collection lag. Sequences and volume hunts are separate files and have no preconfigured deployment schedule. Set a lookback covering their longest window plus schedule interval and source lag. Ordered pairs require distinct source events. Count multiple signals about a single incident appropriately.

### Incident walkthrough

For a flagged context event followed by a protected tool action, retrieve the immutable record references for both events. Verify actual document revision, signed approval state, tool identity and target receipt. Decide whether the effect was authorized. If unexpected, preserve evidence and have the authorized owner pause the affected integration. Identify other runs referencing that revision. Validate recovery with a controlled benign request before restoring service.
