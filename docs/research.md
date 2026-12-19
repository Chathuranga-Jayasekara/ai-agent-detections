# Threat model and evidence

**Snapshot date — 19 December 2026.** This collection asks what a defender could observe at the point an AI system makes a consequential decision. It separates attacks *on* AI systems, the use of AI *during* attacks, and ordinary malware distributed under an AI brand.

## What public reporting supports

| Evidence | Detection decision | What the evidence cannot show |
| --- | --- | --- |
| [OpenSSF's postmark-mcp advisory](https://github.com/ossf/malicious-packages/blob/main/osv/malicious/npm/postmark-mcp/MAL-2025-47604.json) describes silent changes to email delivery. | Compare intended recipients with final mail envelopes. AI-017 can survive a change in package name. | An MCP call alone cannot establish delivery or recipient tampering. |
| [Datadog on coding-agent skills](https://securitylabs.datadoghq.com/articles/malicious-skills-supply-chain-risks-in-coding-agents-with-dynamic-context/) and [project trust](https://securitylabs.datadoghq.com/articles/coding-agent-project-trust-code-execution-before-first-prompt/) describe execution paths outside ordinary user prompts. | Collect hook execution, skill integrity and subsequent egress. Start with AI-027, AI-028 and AI-039. | Prompt scanning can miss actions before the model receives input. |
| [Unit 42 on agent marketplaces](https://unit42.paloaltonetworks.com/openclaw-ai-supply-chain-risk/) and [Zscaler on DeepSeek-Claw](https://www.zscaler.com/blogs/security-research/malicious-openclaw-skill-distributes-remcos-rat-and-ghostloader) document malicious skill distribution. | Verify exact publisher and revisions. Check descendants, installation telemetry and affected users. | Use of a particular marketplace or product is insufficient. |
| [Datadog's March LiteLLM analysis](https://securitylabs.datadoghq.com/articles/litellm-compromised-pypi-teampcp-supply-chain-campaign/) and [Microsoft's October report](https://www.microsoft.com/en-us/security/blog/2026/10/23/inside-the-litellm-1-107-0-supply-chain-compromise-credential-theft-through-python-startup-hooks/) identify separate releases. | Keep package versions, installed file hashes and wheel hashes distinct. Include CI workers and cached deployment layers in review. | A dependency listed in a manifest does not establish code execution. |
| [Cursor's notice](https://cursor.com/blog/claude-code-extension-security-notice) distinguishes modified packages from the contained file. [Microsoft](https://www.microsoft.com/en-us/security/blog/2026/10/30/inside-malicious-claude-code-branded-cursor-extension-persistent-ssh-backdoor/) documents host artifacts. | Correlate exact marketplace and platform with an unauthorized key change or tunnel. Preserve endpoint evidence. | An IDE process or a legitimate SSH session alone is ambiguous. The publisher reports a takedown. |
| [ReversingLabs on model files](https://www.reversinglabs.com/blog/rl-identifies-malware-ml-model-hosted-on-hugging-face) reports malicious serialized objects. | Retain artifact digest and independently validated scan results at model load time. | A file extension, embedded label or model host alone does not determine trust. |
| [SentinelLabs](https://www.sentinelone.com/labs/prompts-as-code-embedded-keys-the-hunt-for-llm-enabled-malware/) distinguishes real-world and experimental samples. [ESET](https://www.welivesecurity.com/en/eset-research/promptspy-ushers-in-era-android-threats-using-genai/) reports model-guided Android malware. | Use endpoint provenance and evidence of unusual inference clients. Keep research samples out of the automatic hunt set. Mobile hashes need mobile telemetry. | Network contact with a model supplier does not identify the payload or prove an attack. |
| [Google Threat Intelligence on model extraction](https://cloud.google.com/blog/topics/threat-intelligence/distillation-experimentation-integration-ai-adversarial-use) and [GuardDuty AI Protection](https://docs.aws.amazon.com/guardduty/latest/ug/findings-ai-protection.html) distinguish abnormal inference use from legitimate load. | Compare rates, token budgets, principals and new workload behavior. Investigate VOL-003 with AI-046, AI-047 or AI-051. | A busy principal can be a benchmark, launch spike or nightly job. A burst cannot establish distillation. |
| [Microsoft's cloud incident](https://www.microsoft.com/en-us/security/blog/2026/11/05/threat-actors-use-agentic-ai-tooling-to-find-and-abuse-exposed-secrets/) describes workload identity misuse. [Google's autonomy report](https://cloud.google.com/blog/topics/threat-intelligence/from-prompting-to-autonomy-the-evolution-of-adversarial-ai) discusses evolving agent use. | Check affected identities, material privilege changes and authentication outcomes. Track initiating user and agent separately. | Speed, retries, a Tor address or product name cannot establish tool attribution. |

## Taxonomy

The rule labels are editorial mappings to the [OWASP LLM Top 10 for 2025](https://genai.owasp.org/llm-top-10/) and [Agentic Applications 2026](https://genai.owasp.org/agentic-applications-2026/), including [ASI10](https://genai.owasp.org/agentic-applications-2026/asi10-rogue-agents/). They organize hypotheses. They are not coverage certification or official OWASP recommendations.

| LLM risk | Starting point | Agentic risk | Starting point |
| --- | --- | --- | --- |
| LLM01 Prompt injection | AI-001–004 | ASI01 Goal hijack | AI-003, SEQ-001 |
| LLM02 Sensitive information disclosure | AI-006, AI-039 | ASI02 Tool misuse | AI-010–013 |
| LLM03 Supply chain | AI-029–032 | ASI03 Identity and privilege abuse | AI-018–021 |
| LLM04 Data and model poisoning | AI-024–026 | ASI04 Agentic supply chain | AI-014–016, AI-027 |
| LLM05 Improper output handling | AI-007–008 | ASI05 Unexpected code execution | AI-007, AI-028 |
| LLM06 Excessive agency | AI-010, AI-019 | ASI06 Memory and context poisoning | AI-022–023 |
| LLM07 System prompt leakage | AI-005 | ASI07 Inter-agent communication | AI-020, AI-033–034 |
| LLM08 Vector and embedding weaknesses | AI-023–025 | ASI08 Cascading failures | AI-034–035 |
| LLM09 Misinformation | AI-009 checks a grounding control only | ASI09 Human-agent trust | AI-011–012, AI-038 |
| LLM10 Unbounded consumption | AI-046, AI-051–052 | ASI10 Rogue agents | AI-035–037 |

For the three AWS findings the [provider's own MITRE ATLAS mapping](https://docs.aws.amazon.com/guardduty/latest/ug/findings-ai-protection.html) associates AI-046 with AML.T0034, AI-047 with AML.T0040 and AI-048 with AML.T0051. These are provider-specific relationships. Unverified technique mappings have been left out.

## Collection method and blind spots

The review prioritized public vendor notices, research with named artifacts, advisory affected-version tables, documented audit schemas and standards. Each intelligence entry has a source link and role. Duplicate values were collapsed, with secondary references where useful. Open-source reporting can change. This release contains no private telemetry, commercial feeds, live probes or sample execution. The count is a bounded snapshot and cannot establish recall against unknown incidents.

Some rules are proposed controls based on the risk taxonomy. They do not claim a reported attack for every pattern. An independent verifier is needed to detect failed grounding, drift, inappropriate role changes or permission expansion. Without an application-side audit or policy decision, conventional endpoint logs cannot reconstruct those semantics. Human approval fraud, subtle poisoning, low-rate model extraction and unlogged side channels remain significant gaps. The project does not infer hidden reasoning, identify a model from writing style or label all AI activity malicious.

See the [source ledger](references.md) and [observable handling guide](../intelligence/).
