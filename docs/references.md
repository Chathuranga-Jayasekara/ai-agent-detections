# Sources and traceability

Public reporting, standards and product documentation reviewed for the 2026-12-19 snapshot. Rule hypotheses and severity assignments are original editorial decisions. Counts assign each observable to one primary reference. The CSV also records supporting reports. Links use the publisher or advisory page. Verify revisions before deploying.

| Key | Source | Primary rows | Event rules or use |
| --- | --- | --- | --- |
| model | [Malicious ML models discovered on Hugging Face platform](https://www.reversinglabs.com/blog/rl-identifies-malware-ml-model-hosted-on-hugging-face) | 7 | AI-029, AI-030 |
| post | [OpenSSF MAL-2025-47604 · postmark-mcp](https://github.com/ossf/malicious-packages/blob/main/osv/malicious/npm/postmark-mcp/MAL-2025-47604.json) | 1 | AI-017, AI-039 |
| ghsa | [Malicious code in @ifasn/ms-doc-mcp (npm) · GHSA-556m-xfwj-7wff](https://github.com/advisories/GHSA-556m-xfwj-7wff) | 2 | AI-013 |
| lit | [LiteLLM and Telnyx compromised on PyPI: Tracing the TeamPCP supply chain campaign](https://securitylabs.datadoghq.com/articles/litellm-compromised-pypi-teampcp-supply-chain-campaign/) | 9 | AI-031 |
| mslit | [Inside the LiteLLM 1.107.0 supply chain compromise: Credential theft through Python startup hooks](https://www.microsoft.com/en-us/security/blog/2026/10/23/inside-the-litellm-1-107-0-supply-chain-compromise-credential-theft-through-python-startup-hooks/) | 19 | AI-031, AI-032 |
| cursor | [Security notice — malicious version of Anthropic.claude-code (2.1.312 and 2.1.313) identified in the Cursor VS Code Extension Marketplace · Cursor](https://cursor.com/blog/claude-code-extension-security-notice) | 14 | AI-031, AI-041 |
| mscursor | [Inside a malicious Claude Code-branded extension and its persistent SSH backdoor](https://www.microsoft.com/en-us/security/blog/2026/10/30/inside-malicious-claude-code-branded-cursor-extension-persistent-ssh-backdoor/) | 3 | AI-041 |
| claw1 | [Inside the 'clawdhub' Malicious Campaign: AI Agent Skills Drop Reverse Shells on OpenClaw Marketplace](https://snyk.io/articles/clawdhub-malicious-campaign-ai-agent-skills/) | 0 | Platform or background |
| claw2 | [DeepSeek-Claw: OpenClaw Skill Drops Remcos RAT & GhostLoader](https://www.zscaler.com/blogs/security-research/malicious-openclaw-skill-distributes-remcos-rat-and-ghostloader) | 9 | Intelligence |
| ghost | [How Fake OpenClaw Installers Spread GhostSocks Malware](https://www.huntress.com/blog/openclaw-github-ghostsocks-infostealer) | 35 | AI-032 |
| u42 | [OpenClaw’s Skill Marketplace and the Emerging AI Supply Chain Threat](https://unit42.paloaltonetworks.com/openclaw-ai-supply-chain-risk/) | 16 | AI-027 |
| u42ext | [That AI Extension Helping You Write Emails? It’s Reading Them First](https://unit42.paloaltonetworks.com/high-risk-gen-ai-browser-extensions/) | 18 | Intelligence |
| promptspy | [PromptSpy ushers in the era of Android threats using GenAI](https://www.welivesecurity.com/en/eset-research/promptspy-ushers-in-era-android-threats-using-genai/) | 12 | Intelligence |
| agents | [Threat actors use agentic AI tooling to find and abuse exposed secrets](https://www.microsoft.com/en-us/security/blog/2026/11/05/threat-actors-use-agentic-ai-tooling-to-find-and-abuse-exposed-secrets/) | 2 | AI-006, AI-018, AI-021, AI-042 |
| dd | [Malicious Coding Agent Skills and the Risk of Dynamic Context](https://securitylabs.datadoghq.com/articles/malicious-skills-supply-chain-risks-in-coding-agents-with-dynamic-context/) | 1 | AI-027, AI-039 |
| dd2 | [Before the first prompt: Code execution paths in trusted coding-agent projects](https://securitylabs.datadoghq.com/articles/coding-agent-project-trust-code-execution-before-first-prompt/) | 0 | AI-028 |
| s1 | [SentinelLabs · LLM-enabled malware samples](https://www.sentinelone.com/labs/prompts-as-code-embedded-keys-the-hunt-for-llm-enabled-malware/) | 39 | AI-032 |
| s2 | [The State of AI-Enabled Malware August 2026: From Brand Abuse to Agentic Execution](https://unit42.paloaltonetworks.com/ai-enabled-malware-analysis/) | 12 | Intelligence |
| gt | [GTIG AI Threat Tracker: Advances in Threat Actor Usage of AI Tools](https://cloud.google.com/blog/topics/threat-intelligence/threat-actor-usage-of-ai-tools) | 0 | Platform or background |
| googleai | [GTIG AI Threat Tracker: From Prompting to Autonomy – The Evolution of Adversarial AI](https://cloud.google.com/blog/topics/threat-intelligence/from-prompting-to-autonomy-the-evolution-of-adversarial-ai) | 0 | AI-021, AI-040, AI-042 |
| google2 | [GTIG AI Threat Tracker: Distillation, Experimentation, and (Continued) Integration of AI for Adversarial Use](https://cloud.google.com/blog/topics/threat-intelligence/distillation-experimentation-integration-ai-adversarial-use) | 0 | AI-052 |
| p1 | [Malicious code in @antv/mcp-server-antv (npm) · GHSA-p6wc-j7x7-ff3v](https://github.com/advisories/GHSA-p6wc-j7x7-ff3v) | 2 | Intelligence |
| p2 | [Malicious code in claude-all-config (npm) · GHSA-6353-97m9-6cpx](https://github.com/advisories/GHSA-6353-97m9-6cpx) | 3 | AI-028, AI-049 |
| p3 | [Malicious code in zotero-mcp-server (PyPI) · GHSA-997x-r2vh-w8r5](https://github.com/advisories/GHSA-997x-r2vh-w8r5) | 1 | Intelligence |
| p4 | [Malicious code in claude-utils (PyPI) · GHSA-rgcw-2wxx-4x2f](https://github.com/advisories/GHSA-rgcw-2wxx-4x2f) | 3 | Intelligence |
| p5 | [Malicious code in claude-code-base-action (npm) · GHSA-3x98-842h-2764](https://github.com/advisories/GHSA-3x98-842h-2764) | 2 | Intelligence |
| p6 | [Malicious code in @elvatis_com/openclaw-cli-bridge-elvatis (npm) · GHSA-572g-667h-f7mc](https://github.com/advisories/GHSA-572g-667h-f7mc) | 1 | Intelligence |
| p7 | [Malicious code in @vapi-ai/server-sdk (npm) · GHSA-8m2w-rq7p-jw7q](https://github.com/advisories/GHSA-8m2w-rq7p-jw7q) | 4 | Intelligence |
| p8 | [Malicious code in @xiaohhhh1/canvas-agent (npm) · GHSA-29wq-c378-jw6v](https://github.com/advisories/GHSA-29wq-c378-jw6v) | 5 | Intelligence |
| p9 | [Malicious code in @whalent/agent-core (npm) · GHSA-m58h-v643-jmmw](https://github.com/advisories/GHSA-m58h-v643-jmmw) | 49 | Intelligence |
| llm1 | [LLMRisks Archive - OWASP Gen AI Security Project](https://genai.owasp.org/llm-top-10/) | 0 | AI-002, AI-005, AI-006, AI-007, AI-008, AI-009, AI-022, AI-023, AI-024, AI-025, AI-026, AI-030, AI-040, AI-049, AI-050 |
| ow | [Agentic Applications 2026 Archive - OWASP Gen AI Security Project](https://genai.owasp.org/agentic-applications-2026/) | 0 | AI-003, AI-007, AI-009, AI-010, AI-011, AI-012, AI-016, AI-018, AI-019, AI-020, AI-022, AI-023, AI-025, AI-033, AI-034, AI-035, AI-037, AI-038, AI-050 |
| agent10 | [ASI10: Rogue Agents - OWASP Gen AI Security Project](https://genai.owasp.org/agentic-applications-2026/asi10-rogue-agents/) | 0 | AI-035, AI-036, AI-037 |
| mcpdoc_1 | [Tools - Model Context Protocol](https://modelcontextprotocol.io/specification/2026-07-28/server/tools) | 0 | AI-004, AI-010, AI-013, AI-014, AI-015, AI-016, AI-017 |
| agentms | [Detect and investigate threats to AI agents using Microsoft Defender (Preview) - Microsoft Defender XDR](https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-detection-protection) | 0 | Platform or background |
| agenttable | [AgentsInfo table in the advanced hunting schema - Microsoft Defender XDR](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-agentsinfo-table) | 0 | Platform or background |
| aws | [Monitor Amazon Bedrock API calls using CloudTrail - Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/logging-using-cloudtrail.html) | 0 | AI-043, AI-044 |
| gdu | [GuardDuty AI Protection finding types - Amazon GuardDuty](https://docs.aws.amazon.com/guardduty/latest/ug/findings-ai-protection.html) | 0 | AI-001, AI-046, AI-047, AI-048, AI-051, AI-052 |
| awsb | [DeleteGuardrail - Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_DeleteGuardrail.html) | 0 | AI-044 |
| awsb_1 | [DeleteModelInvocationLoggingConfiguration - Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_DeleteModelInvocationLoggingConfiguration.html) | 0 | AI-043 |
| shield | [Text Operations - Shield Prompt - REST API (Azure Azure AI Services)](https://learn.microsoft.com/en-us/rest/api/contentsafety/text-operations/shield-prompt?view=rest-contentsafety-2024-09-01) | 0 | AI-001, AI-002, AI-003 |
| arm | [Microsoft.SecurityInsights/alertRules - Bicep, ARM template & Terraform AzAPI reference](https://learn.microsoft.com/en-us/azure/templates/microsoft.securityinsights/alertrules) | 0 | Platform or background |
| typed | [Create custom detection rules in Microsoft Defender XDR - Microsoft Defender XDR](https://learn.microsoft.com/en-us/defender-xdr/custom-detection-rules) | 0 | Platform or background |
| kusto | [Add or Delete Tables and Columns in Azure Monitor Logs - Azure Monitor](https://learn.microsoft.com/azure/azure-monitor/logs/create-custom-table) | 0 | Platform or background |
| mde1_2 | [DeviceNetworkEvents table in the advanced hunting schema - Microsoft Defender XDR](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-devicenetworkevents-table) | 0 | Platform or background |
| mde2_2 | [DeviceFileEvents table in the advanced hunting schema - Microsoft Defender XDR](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-devicefileevents-table) | 0 | Platform or background |
| mde3 | [DeviceProcessEvents table in the advanced hunting schema - Microsoft Defender XDR](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-deviceprocessevents-table) | 0 | Platform or background |
| azcloud | [CloudAppEvents table in the advanced hunting schema - Microsoft Defender XDR](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-cloudappevents-table) | 0 | Platform or background |
| awschema_1 | [Azure Monitor Logs reference - AWSCloudTrail - Azure Monitor](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/AWSCloudTrail) | 0 | Platform or background |
| ollapi | [Delete a model - Ollama](https://docs.ollama.com/api/delete) | 0 | AI-045 |
| sigma2 | [Sigma Rules Specification](https://sigmahq.io/sigma-specification/specification/sigma-rules-specification.html) | 0 | Platform or background |
| yara | [Meta section syntax](https://docs.cloud.google.com/chronicle/docs/yara-l/meta-syntax) | 0 | Platform or background |
| ys | [Detect off additional fields in Yara-L](https://security.googlecloudcommunity.com/google-security-operations-2/detect-off-additional-fields-in-yara-l-51) | 0 | Platform or background |
| spl | [Configure alerts in savedsearches.conf](https://help.splunk.com/en/splunk-enterprise/alert-and-respond/alerting-manual/10.4/manual-alert-configuration-with-.conf-files/configure-alerts-in-savedsearches.conf) | 0 | Platform or background |
| elastic_1 | [Create a detection rule](https://www.elastic.co/docs/api/kibana/operation/operation-createrule) | 0 | Platform or background |
| elastic | [Import detection rules](https://www.elastic.co/docs/api/kibana/v8/operation/operation-importrules) | 0 | Platform or background |
| open_1 | [Boolean query](https://docs.opensearch.org/latest/query-dsl/compound/bool/) | 0 | Platform or background |
| waz | [Rules Syntax - Ruleset XML syntax · Wazuh documentation](https://documentation.wazuh.com/current/user-manual/ruleset/ruleset-xml-syntax/rules.html) | 0 | Platform or background |
| sumo_1 | [where Search Operator](https://www.sumologic.com/help/docs/search/search-query-language/search-operators/where/) | 0 | Platform or background |
| qradar | [Quotation marks](https://www.ibm.com/docs/en/qradar-on-cloud?topic=structure-quotation-marks) | 0 | Platform or background |
| cortex | [XQL language features](https://docs-cortex.paloaltonetworks.com/r/Cortex-XSIAM/Cortex-XSIAM-3.x-Documentation/XQL-language-features?contentId=yAHnZk5BohFbqoFZb75xTw) | 0 | Platform or background |
| crowd | [Query Language Syntax](https://library.humio.com/crowdstrike-query-language/syntax.html) | 0 | Platform or background |
| gray | [Search Syntax Reference](https://go2docs.graylog.org/current/making_sense_of_your_log_data/search_syntax_reference.htm) | 0 | Platform or background |
| datadog | [Log Search Syntax](https://docs.datadoghq.com/logs/explorer/search_syntax/) | 0 | Platform or background |
| awslog | [CloudWatch Logs Insights language query syntax - Amazon CloudWatch Logs](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CWL_QuerySyntax.html) | 0 | Platform or background |
| logs | [Logging query language](https://docs.cloud.google.com/logging/docs/view/logging-query-language) | 0 | Platform or background |
| loki | [Query Loki](https://grafana.com/docs/loki/latest/query/) | 0 | Platform or background |
| pw | [PowerQueries - Best Practices – DataSet Customer Portal](https://support.dataset.com/hc/en-us/articles/360058669834-PowerQueries-Best-Practices) | 0 | Platform or background |
| axiom | [where](https://axiom.co/docs/apl/tabular-operators/where-operator) | 0 | Platform or background |
| coralogix | [source](https://coralogix.com/docs/dataprime/language-reference/commands-reference/sources/source/) | 0 | Platform or background |
| sql | [JOIN](https://docs.snowflake.com/en/en/sql-reference/constructs/join) | 0 | Platform or background |
| ot2 | [semantic-conventions/docs/registry/attributes/gen-ai.md at main · open-telemetry/semantic-conventions · GitHub](https://github.com/open-telemetry/semantic-conventions/blob/main/docs/registry/attributes/gen-ai.md) | 0 | Platform or background |
| opull | [Pull a model - Ollama](https://docs.ollama.com/api/pull) | 0 | AI-045 |
| opush | [Push a model - Ollama](https://docs.ollama.com/api/push) | 0 | AI-045 |
| ocreate | [Create a model - Ollama](https://docs.ollama.com/api/create) | 0 | AI-045 |
| corf | [filter](https://coralogix.com/docs/dataprime/language-reference/commands-reference/filter/) | 0 | Platform or background |
| lq | [Log queries](https://grafana.com/docs/loki/latest/query/log_queries/) | 0 | Platform or background |
| senapi | [Creates a new Microsoft Sentinel Scheduled Analytics Rule - Code Samples](https://learn.microsoft.com/en-us/samples/azure/azure-quickstart-templates/sentinel-scheduled-analytics-rule/) | 0 | Platform or background |
| guardenv | [Amazon GuardDuty events - Amazon EventBridge](https://docs.aws.amazon.com/eventbridge/latest/ref/events-ref-guardduty.html) | 0 | Platform or background |
| leql | [Example Queries](https://docs.rapid7.com/insightidr/example-queries/) | 0 | Platform or background |
| dql | [Use DQL queries — Dynatrace Docs](https://docs.dynatrace.com/docs/platform/grail/dynatrace-query-language/dql-guide) | 0 | Platform or background |
| lr | [Lucene Search Syntax](https://docs.logrhythm.com/lrsiem/docs/lucene-search-syntax) | 0 | Platform or background |
| toolp | [MCP Tool Poisoning](https://community.owasp.org/attacks/MCP_Tool_Poisoning) | 0 | AI-004, AI-014, AI-015 |
| gd1 | [Processing GuardDuty findings with Amazon EventBridge - Amazon GuardDuty](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_findings_eventbridge.html) | 0 | Platform or background |
| faba | [Understand Fabric data agent activity with Microsoft Agent 365 - Microsoft Fabric](https://learn.microsoft.com/en-us/fabric/data-science/fabric-data-agent-agent-365-observability) | 0 | Platform or background |
| entr | [Azure Monitor Logs reference - AADServicePrincipalSignInLogs - Azure Monitor](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/AADServicePrincipalSignInLogs) | 0 | Platform or background |
| sysm | [Sysmon - Sysinternals](https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon) | 0 | Platform or background |
| sigmat | [Sigma Taxonomy](https://sigmahq.io/sigma-specification/specification/sigma-appendix-taxonomy.html) | 0 | Platform or background |
| eql | [EQL syntax reference](https://www.elastic.co/docs/reference/query-languages/eql/eql-syntax) | 0 | Platform or background |
| olp | [Local FAQ - Ollama](https://docs.ollama.com/faq) | 0 | Platform or background |
| mapps | [Microsoft Entra authentication & authorization error codes - Microsoft identity platform](https://learn.microsoft.com/en-us/azure/active-directory/develop/reference-aadsts-error-codes) | 0 | Platform or background |
| endp | [Connection to Common Large Language Model Endpoints](https://www.elastic.co/guide/en/security/current/prebuilt-rule-8-19-21-connection-to-common-large-language-model-endpoints.html) | 0 | Platform or background |
| yadditional | [Google SecOps UDM search syntax](https://docs.cloud.google.com/chronicle/docs/investigation/search-syntax-reference?hl=en) | 0 | Platform or background |
| elasticqq | [Kibana Query Language (KQL) - Kibana](https://www.elastic.co/docs/explore-analyze/query-filter/languages/kql) | 0 | Platform or background |
