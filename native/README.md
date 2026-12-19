# Hunts for existing data sources

These **28 files** use product fields or common data models. They are independent of the ai1 table. The queries are original, experimental hypotheses. Start in hunt mode. A positive result is a lead.

## Microsoft Defender XDR

Use **Advanced Hunting** with a short historical window first. Validate the exact supported ActionType values and field availability in your tenant. The ten XDR queries retain Timestamp, DeviceId and ReportId from one source record, making them candidates for evaluation as scheduled endpoint custom detections. Map DeviceId to the impacted device, choose an appropriate frequency and review event counts before saving. Review the [custom detection requirements](https://learn.microsoft.com/en-us/defender-xdr/custom-detection-rules), licensing and permissions. No Defender rule is installed by this repository.

| Query | Signal | Investigation and limits |
| --- | --- | --- |
| [XDR-01](defender-xdr/XDR-01.kql) | Python startup artifacts associated with LiteLLM incidents | Verify site-packages location, distribution metadata and digest. Common package names can collide. |
| [XDR-02](defender-xdr/XDR-02.kql) | An IDE or assistant writes SSH authorization or a reported launch item | Confirm the user and compare the authorized public key fingerprint with inventory. Legitimate remote development is common. |
| [XDR-03](defender-xdr/XDR-03.kql) | Direct SSH forwarding child of a development client | Check destination and remote IDE profiles. Indirect launches and alternate argument forms may be missed. |
| [XDR-04](defender-xdr/XDR-04.kql) | Office or script host writes a file that changes an assistant's behavior | Check project and deployment tooling. The file name alone cannot establish the assistant used it. |
| [XDR-05](defender-xdr/XDR-05.kql) | Unusual Windows process connects to selected inference hosts | Legitimate services. Confirm parent, signer and approved automation. URL visibility and proxy routing affect coverage. |
| [XDR-06](defender-xdr/XDR-06.kql) | Unusual process contacts port 11434 | Verify service identity. Port number alone cannot identify Ollama. Localhost and VM traffic may be invisible. |
| [XDR-07](defender-xdr/XDR-07.kql) | Cursor extension file under two reported version prefixes | Confirm the exact version and distribution platform, then compare SHA-256. A prefix can match a longer version. |
| [XDR-08](defender-xdr/XDR-08.kql) | Runtime command line mentions one of three reported MCP packages | Determine exact release using the lockfile or build inventory. This can match benign audit activity. |
| [XDR-09](defender-xdr/XDR-09.kql) | File event SHA-256 in the 49-entry hunt list | Investigate on-disk presence and execution separately. Many systems have incomplete SHA-256 coverage. |
| [XDR-10](defender-xdr/XDR-10.kql) | Process event SHA-256 in the same hunt list | Review ActionType, signer and lineage. Archive digests rarely match a running process. |
| [HUNT-01](defender-xdr/HUNT-01.kql) | Agent 365 tool call or tool diversity burst in one trace | Uses Fabric action names in CloudAppEvents. Approximate counts and fixed windows are screening signals. Check for normal fan-out. |
| [HUNT-02](defender-xdr/HUNT-02.kql) | Published and active agent with MCP servers and an explicitly empty guardrail array | Posture review. Requires AgentsInfo and array-shaped fields. Missing metadata is excluded. Platform controls may apply elsewhere. |
| [HUNT-03](defender-xdr/HUNT-03.kql) | Developer client child connects to a metadata address within five minutes | Joins DeviceId and process start key on Windows. Confirm intended workload identity activity. No conclusion about returned data. |

The last three are investigation queries. Consult [Agent 365 event documentation](https://learn.microsoft.com/en-us/fabric/data-science/fabric-data-agent-agent-365-observability), [AgentsInfo](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-agentsinfo-table) and the [table references](../docs/references.md). Event collection varies by product, tenant, OS, license and retention. Avoid returning unredacted command lines and tool arguments.

## Cloud and identity

| Queries | Required telemetry | Interpretation |
| --- | --- | --- |
| [Sentinel AWS-01](sentinel/AWS-01.kql) · [Splunk AWS-01](splunk/AWS-01.spl) · [CloudWatch AWS-01](cloudwatch/AWS-01.txt) | CloudTrail management events, correctly separated per record | Successful-looking Bedrock guardrail or logging changes. Verify actual state and version before escalation. |
| [Splunk AWS-02](splunk/AWS-02.spl) | Parsed aws:cloudtrail records with eventID, eventType and identity fields | Five-minute burst over multiple source addresses. Check NAT, workload scaling and per-role baselines. Stream completion records are excluded. |
| [CloudWatch AWS-02](cloudwatch/AWS-02.txt) | EventBridge GuardDuty finding envelopes routed to logs | Reports three AI Protection finding types. Inspect the individual guardrail action. A finding may describe prevented activity. |
| [Sentinel ENTRA-01](sentinel/ENTRA-01.kql) | AADServicePrincipalSignInLogs | Compares historical IPs from [Microsoft reporting](https://www.microsoft.com/en-us/security/blog/2026/11/05/threat-actors-use-agentic-ai-tooling-to-find-and-abuse-exposed-secrets/). One was a Tor exit. Change the seven-day range to match the case. For retrospective review only. |
| [Sentinel ENTRA-02](sentinel/ENTRA-02.kql) | Same table with numeric Entra failure codes in ResultType | Failure cluster followed by success for a principal from the same IP. Check credential rotation. Some connectors emit only textual outcomes and require a different field. This pattern cannot identify AI tooling. |
| [Splunk EDR-01](splunk/EDR-01.spl) | Local EDR JSON with SHA256, host and FileName | Replace the example sourcetype ai:edr. Same exact hunt set as XDR-09. |

### Windows Sigma and Elastic

| File | Data source | Tuning |
| --- | --- | --- |
| [WIN-01](sigma-windows/WIN-01.yml) · [END-02](elastic/END-02.kql) | File creation or file change | Review Office and script host writes to agent configuration. Validate the initiating process field in ECS. |
| [WIN-02](sigma-windows/WIN-02.yml) | Process creation | Check authorized developer SSH workflows. The option match includes false positives. |
| [WIN-03](sigma-windows/WIN-03.yml) | Outbound connection | Investigate unexpected processes using the default local inference port. |
| [WIN-04](sigma-windows/WIN-04.yml) | File creation | Correlate Python startup artifacts with package installations. |
| [WIN-05](sigma-windows/WIN-05.yml) | Process creation | Confirm actual MCP release and provenance. |
| [END-01](elastic/END-01.eql) | ECS process and network events | Requires stable process.entity_id and host.id across both streams. Confirm that cloud metadata access was outside policy. |

Windows Sigma uses standard logsource categories. For [Sysmon](https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon), check collection for event IDs 1, 3 and 11, including command lines and relevant file paths. File creation telemetry cannot establish a successful read. Network events can be disabled or filtered. Elastic END-02 uses Kibana Query Language, which differs from Microsoft's Kusto Query Language. Adjust case normalization to match your index.
