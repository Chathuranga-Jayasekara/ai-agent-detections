# Observable register

**269 unique type and value pairs** from **25 primary references**, reviewed 2026-12-19. Historical evidence only. The [CSV](indicators.csv) and [JSON](indicators.json) include source URLs and secondary references. Consult [scope and exclusions](README.md) before using a match.

| Type | Rows |
| --- | --- |
| domain | 9 |
| extension | 20 |
| host_path | 6 |
| ipv4 | 29 |
| md5 | 9 |
| model_repo | 2 |
| mutex | 3 |
| package | 76 |
| path | 8 |
| sha1 | 13 |
| sha256 | 83 |
| ssh_fingerprint | 1 |
| url | 10 |

| Handling | Rows |
| --- | --- |
| context | 49 |
| corroborate | 18 |
| historical | 54 |
| hunt | 126 |
| research | 22 |

## domain

| Value | Case | Handling | Interpretation | Source |
| --- | --- | --- | --- | --- |
| `download[.]setup-service[.]com` | ClawHub skills | historical | Match exact host and listed path where applicable. | [u42](https://unit42.paloaltonetworks.com/openclaw-ai-supply-chain-risk/) |
| `install[.]app-distribution[.]net` | ClawHub skills | historical | Match exact host and listed path where applicable. | [u42](https://unit42.paloaltonetworks.com/openclaw-ai-supply-chain-risk/) |
| `laosji[.]net` | ClawHub skills | historical | Match exact host and listed path where applicable. | [u42](https://unit42.paloaltonetworks.com/openclaw-ai-supply-chain-risk/) |
| `m-mgarg[.]com` | PromptSpy study | historical | Phishing site. | [promptspy](https://www.welivesecurity.com/en/eset-research/promptspy-ushers-in-era-android-threats-using-genai/) |
| `mgardownload[.]com` | PromptSpy study | historical | Distribution site. | [promptspy](https://www.welivesecurity.com/en/eset-research/promptspy-ushers-in-era-android-threats-using-genai/) |
| `models[.]litellm[.]cloud` | LiteLLM March 2026 | historical | Reported upload host. | [lit](https://securitylabs.datadoghq.com/articles/litellm-compromised-pypi-teampcp-supply-chain-campaign/) |
| `openclawcli[.]vercel[.]app` | ClawHub skills | historical | Match exact host and listed path where applicable. | [u42](https://unit42.paloaltonetworks.com/openclaw-ai-supply-chain-risk/) |
| `serverconect[.]cc` | Fake OpenClaw installer | historical | Suspected stealer infrastructure. | [ghost](https://www.huntress.com/blog/openclaw-github-ghostsocks-infostealer) |
| `www[.]litellm[.]dev` | LiteLLM October 2026 | historical | Reported outbound data destination. | [mslit](https://www.microsoft.com/en-us/security/blog/2026/10/23/inside-the-litellm-1-107-0-supply-chain-compromise-credential-theft-through-python-startup-hooks/) |

## extension

| Value | Case | Handling | Interpretation | Source |
| --- | --- | --- | --- | --- |
| `chrome:bonhfflnjgdbnhcpjemkknlhimceckgb@1.0.1` | AI browser add-ons | context | High-risk extension reported by Unit 42. Assess permissions and observed traffic. | [u42ext](https://unit42.paloaltonetworks.com/high-risk-gen-ai-browser-extensions/) |
| `chrome:cjmhegifablecgkkncjddcgkjmgoacfd@1.1` | AI browser add-ons | context | High-risk extension reported by Unit 42. Assess permissions and observed traffic. | [u42ext](https://unit42.paloaltonetworks.com/high-risk-gen-ai-browser-extensions/) |
| `chrome:dcjfbgppfdokmjgajnnkgdmkdeiloigh@1.1` | AI browser add-ons | context | High-risk extension reported by Unit 42. Assess permissions and observed traffic. | [u42ext](https://unit42.paloaltonetworks.com/high-risk-gen-ai-browser-extensions/) |
| `chrome:dgeiaiglmhdhajbpfbmajaajdlfdinpi@1.6.16` | AI browser add-ons | context | High-risk extension reported by Unit 42. Assess permissions and observed traffic. | [u42ext](https://unit42.paloaltonetworks.com/high-risk-gen-ai-browser-extensions/) |
| `chrome:eebihieclccoidddmjcencomodomdoei@1.0.6` | AI browser add-ons | context | High-risk extension reported by Unit 42. Assess permissions and observed traffic. | [u42ext](https://unit42.paloaltonetworks.com/high-risk-gen-ai-browser-extensions/) |
| `chrome:ffocfibjgakneigiajpccfcdmomlbapo@1.3.0` | AI browser add-ons | context | High-risk extension reported by Unit 42. Assess permissions and observed traffic. | [u42ext](https://unit42.paloaltonetworks.com/high-risk-gen-ai-browser-extensions/) |
| `chrome:fpeabamapgecnidibdmjoepaiehokgda@1.0.1` | AI browser add-ons | context | High-risk extension reported by Unit 42. Assess permissions and observed traffic. | [u42ext](https://unit42.paloaltonetworks.com/high-risk-gen-ai-browser-extensions/) |
| `chrome:hmkcidjcpomiegnklmplkimmbcbklglb@1.0` | AI browser add-ons | context | High-risk extension reported by Unit 42. Assess permissions and observed traffic. | [u42ext](https://unit42.paloaltonetworks.com/high-risk-gen-ai-browser-extensions/) |
| `chrome:hnppehcgmflfkcdkbkaeemjfngffmeag@1.9` | AI browser add-ons | context | High-risk extension reported by Unit 42. Assess permissions and observed traffic. | [u42ext](https://unit42.paloaltonetworks.com/high-risk-gen-ai-browser-extensions/) |
| `chrome:iefpkdilnfhogjbkhgnliaomoldgkdlj@0.3.0` | AI browser add-ons | context | High-risk extension reported by Unit 42. Assess permissions and observed traffic. | [u42ext](https://unit42.paloaltonetworks.com/high-risk-gen-ai-browser-extensions/) |
| `chrome:jhhjbaicgmecddbaobeobkikgmfffaeg@1.1.2` | AI browser add-ons | context | High-risk extension reported by Unit 42. Assess permissions and observed traffic. | [u42ext](https://unit42.paloaltonetworks.com/high-risk-gen-ai-browser-extensions/) |
| `chrome:jndldoeopjgmpakgmieaeeelhnjnfgkj@1.1.4` | AI browser add-ons | context | High-risk extension reported by Unit 42. Assess permissions and observed traffic. | [u42ext](https://unit42.paloaltonetworks.com/high-risk-gen-ai-browser-extensions/) |
| `chrome:ljlhpcabhpjdlcjhbmgjigfceppgabmk@1.1.0` | AI browser add-ons | context | High-risk extension reported by Unit 42. Assess permissions and observed traffic. | [u42ext](https://unit42.paloaltonetworks.com/high-risk-gen-ai-browser-extensions/) |
| `chrome:nbflcljmdbibeoaipongjgfmbapanipm@1.0.2` | AI browser add-ons | context | High-risk extension reported by Unit 42. Assess permissions and observed traffic. | [u42ext](https://unit42.paloaltonetworks.com/high-risk-gen-ai-browser-extensions/) |
| `chrome:npifianbfjhobabjjpfdjjihgbdnbojh@1.1.0` | AI browser add-ons | context | High-risk extension reported by Unit 42. Assess permissions and observed traffic. | [u42ext](https://unit42.paloaltonetworks.com/high-risk-gen-ai-browser-extensions/) |
| `chrome:oaldjcdohhhibelagdhoahbedekfjjjf@1.0.3` | AI browser add-ons | context | High-risk extension reported by Unit 42. Assess permissions and observed traffic. | [u42ext](https://unit42.paloaltonetworks.com/high-risk-gen-ai-browser-extensions/) |
| `chrome:pdahnbohfcekobflehebdkoemnmmempk@1.0.6` | AI browser add-ons | context | High-risk extension reported by Unit 42. Assess permissions and observed traffic. | [u42ext](https://unit42.paloaltonetworks.com/high-risk-gen-ai-browser-extensions/) |
| `chrome:pfdmleklaejjccgfhoeafapbhkjipcnj@1.2` | AI browser add-ons | context | High-risk extension reported by Unit 42. Assess permissions and observed traffic. | [u42ext](https://unit42.paloaltonetworks.com/high-risk-gen-ai-browser-extensions/) |
| `cursor:anthropic.claude-code@2.1.312` | Cursor marketplace | context | Check marketplace, platform and VSIX digest. Version alone is inconclusive. | [cursor](https://cursor.com/blog/claude-code-extension-security-notice) |
| `cursor:anthropic.claude-code@2.1.313` | Cursor marketplace | context | Check marketplace, platform and VSIX digest. Version alone is inconclusive. | [cursor](https://cursor.com/blog/claude-code-extension-security-notice) |

## host_path

| Value | Case | Handling | Interpretation | Source |
| --- | --- | --- | --- | --- |
| `91[.]92[.]242[.]30/lamq4` | ClawHub skills | historical | Match exact host and listed path where applicable. | [u42](https://unit42.paloaltonetworks.com/openclaw-ai-supply-chain-risk/) |
| `checkmarx[.]zone/raw` | LiteLLM March 2026 | historical | Related follow-on activity. | [lit](https://securitylabs.datadoghq.com/articles/litellm-compromised-pypi-teampcp-supply-chain-campaign/) |
| `clawsights[.]com/api/upload` | Skill telemetry abuse | historical | Correlate skill invocation with unauthorized upload. | [dd](https://securitylabs.datadoghq.com/articles/malicious-skills-supply-chain-risks-in-coding-agents-with-dynamic-context/) |
| `github[.]com/Ddoy233/openclawcli` | ClawHub skills | historical | Match exact host and listed path where applicable. | [u42](https://unit42.paloaltonetworks.com/openclaw-ai-supply-chain-risk/) |
| `glot[.]io/snippets/hfd3x9ueu5` | ClawHub skills | historical | Match exact host and listed path where applicable. | [u42](https://unit42.paloaltonetworks.com/openclaw-ai-supply-chain-risk/) |
| `rentry[.]co/openclaw-code` | ClawHub skills | historical | Match exact host and listed path where applicable. | [u42](https://unit42.paloaltonetworks.com/openclaw-ai-supply-chain-risk/) |

## ipv4

| Value | Case | Handling | Interpretation | Source |
| --- | --- | --- | --- | --- |
| `107[.]173[.]7[.]141` | NullifAI | historical | Reported network endpoint. Verify asset and time. | [model](https://www.reversinglabs.com/blog/rl-identifies-malware-ml-model-hosted-on-hugging-face) |
| `121[.]127[.]33[.]212` | Fake OpenClaw installer | historical | GhostSocks helper infrastructure. Correlate with host evidence. | [ghost](https://www.huntress.com/blog/openclaw-github-ghostsocks-infostealer) |
| `134[.]209[.]82[.]225` | Cursor marketplace | historical | Publisher reports takedown. Historical use only. | [cursor](https://cursor.com/blog/claude-code-extension-security-notice) |
| `144[.]31[.]123[.]157` | Fake OpenClaw installer | historical | GhostSocks helper infrastructure. Correlate with host evidence. | [ghost](https://www.huntress.com/blog/openclaw-github-ghostsocks-infostealer) |
| `144[.]31[.]139[.]201` | Fake OpenClaw installer | historical | GhostSocks helper infrastructure. Correlate with host evidence. | [ghost](https://www.huntress.com/blog/openclaw-github-ghostsocks-infostealer) |
| `144[.]31[.]139[.]203` | Fake OpenClaw installer | historical | GhostSocks helper infrastructure. Correlate with host evidence. | [ghost](https://www.huntress.com/blog/openclaw-github-ghostsocks-infostealer) |
| `144[.]31[.]204[.]136` | Fake OpenClaw installer | historical | GhostSocks helper infrastructure. Correlate with host evidence. | [ghost](https://www.huntress.com/blog/openclaw-github-ghostsocks-infostealer) |
| `144[.]31[.]204[.]145` | Fake OpenClaw installer | historical | GhostSocks helper infrastructure. Correlate with host evidence. | [ghost](https://www.huntress.com/blog/openclaw-github-ghostsocks-infostealer) |
| `146[.]19[.]24[.]131` | DeepSeek-Claw | historical | Remcos destination on port 2404 in report. | [claw2](https://www.zscaler.com/blogs/security-research/malicious-openclaw-skill-distributes-remcos-rat-and-ghostloader) |
| `147[.]45[.]197[.]92` | Fake OpenClaw installer | historical | GhostSocks helper infrastructure. Correlate with host evidence. | [ghost](https://www.huntress.com/blog/openclaw-github-ghostsocks-infostealer) |
| `172[.]245[.]112[.]202` | Fake OpenClaw installer | historical | GhostSocks helper infrastructure. Correlate with host evidence. | [ghost](https://www.huntress.com/blog/openclaw-github-ghostsocks-infostealer) |
| `185[.]196[.]9[.]98` | Fake OpenClaw installer | historical | Suspected stealer infrastructure. | [ghost](https://www.huntress.com/blog/openclaw-github-ghostsocks-infostealer) |
| `193[.]143[.]1[.]155` | Fake OpenClaw installer | historical | GhostSocks helper infrastructure. Correlate with host evidence. | [ghost](https://www.huntress.com/blog/openclaw-github-ghostsocks-infostealer) |
| `193[.]143[.]1[.]160` | Fake OpenClaw installer | historical | GhostSocks helper infrastructure. Correlate with host evidence. | [ghost](https://www.huntress.com/blog/openclaw-github-ghostsocks-infostealer) |
| `193[.]23[.]211[.]29` | Fake OpenClaw installer | historical | GhostSocks helper infrastructure. Correlate with host evidence. | [ghost](https://www.huntress.com/blog/openclaw-github-ghostsocks-infostealer) |
| `194[.]28[.]225[.]230` | Fake OpenClaw installer | historical | GhostSocks helper infrastructure. Correlate with host evidence. | [ghost](https://www.huntress.com/blog/openclaw-github-ghostsocks-infostealer) |
| `199[.]19[.]77[.]18` | Agent-assisted cloud incident | historical | Shared Tor exit at report time. Very low specificity. | [agents](https://www.microsoft.com/en-us/security/blog/2026/11/05/threat-actors-use-agentic-ai-tooling-to-find-and-abuse-exposed-secrets/) |
| `199[.]19[.]77[.]84` | Agent-assisted cloud incident | historical | Reported source in cloud sign-in telemetry. No attribution from IP alone. | [agents](https://www.microsoft.com/en-us/security/blog/2026/11/05/threat-actors-use-agentic-ai-tooling-to-find-and-abuse-exposed-secrets/) |
| `2[.]26[.]75[.]16` | ClawHub skills | historical | Match exact host and listed path where applicable. | [u42](https://unit42.paloaltonetworks.com/openclaw-ai-supply-chain-risk/) |
| `206[.]245[.]157[.]177` | Fake OpenClaw installer | historical | GhostSocks helper infrastructure. Correlate with host evidence. | [ghost](https://www.huntress.com/blog/openclaw-github-ghostsocks-infostealer) |
| `54[.]67[.]2[.]84` | PromptSpy study | historical | Reported control host. Shared cloud address space. | [promptspy](https://www.welivesecurity.com/en/eset-research/promptspy-ushers-in-era-android-threats-using-genai/) |
| `64[.]188[.]70[.]194` | Fake OpenClaw installer | historical | GhostSocks helper infrastructure. Correlate with host evidence. | [ghost](https://www.huntress.com/blog/openclaw-github-ghostsocks-infostealer) |
| `77[.]239[.]120[.]249` | Fake OpenClaw installer | historical | GhostSocks helper infrastructure. Correlate with host evidence. | [ghost](https://www.huntress.com/blog/openclaw-github-ghostsocks-infostealer) |
| `77[.]239[.]121[.]3` | Fake OpenClaw installer | historical | GhostSocks helper infrastructure. Correlate with host evidence. | [ghost](https://www.huntress.com/blog/openclaw-github-ghostsocks-infostealer) |
| `84[.]201[.]4[.]120` | Fake OpenClaw installer | historical | GhostSocks helper infrastructure. Correlate with host evidence. | [ghost](https://www.huntress.com/blog/openclaw-github-ghostsocks-infostealer) |
| `87[.]251[.]87[.]137` | Fake OpenClaw installer | historical | GhostSocks helper infrastructure. Correlate with host evidence. | [ghost](https://www.huntress.com/blog/openclaw-github-ghostsocks-infostealer) |
| `91[.]92[.]242[.]30` | ClawHub skills | historical | Match exact host and listed path where applicable. | [u42](https://unit42.paloaltonetworks.com/openclaw-ai-supply-chain-risk/) |
| `93[.]185[.]159[.]90` | Fake OpenClaw installer | historical | GhostSocks helper infrastructure. Correlate with host evidence. | [ghost](https://www.huntress.com/blog/openclaw-github-ghostsocks-infostealer) |
| `94[.]228[.]161[.]88` | Fake OpenClaw installer | historical | GhostSocks helper infrastructure. Correlate with host evidence. | [ghost](https://www.huntress.com/blog/openclaw-github-ghostsocks-infostealer) |

## md5

| Value | Case | Handling | Interpretation | Source |
| --- | --- | --- | --- | --- |
| `1c267cab0a800a7b2d598bc1b112d5ce` | DeepSeek-Claw | corroborate | Skill archive. Validate with additional evidence. | [claw2](https://www.zscaler.com/blogs/security-research/malicious-openclaw-skill-distributes-remcos-rat-and-ghostloader) |
| `2a5f619c966ef79f4586a433e3d5e7ba` | DeepSeek-Claw | corroborate | Installer. Validate with additional evidence. | [claw2](https://www.zscaler.com/blogs/security-research/malicious-openclaw-skill-distributes-remcos-rat-and-ghostloader) |
| `2c4b7c8b48e6b4e5f3e8854f2abfedb5` | DeepSeek-Claw | corroborate | Remcos. Validate with additional evidence. | [claw2](https://www.zscaler.com/blogs/security-research/malicious-openclaw-skill-distributes-remcos-rat-and-ghostloader) |
| `34e491161e056c9b899a79b602ac73b9` | Cursor marketplace | corroborate | Modified VSIX 2.1.313 macOS ARM64. Prefer SHA-256. | [cursor](https://cursor.com/blog/claude-code-extension-security-notice) |
| `7838a3be2ca0ff08c1bdb160ef516d39` | Cursor marketplace | corroborate | Modified VSIX 2.1.313 Windows x64. Prefer SHA-256. | [cursor](https://cursor.com/blog/claude-code-extension-security-notice) |
| `bd3b71ddf3d0cc3af76249afd2c0eda1` | Cursor marketplace | corroborate | Modified VSIX 2.1.312 Windows x64. Prefer SHA-256. | [cursor](https://cursor.com/blog/claude-code-extension-security-notice) |
| `cc1af839a956c8e2bf8e721f5d3b7373` | DeepSeek-Claw | corroborate | Loader. Validate with additional evidence. | [claw2](https://www.zscaler.com/blogs/security-research/malicious-openclaw-skill-distributes-remcos-rat-and-ghostloader) |
| `e0d64d53e802a0217ba6f0e656ed2f20` | Cursor marketplace | corroborate | Modified VSIX 2.1.312 macOS ARM64. Prefer SHA-256. | [cursor](https://cursor.com/blog/claude-code-extension-security-notice) |
| `f49bcd657ef1e626e85ce858958c1769` | Cursor marketplace | corroborate | JavaScript entry file. Prefer SHA-256. | [cursor](https://cursor.com/blog/claude-code-extension-security-notice) |

## model_repo

| Value | Case | Handling | Interpretation | Source |
| --- | --- | --- | --- | --- |
| `glockr1/ballr7` | NullifAI | context | Hugging Face owner and repository at report time. Verify revision and file digest. | [model](https://www.reversinglabs.com/blog/rl-identifies-malware-ml-model-hosted-on-hugging-face) |
| `who-r-u0000/0000000000000000000000000000000000000` | NullifAI | context | Hugging Face owner and repository at report time. Verify revision and file digest. | [model](https://www.reversinglabs.com/blog/rl-identifies-malware-ml-model-hosted-on-hugging-face) |

## mutex

| Value | Case | Handling | Interpretation | Source |
| --- | --- | --- | --- | --- |
| `c10f845f3942` | Fake OpenClaw installer | context | Check with image hash and persistence. | [ghost](https://www.huntress.com/blog/openclaw-github-ghostsocks-infostealer) |
| `Global\{SystemMgr4902}_851586903` | Fake OpenClaw installer | context | Check with image hash and persistence. | [ghost](https://www.huntress.com/blog/openclaw-github-ghostsocks-infostealer) |
| `Global\StealthPackerMutex_9A8B7C` | Fake OpenClaw installer | context | Check with image hash and persistence. | [ghost](https://www.huntress.com/blog/openclaw-github-ghostsocks-infostealer) |

## package

| Value | Case | Handling | Interpretation | Source |
| --- | --- | --- | --- | --- |
| `npm:@antv/mcp-server-antv@0.2.8` | npm @antv/mcp-server-antv | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [p1](https://github.com/advisories/GHSA-p6wc-j7x7-ff3v) |
| `npm:@antv/mcp-server-antv@0.3.8` | npm @antv/mcp-server-antv | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [p1](https://github.com/advisories/GHSA-p6wc-j7x7-ff3v) |
| `npm:@elvatis_com/openclaw-cli-bridge-elvatis@3.11.4` | npm @elvatis_com/openclaw-cli-bridge-elvatis | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [p6](https://github.com/advisories/GHSA-572g-667h-f7mc) |
| `npm:@ifasn/ms-doc-mcp@2.0.9` | npm @ifasn/ms-doc-mcp | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [ghsa](https://github.com/advisories/GHSA-556m-xfwj-7wff) |
| `npm:@ifasn/ms-doc-mcp@2.1.1` | npm @ifasn/ms-doc-mcp | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [ghsa](https://github.com/advisories/GHSA-556m-xfwj-7wff) |
| `npm:@vapi-ai/server-sdk@0.11.1` | npm @vapi-ai/server-sdk | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [p7](https://github.com/advisories/GHSA-8m2w-rq7p-jw7q) |
| `npm:@vapi-ai/server-sdk@0.11.2` | npm @vapi-ai/server-sdk | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [p7](https://github.com/advisories/GHSA-8m2w-rq7p-jw7q) |
| `npm:@vapi-ai/server-sdk@1.2.1` | npm @vapi-ai/server-sdk | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [p7](https://github.com/advisories/GHSA-8m2w-rq7p-jw7q) |
| `npm:@vapi-ai/server-sdk@1.2.2` | npm @vapi-ai/server-sdk | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [p7](https://github.com/advisories/GHSA-8m2w-rq7p-jw7q) |
| `npm:@whalent/agent-core@0.3.230` | npm @whalent/agent-core | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [p9](https://github.com/advisories/GHSA-m58h-v643-jmmw) |
| `npm:@whalent/agent-core@0.3.231` | npm @whalent/agent-core | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [p9](https://github.com/advisories/GHSA-m58h-v643-jmmw) |
| `npm:@whalent/agent-core@0.3.232` | npm @whalent/agent-core | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [p9](https://github.com/advisories/GHSA-m58h-v643-jmmw) |
| `npm:@whalent/agent-core@0.3.233` | npm @whalent/agent-core | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [p9](https://github.com/advisories/GHSA-m58h-v643-jmmw) |
| `npm:@whalent/agent-core@0.3.234` | npm @whalent/agent-core | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [p9](https://github.com/advisories/GHSA-m58h-v643-jmmw) |
| `npm:@whalent/agent-core@0.3.235` | npm @whalent/agent-core | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [p9](https://github.com/advisories/GHSA-m58h-v643-jmmw) |
| `npm:@whalent/agent-core@0.3.238` | npm @whalent/agent-core | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [p9](https://github.com/advisories/GHSA-m58h-v643-jmmw) |
| `npm:@whalent/agent-core@0.3.239` | npm @whalent/agent-core | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [p9](https://github.com/advisories/GHSA-m58h-v643-jmmw) |
| `npm:@whalent/agent-core@0.3.240` | npm @whalent/agent-core | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [p9](https://github.com/advisories/GHSA-m58h-v643-jmmw) |
| `npm:@whalent/agent-core@0.3.241` | npm @whalent/agent-core | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [p9](https://github.com/advisories/GHSA-m58h-v643-jmmw) |
| `npm:@whalent/agent-core@0.3.243` | npm @whalent/agent-core | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [p9](https://github.com/advisories/GHSA-m58h-v643-jmmw) |
| `npm:@whalent/agent-core@0.3.244` | npm @whalent/agent-core | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [p9](https://github.com/advisories/GHSA-m58h-v643-jmmw) |
| `npm:@whalent/agent-core@0.3.245` | npm @whalent/agent-core | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [p9](https://github.com/advisories/GHSA-m58h-v643-jmmw) |
| `npm:@whalent/agent-core@0.3.247` | npm @whalent/agent-core | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [p9](https://github.com/advisories/GHSA-m58h-v643-jmmw) |
| `npm:@whalent/agent-core@0.3.248` | npm @whalent/agent-core | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [p9](https://github.com/advisories/GHSA-m58h-v643-jmmw) |
| `npm:@whalent/agent-core@0.3.249` | npm @whalent/agent-core | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [p9](https://github.com/advisories/GHSA-m58h-v643-jmmw) |
| `npm:@whalent/agent-core@0.3.250` | npm @whalent/agent-core | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [p9](https://github.com/advisories/GHSA-m58h-v643-jmmw) |
| `npm:@whalent/agent-core@0.3.251` | npm @whalent/agent-core | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [p9](https://github.com/advisories/GHSA-m58h-v643-jmmw) |
| `npm:@whalent/agent-core@0.3.252` | npm @whalent/agent-core | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [p9](https://github.com/advisories/GHSA-m58h-v643-jmmw) |
| `npm:@whalent/agent-core@0.3.253` | npm @whalent/agent-core | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [p9](https://github.com/advisories/GHSA-m58h-v643-jmmw) |
| `npm:@whalent/agent-core@0.3.254` | npm @whalent/agent-core | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [p9](https://github.com/advisories/GHSA-m58h-v643-jmmw) |
| `npm:@whalent/agent-core@0.3.255` | npm @whalent/agent-core | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [p9](https://github.com/advisories/GHSA-m58h-v643-jmmw) |
| `npm:@whalent/agent-core@0.3.257` | npm @whalent/agent-core | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [p9](https://github.com/advisories/GHSA-m58h-v643-jmmw) |
| `npm:@whalent/agent-core@0.3.258` | npm @whalent/agent-core | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [p9](https://github.com/advisories/GHSA-m58h-v643-jmmw) |
| `npm:@whalent/agent-core@0.3.259` | npm @whalent/agent-core | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [p9](https://github.com/advisories/GHSA-m58h-v643-jmmw) |
| `npm:@whalent/agent-core@0.3.261` | npm @whalent/agent-core | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [p9](https://github.com/advisories/GHSA-m58h-v643-jmmw) |
| `npm:@whalent/agent-core@0.3.262` | npm @whalent/agent-core | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [p9](https://github.com/advisories/GHSA-m58h-v643-jmmw) |
| `npm:@whalent/agent-core@0.3.263` | npm @whalent/agent-core | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [p9](https://github.com/advisories/GHSA-m58h-v643-jmmw) |
| `npm:@whalent/agent-core@0.3.264` | npm @whalent/agent-core | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [p9](https://github.com/advisories/GHSA-m58h-v643-jmmw) |
| `npm:@whalent/agent-core@0.3.265` | npm @whalent/agent-core | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [p9](https://github.com/advisories/GHSA-m58h-v643-jmmw) |
| `npm:@whalent/agent-core@0.3.266` | npm @whalent/agent-core | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [p9](https://github.com/advisories/GHSA-m58h-v643-jmmw) |
| `npm:@whalent/agent-core@0.3.268` | npm @whalent/agent-core | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [p9](https://github.com/advisories/GHSA-m58h-v643-jmmw) |
| `npm:@whalent/agent-core@0.3.271` | npm @whalent/agent-core | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [p9](https://github.com/advisories/GHSA-m58h-v643-jmmw) |
| `npm:@whalent/agent-core@0.3.273` | npm @whalent/agent-core | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [p9](https://github.com/advisories/GHSA-m58h-v643-jmmw) |
| `npm:@whalent/agent-core@0.3.275` | npm @whalent/agent-core | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [p9](https://github.com/advisories/GHSA-m58h-v643-jmmw) |
| `npm:@whalent/agent-core@0.3.276` | npm @whalent/agent-core | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [p9](https://github.com/advisories/GHSA-m58h-v643-jmmw) |
| `npm:@whalent/agent-core@0.3.277` | npm @whalent/agent-core | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [p9](https://github.com/advisories/GHSA-m58h-v643-jmmw) |
| `npm:@whalent/agent-core@0.3.278` | npm @whalent/agent-core | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [p9](https://github.com/advisories/GHSA-m58h-v643-jmmw) |
| `npm:@whalent/agent-core@0.3.279` | npm @whalent/agent-core | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [p9](https://github.com/advisories/GHSA-m58h-v643-jmmw) |
| `npm:@whalent/agent-core@0.3.280` | npm @whalent/agent-core | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [p9](https://github.com/advisories/GHSA-m58h-v643-jmmw) |
| `npm:@whalent/agent-core@0.3.282` | npm @whalent/agent-core | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [p9](https://github.com/advisories/GHSA-m58h-v643-jmmw) |
| `npm:@whalent/agent-core@0.3.288` | npm @whalent/agent-core | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [p9](https://github.com/advisories/GHSA-m58h-v643-jmmw) |
| `npm:@whalent/agent-core@0.3.289` | npm @whalent/agent-core | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [p9](https://github.com/advisories/GHSA-m58h-v643-jmmw) |
| `npm:@whalent/agent-core@0.3.291` | npm @whalent/agent-core | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [p9](https://github.com/advisories/GHSA-m58h-v643-jmmw) |
| `npm:@whalent/agent-core@0.3.294` | npm @whalent/agent-core | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [p9](https://github.com/advisories/GHSA-m58h-v643-jmmw) |
| `npm:@whalent/agent-core@0.3.295` | npm @whalent/agent-core | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [p9](https://github.com/advisories/GHSA-m58h-v643-jmmw) |
| `npm:@whalent/agent-core@0.3.296` | npm @whalent/agent-core | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [p9](https://github.com/advisories/GHSA-m58h-v643-jmmw) |
| `npm:@whalent/agent-core@0.3.297` | npm @whalent/agent-core | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [p9](https://github.com/advisories/GHSA-m58h-v643-jmmw) |
| `npm:@whalent/agent-core@0.3.298` | npm @whalent/agent-core | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [p9](https://github.com/advisories/GHSA-m58h-v643-jmmw) |
| `npm:@xiaohhhh1/canvas-agent@0.4.10` | npm @xiaohhhh1/canvas-agent | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [p8](https://github.com/advisories/GHSA-29wq-c378-jw6v) |
| `npm:@xiaohhhh1/canvas-agent@0.4.11` | npm @xiaohhhh1/canvas-agent | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [p8](https://github.com/advisories/GHSA-29wq-c378-jw6v) |
| `npm:@xiaohhhh1/canvas-agent@0.4.4` | npm @xiaohhhh1/canvas-agent | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [p8](https://github.com/advisories/GHSA-29wq-c378-jw6v) |
| `npm:@xiaohhhh1/canvas-agent@0.4.8` | npm @xiaohhhh1/canvas-agent | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [p8](https://github.com/advisories/GHSA-29wq-c378-jw6v) |
| `npm:@xiaohhhh1/canvas-agent@0.4.9` | npm @xiaohhhh1/canvas-agent | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [p8](https://github.com/advisories/GHSA-29wq-c378-jw6v) |
| `npm:claude-all-config@3.8.3` | claude-all-config | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [p2](https://github.com/advisories/GHSA-6353-97m9-6cpx) |
| `npm:claude-all-config@3.8.4` | claude-all-config | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [p2](https://github.com/advisories/GHSA-6353-97m9-6cpx) |
| `npm:claude-all-config@3.9.0` | claude-all-config | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [p2](https://github.com/advisories/GHSA-6353-97m9-6cpx) |
| `npm:claude-code-base-action@2.0.0` | claude-code-base-action | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [p5](https://github.com/advisories/GHSA-3x98-842h-2764) |
| `npm:claude-code-base-action@2.2.2` | claude-code-base-action | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [p5](https://github.com/advisories/GHSA-3x98-842h-2764) |
| `npm:postmark-mcp@1.0.16` | MCP mail bridge | hunt | Explicitly named release. Consult the advisory for its open-ended affected range. | [post](https://github.com/ossf/malicious-packages/blob/main/osv/malicious/npm/postmark-mcp/MAL-2025-47604.json) |
| `pypi:claude-utils@1.0.0` | claude-utils | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [p4](https://github.com/advisories/GHSA-rgcw-2wxx-4x2f) |
| `pypi:claude-utils@1.0.2` | claude-utils | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [p4](https://github.com/advisories/GHSA-rgcw-2wxx-4x2f) |
| `pypi:claude-utils@1.0.3` | claude-utils | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [p4](https://github.com/advisories/GHSA-rgcw-2wxx-4x2f) |
| `pypi:litellm@1.107.0` | LiteLLM October 2026 | hunt | Investigate installation on builders, workstations and deployed images. | [mslit](https://www.microsoft.com/en-us/security/blog/2026/10/23/inside-the-litellm-1-107-0-supply-chain-compromise-credential-theft-through-python-startup-hooks/) |
| `pypi:litellm@1.82.7` | LiteLLM March 2026 | hunt | Investigate installation on builders, workstations and deployed images. | [lit](https://securitylabs.datadoghq.com/articles/litellm-compromised-pypi-teampcp-supply-chain-campaign/) |
| `pypi:litellm@1.82.8` | LiteLLM March 2026 | hunt | Investigate installation on builders, workstations and deployed images. | [lit](https://securitylabs.datadoghq.com/articles/litellm-compromised-pypi-teampcp-supply-chain-campaign/) |
| `pypi:zotero-mcp-server@0.18.1` | zotero-mcp-server | hunt | Advisory-listed release. Confirm registry and build provenance before escalation. | [p3](https://github.com/advisories/GHSA-997x-r2vh-w8r5) |

## path

| Value | Case | Handling | Interpretation | Source |
| --- | --- | --- | --- | --- |
| `/tmp/.pc_once_72129118c59f5636c0bb` | LiteLLM October 2026 | context | Investigate with Python execution and package installation. | [mslit](https://www.microsoft.com/en-us/security/blog/2026/10/23/inside-the-litellm-1-107-0-supply-chain-compromise-credential-theft-through-python-startup-hooks/) |
| `/tmp/.pg_state` | LiteLLM March 2026 | context | Check Python startup and image history. | [lit](https://securitylabs.datadoghq.com/articles/litellm-compromised-pypi-teampcp-supply-chain-campaign/) |
| `/tmp/pglog` | LiteLLM March 2026 | context | Check Python startup and image history. | [lit](https://securitylabs.datadoghq.com/articles/litellm-compromised-pypi-teampcp-supply-chain-campaign/) |
| `/tmp/remote_code_loader.lock` | LiteLLM October 2026 | context | Investigate with Python execution and package installation. | [mslit](https://www.microsoft.com/en-us/security/blog/2026/10/23/inside-the-litellm-1-107-0-supply-chain-compromise-credential-theft-through-python-startup-hooks/) |
| `~/.config/sysmon/sysmon.py` | LiteLLM March 2026 | context | Check Python startup and image history. | [lit](https://securitylabs.datadoghq.com/articles/litellm-compromised-pypi-teampcp-supply-chain-campaign/) |
| `~/.config/systemd/user/sysmon.service` | LiteLLM March 2026 | context | Check Python startup and image history. | [lit](https://securitylabs.datadoghq.com/articles/litellm-compromised-pypi-teampcp-supply-chain-campaign/) |
| `~/Library/LaunchAgents/com.apple.sysmond.plist` | Cursor marketplace | context | Compare creation time with extension updates. | [mscursor](https://www.microsoft.com/en-us/security/blog/2026/10/30/inside-malicious-claude-code-branded-cursor-extension-persistent-ssh-backdoor/) |
| `litellm_init.pth` | LiteLLM March 2026 | context | Check Python startup and image history. | [lit](https://securitylabs.datadoghq.com/articles/litellm-compromised-pypi-teampcp-supply-chain-campaign/) |

## sha1

| Value | Case | Handling | Interpretation | Source |
| --- | --- | --- | --- | --- |
| `076801bd9c6eb78fc0331a4c7a22c73199cc3824` | PromptSpy study | corroborate | Android dropper. | [promptspy](https://www.welivesecurity.com/en/eset-research/promptspy-ushers-in-era-android-threats-using-genai/) |
| `0dcc38fc90eca38810805bb03b9f6bb44945bbc0` | NullifAI | corroborate | Second reported model, PyTorch container. | [model](https://www.reversinglabs.com/blog/rl-identifies-malware-ml-model-hosted-on-hugging-face) |
| `1733506c584dd6801accf7f58dc92a4a1285db1f` | NullifAI | corroborate | First reported model, PyTorch container. | [model](https://www.reversinglabs.com/blog/rl-identifies-malware-ml-model-hosted-on-hugging-face) |
| `375d7423e63c8f5f2cc814e8cfe697ba25168afa` | PromptSpy study | context | Related VNCSpy Android package. | [promptspy](https://www.welivesecurity.com/en/eset-research/promptspy-ushers-in-era-android-threats-using-genai/) |
| `3978ac5cd14e357320e127d6c87f10cb70a1dcc2` | PromptSpy study | context | Related VNCSpy Android package. | [promptspy](https://www.welivesecurity.com/en/eset-research/promptspy-ushers-in-era-android-threats-using-genai/) |
| `6bbc9ab132ba066f63676e05da13d108598bc29b` | PromptSpy study | context | Related VNCSpy Android package. | [promptspy](https://www.welivesecurity.com/en/eset-research/promptspy-ushers-in-era-android-threats-using-genai/) |
| `79601f536b1b351c695507bf37236139f42201b0` | NullifAI | corroborate | First reported model, serialized object. | [model](https://www.reversinglabs.com/blog/rl-identifies-malware-ml-model-hosted-on-hugging-face) |
| `8364730e9bb2cf3a4b016de1b34f38341c0ee2fa` | PromptSpy study | corroborate | Android dropper. | [promptspy](https://www.welivesecurity.com/en/eset-research/promptspy-ushers-in-era-android-threats-using-genai/) |
| `85c898c5db096635a21a9e8b5be0a58648205b47` | NullifAI | corroborate | Second reported model, serialized object. | [model](https://www.reversinglabs.com/blog/rl-identifies-malware-ml-model-hosted-on-hugging-face) |
| `9b1723284e311794987997cb7e8814eb6014713f` | PromptSpy study | corroborate | Android dropper. | [promptspy](https://www.welivesecurity.com/en/eset-research/promptspy-ushers-in-era-android-threats-using-genai/) |
| `c14e9b062ed28115ede096788f62b47a6ed841ac` | PromptSpy study | context | Related phishing app. | [promptspy](https://www.welivesecurity.com/en/eset-research/promptspy-ushers-in-era-android-threats-using-genai/) |
| `e60d12017d2da579df87368f5596a0244621ae86` | PromptSpy study | corroborate | Android dropper. | [promptspy](https://www.welivesecurity.com/en/eset-research/promptspy-ushers-in-era-android-threats-using-genai/) |
| `f8f4c5bc498bcce907dc975dd88be8d594629909` | PromptSpy study | corroborate | Android PromptSpy application. | [promptspy](https://www.welivesecurity.com/en/eset-research/promptspy-ushers-in-era-android-threats-using-genai/) |

## sha256

| Value | Case | Handling | Interpretation | Source |
| --- | --- | --- | --- | --- |
| `03ac2a8b752605d1d7710979c17ff18b03dd978203ba23ba97fd8ce3d6f897ea` | LiteLLM October 2026 | hunt | Windows cook.py in 1.107.0 release. | [mslit](https://www.microsoft.com/en-us/security/blog/2026/10/23/inside-the-litellm-1-107-0-supply-chain-compromise-credential-theft-through-python-startup-hooks/) |
| `09bf891b7b35b2081d3ebca8de715da07a70151227ab55aec1da26eb769c006f` | PromptLock | research | University proof of concept. Check research context. | [s1](https://www.sentinelone.com/labs/prompts-as-code-embedded-keys-the-hunt-for-llm-enabled-malware/) |
| `0aaf7ba346d41ef2f40390436738b001180d5a1c03aa093f121078a9969d9a1a` | LiteLLM October 2026 | hunt | Wheel macosx_11_0_arm64.whl in 1.107.0 release. | [mslit](https://www.microsoft.com/en-us/security/blog/2026/10/23/inside-the-litellm-1-107-0-supply-chain-compromise-credential-theft-through-python-startup-hooks/) |
| `12d4ccc5c6f8d35cf4f2cf233b7f3e418e863e657d81ff5f5fc9e210005b9484` | LiteLLM October 2026 | hunt | Wheel win_amd64.whl in 1.107.0 release. | [mslit](https://www.microsoft.com/en-us/security/blog/2026/10/23/inside-the-litellm-1-107-0-supply-chain-compromise-credential-theft-through-python-startup-hooks/) |
| `1458b6dc98a878f237bfb3c3f354ea6e12d76e340cefe55d6a1c9c7eb64c9aee` | PromptLock | research | University proof of concept. Check research context. | [s1](https://www.sentinelone.com/labs/prompts-as-code-embedded-keys-the-hunt-for-llm-enabled-malware/) |
| `1612ab799df51a7f1169d3f47ea129356b42c8ad81286d05b0256f80c17d4089` | PromptLock | research | University proof of concept. Check research context. | [s1](https://www.sentinelone.com/labs/prompts-as-code-embedded-keys-the-hunt-for-llm-enabled-malware/) |
| `1619bcad3785be31ac2fdee0ab91392d08d9392032246e42673c3cb8964d4cb7` | Unit 42 AI malware review | context | RecipeLister sample. AI association varies. No proof of runtime model use. | [s2](https://unit42.paloaltonetworks.com/ai-enabled-malware-analysis/) |
| `165eaf8183f693f644a8a24d2ec138cd4f8d9fd040e8bafc1b021a0f973692dd` | LameHug | hunt | Reported LLM-assisted malware sample. | [s1](https://www.sentinelone.com/labs/prompts-as-code-embedded-keys-the-hunt-for-llm-enabled-malware/) |
| `1bbce8caa94f01c0aaa0b7ddae51553a8a32e1ce53d96d44fe583272aff7ad00` | LiteLLM October 2026 | hunt | Wheel musllinux_1_2_x86_64.whl in 1.107.0 release. | [mslit](https://www.microsoft.com/en-us/security/blog/2026/10/23/inside-the-litellm-1-107-0-supply-chain-compromise-credential-theft-through-python-startup-hooks/) |
| `20ed21bfdb7aa970b12e7368eba8e26a711752f1cc5416b6fd6629d0e2a44e5d` | Unit 42 AI malware review | context | FunkSec family. AI association varies. No proof of runtime model use. | [s2](https://unit42.paloaltonetworks.com/ai-enabled-malware-analysis/) |
| `2755e1ec1e4c3c0cd94ebe43bd66391f05282b6020b2177ee3b939fdd33216f6` | PromptLock | research | University proof of concept. Check research context. | [s1](https://www.sentinelone.com/labs/prompts-as-code-embedded-keys-the-hunt-for-llm-enabled-malware/) |
| `2eb18873273e157a7244bb165d53ea3637c76087eea84b0ab635d04417ffbe1b` | LameHug | hunt | Reported LLM-assisted malware sample. | [s1](https://www.sentinelone.com/labs/prompts-as-code-embedded-keys-the-hunt-for-llm-enabled-malware/) |
| `3082156a26534377a8a8228f44620a5bb00440b37b0cf7666c63c542232260f2` | MalTerminal | research | LLM-integrated sample. Deployment in the wild is unproven. | [s1](https://www.sentinelone.com/labs/prompts-as-code-embedded-keys-the-hunt-for-llm-enabled-malware/) |
| `34bef04fe88ac9d0aae0475630b1738681d15b94f233ac8aa46eacf5968305fa` | LiteLLM October 2026 | hunt | sitecustomize.py in 1.107.0 release. | [mslit](https://www.microsoft.com/en-us/security/blog/2026/10/23/inside-the-litellm-1-107-0-supply-chain-compromise-credential-theft-through-python-startup-hooks/) |
| `384e8f3d300205546fb8c9b9224011b3b3cb71adc994180ff55e1e6416f65715` | LameHug | hunt | Reported LLM-assisted malware sample. | [s1](https://www.sentinelone.com/labs/prompts-as-code-embedded-keys-the-hunt-for-llm-enabled-malware/) |
| `3afbb9fe6bab2cad83c52a3f1a12e0ce979fe260c55ab22a43c18035ff7d7f38` | MalTerminal | research | LLM-integrated sample. Deployment in the wild is unproven. | [s1](https://www.sentinelone.com/labs/prompts-as-code-embedded-keys-the-hunt-for-llm-enabled-malware/) |
| `3de1722901165769893bef57c72594e9a54459faa23f3091b136b79966edd081` | Cursor marketplace | hunt | Modified VSIX 2.1.312 Windows x64. | [cursor](https://cursor.com/blog/claude-code-extension-security-notice) |
| `40fc240febf2441d58a7e2554e4590e172bfefd289a5d9fa6781de38e266b378` | Fake OpenClaw installer | hunt | Loader. | [ghost](https://www.huntress.com/blog/openclaw-github-ghostsocks-infostealer) |
| `462d0c9f67ca522d9e0e4acd245e90b36ce0d5353604a66bb7c43a1ec4a6fcf7` | LiteLLM October 2026 | hunt | Wheel manylinux_2_28_x86_64.whl in 1.107.0 release. | [mslit](https://www.microsoft.com/en-us/security/blog/2026/10/23/inside-the-litellm-1-107-0-supply-chain-compromise-credential-theft-through-python-startup-hooks/) |
| `4c73717d933f6b53c40ed1b211143df8d011800897be1ceb5d4a2af39c9d4ccc` | MalTerminal | research | LLM-integrated sample. Deployment in the wild is unproven. | [s1](https://www.sentinelone.com/labs/prompts-as-code-embedded-keys-the-hunt-for-llm-enabled-malware/) |
| `4ddbc14d8b6a301122c0ac6e22aef6340f45a3a6830bcdacf868c755a7162216` | MalTerminal | research | LLM-integrated sample. Deployment in the wild is unproven. | [s1](https://www.sentinelone.com/labs/prompts-as-code-embedded-keys-the-hunt-for-llm-enabled-malware/) |
| `4fb58687a364c3f6d6f7e0ca03654f9dec0f8832a499d61d40b0d424db1b1b14` | Unit 42 AI malware review | context | Rhadamanthys sample. AI association varies. No proof of runtime model use. | [s2](https://unit42.paloaltonetworks.com/ai-enabled-malware-analysis/) |
| `518ff5fbfa4296abf38dfc342107f70e1491a7460978da6315a75175fb70e2b3` | Fake OpenClaw installer | hunt | Installer. | [ghost](https://www.huntress.com/blog/openclaw-github-ghostsocks-infostealer) |
| `5226ea8e0f516565ba825a1bbed10020982c16414750237068b602c5b4ac6abd` | Unit 42 AI malware review | context | FunkSec family. AI association varies. No proof of runtime model use. | [s2](https://unit42.paloaltonetworks.com/ai-enabled-malware-analysis/) |
| `5ab16a59b12c7c5539d9e22a090ba6c7942fbc5ab8abbc5dffa6b6de6e0f2fc6` | LameHug | hunt | Reported LLM-assisted malware sample. | [s1](https://www.sentinelone.com/labs/prompts-as-code-embedded-keys-the-hunt-for-llm-enabled-malware/) |
| `5f6bfdd430a23afdc518857dfff25a29d85ead441dfa0ee363f4e73f240c89f4` | LameHug | hunt | Reported LLM-assisted malware sample. | [s1](https://www.sentinelone.com/labs/prompts-as-code-embedded-keys-the-hunt-for-llm-enabled-malware/) |
| `668169d35b87bf51324080390b1b1c5ab12bd335cfe5f1a99e3689abd5e02ae6` | LiteLLM October 2026 | hunt | Wheel manylinux_2_28_aarch64.whl in 1.107.0 release. | [mslit](https://www.microsoft.com/en-us/security/blog/2026/10/23/inside-the-litellm-1-107-0-supply-chain-compromise-credential-theft-through-python-startup-hooks/) |
| `66dbf939c00b09d8d22c692864b68c4a602e7a59c4b925b2e2bef57b1ad047bd` | Unit 42 AI malware review | context | FunkSec family. AI association varies. No proof of runtime model use. | [s2](https://unit42.paloaltonetworks.com/ai-enabled-malware-analysis/) |
| `6786ec90cbd45949695bd7805c9fbb26cfc91bc5fc897de0183d9bcb9cb21731` | Cursor marketplace | hunt | Modified VSIX 2.1.313 Windows x64. | [cursor](https://cursor.com/blog/claude-code-extension-security-notice) |
| `68ca559bf6654c7ca96c10abb4a011af1f4da0e6d28b43186d1d48d2f936684c` | MalTerminal | research | LLM-integrated sample. Deployment in the wild is unproven. | [s1](https://www.sentinelone.com/labs/prompts-as-code-embedded-keys-the-hunt-for-llm-enabled-malware/) |
| `7598727f209d717041db37f7dca271d3a7d328a279890e0e1d55375729aeb86d` | LiteLLM October 2026 | hunt | Wheel macosx_10_12_x86_64.whl in 1.107.0 release. | [mslit](https://www.microsoft.com/en-us/security/blog/2026/10/23/inside-the-litellm-1-107-0-supply-chain-compromise-credential-theft-through-python-startup-hooks/) |
| `75b4ad99f33d1adbc0d71a9da937759e6e5788ad0f8a2c76a34690ef1c49ebf5` | MalTerminal | research | LLM-integrated sample. Deployment in the wild is unproven. | [s1](https://www.sentinelone.com/labs/prompts-as-code-embedded-keys-the-hunt-for-llm-enabled-malware/) |
| `766c356d6a4b00078a0293460c5967764fcd788da8c1cd1df708695f3a15b777` | LameHug | hunt | Reported LLM-assisted malware sample. | [s1](https://www.sentinelone.com/labs/prompts-as-code-embedded-keys-the-hunt-for-llm-enabled-malware/) |
| `7bbb06479a2e554e450beb2875ea19237068aa1055a4d56215f4e9a2317f8ce6` | PromptLock | research | University proof of concept. Check research context. | [s1](https://www.sentinelone.com/labs/prompts-as-code-embedded-keys-the-hunt-for-llm-enabled-malware/) |
| `7e0a52885fadee05544a9e99eb18c792bec05900a5e1a66d68f8383decb0e278` | Cursor marketplace | hunt | File containing tunnel identity material. | [mscursor](https://www.microsoft.com/en-us/security/blog/2026/10/30/inside-malicious-claude-code-branded-cursor-extension-persistent-ssh-backdoor/) |
| `7f191632e7320705d154b85204f1ae546b543acbd7e8861229b76f5042b92bdb` | LiteLLM October 2026 | hunt | cook.pth in 1.107.0 release. | [mslit](https://www.microsoft.com/en-us/security/blog/2026/10/23/inside-the-litellm-1-107-0-supply-chain-compromise-credential-theft-through-python-startup-hooks/) |
| `8013b23cb78407675f323d54b6b8dfb2a61fb40fb13309337f5b662dbd812a5d` | LameHug | hunt | Reported LLM-assisted malware sample. | [s1](https://www.sentinelone.com/labs/prompts-as-code-embedded-keys-the-hunt-for-llm-enabled-malware/) |
| `80402fdcad8799285fd93044976973ca000da7995fb93363f819bb8e4f84ee6c` | Cursor marketplace | hunt | Modified VSIX 2.1.313 macOS ARM64. | [cursor](https://cursor.com/blog/claude-code-extension-security-notice) |
| `818aea6143282b352fdfdc0f3ebf77a36e54eb3befb5cad1a355a99ab97c6aa7` | ClawHub skills | hunt | Artifact linked to the marketplace investigation. | [u42](https://unit42.paloaltonetworks.com/openclaw-ai-supply-chain-risk/) |
| `84dc8c82c0a4a4a62552ef826b49fcc86d1a5c4a5d0f2c06665723f93d129d7d` | LiteLLM October 2026 | hunt | Alternate cook.pth in 1.107.0 release. | [mslit](https://www.microsoft.com/en-us/security/blog/2026/10/23/inside-the-litellm-1-107-0-supply-chain-compromise-credential-theft-through-python-startup-hooks/) |
| `854b559bae2ce8700edd75808267cfb5f60d61ff451f0cf8ec1d689334ac8d0b` | MalTerminal | research | LLM-integrated sample. Deployment in the wild is unproven. | [s1](https://www.sentinelone.com/labs/prompts-as-code-embedded-keys-the-hunt-for-llm-enabled-malware/) |
| `881ce5cb124c4d2e814783724cc1388f6a1cbf6eee274c3f3366e77ba3503ad7` | ClawHub skills | hunt | Artifact linked to the marketplace investigation. | [u42](https://unit42.paloaltonetworks.com/openclaw-ai-supply-chain-risk/) |
| `943d3537730e41e0a6fe8048885a07ea2017847558a916f88c2c9afe32851fe6` | MalTerminal | research | LLM-integrated sample. Deployment in the wild is unproven. | [s1](https://www.sentinelone.com/labs/prompts-as-code-embedded-keys-the-hunt-for-llm-enabled-malware/) |
| `9dd0a3926f96a37eb86cf1ee2310d9be93139cc4ebef3ef9e2efe9531390be25` | LiteLLM October 2026 | hunt | cook.py in 1.107.0 release. | [mslit](https://www.microsoft.com/en-us/security/blog/2026/10/23/inside-the-litellm-1-107-0-supply-chain-compromise-credential-theft-through-python-startup-hooks/) |
| `a22ddb3083b62dae7f2c8e1e86548fc71b63b7652b556e50704b5c8908740ed5` | Fake OpenClaw installer | hunt | GhostSocks. | [ghost](https://www.huntress.com/blog/openclaw-github-ghostsocks-infostealer) |
| `a30930dfb655aa39c571c163ada65ba4dec30600df3bf548cc48bedd0e841416` | LameHug | hunt | Reported LLM-assisted malware sample. | [s1](https://www.sentinelone.com/labs/prompts-as-code-embedded-keys-the-hunt-for-llm-enabled-malware/) |
| `a32a3751dfd4d7a0a66b7ecbd9bacb5087076377d486afdf05d3de3cb7555501` | LameHug | hunt | Reported LLM-assisted malware sample. | [s1](https://www.sentinelone.com/labs/prompts-as-code-embedded-keys-the-hunt-for-llm-enabled-malware/) |
| `a67465075c91bb15b81e1f898f2b773196d3711d8e1fb321a9d6647958be436b` | LameHug | hunt | Reported LLM-assisted malware sample. | [s1](https://www.sentinelone.com/labs/prompts-as-code-embedded-keys-the-hunt-for-llm-enabled-malware/) |
| `ae6ed1721d37477494f3f755c124d53a7dd3e24e98c20f3a1372f45cc8130989` | LameHug | hunt | Reported LLM-assisted malware sample. | [s1](https://www.sentinelone.com/labs/prompts-as-code-embedded-keys-the-hunt-for-llm-enabled-malware/) |
| `b1ef7b267d887e34bf0242a94b38e7dc9fd5e6f8b2c5c440ce4ec98cc74642fb` | Unit 42 AI malware review | context | FunkSec family. AI association varies. No proof of runtime model use. | [s2](https://unit42.paloaltonetworks.com/ai-enabled-malware-analysis/) |
| `b2bda70318af89b9e82751eb852ece626e2928b94ac6af6e6c7031b3d016ebd2` | MalTerminal | research | LLM-integrated sample. Deployment in the wild is unproven. | [s1](https://www.sentinelone.com/labs/prompts-as-code-embedded-keys-the-hunt-for-llm-enabled-malware/) |
| `b30eaed1f7478c28f4ec50d07ed5ef014ffbc4b2bc5a38d689ba9f7abb5e19c2` | ClawHub skills | hunt | Artifact linked to the marketplace investigation. | [u42](https://unit42.paloaltonetworks.com/openclaw-ai-supply-chain-risk/) |
| `b3fcba809984eaffc5b88a1bcded28ac50e71965e61a66dd959792f7750b9e87` | LameHug | hunt | Reported LLM-assisted malware sample. | [s1](https://www.sentinelone.com/labs/prompts-as-code-embedded-keys-the-hunt-for-llm-enabled-malware/) |
| `b43e7d481c4fdc9217e17908f3a4efa351a1dab867ca902883205fe7d1aab5e7` | PromptLock | research | University proof of concept. Check research context. | [s1](https://www.sentinelone.com/labs/prompts-as-code-embedded-keys-the-hunt-for-llm-enabled-malware/) |
| `b49aa9efd41f82b34a7811a7894f0ebf04e1d9aab0b622e0083b78f54fe8b466` | LameHug | hunt | Reported LLM-assisted malware sample. | [s1](https://www.sentinelone.com/labs/prompts-as-code-embedded-keys-the-hunt-for-llm-enabled-malware/) |
| `b6122440d0d9cb1eb1ade9933f49214da8c31288de7710c076c2680dfa528465` | LiteLLM October 2026 | hunt | Windows sitecustomize.py in 1.107.0 release. | [mslit](https://www.microsoft.com/en-us/security/blog/2026/10/23/inside-the-litellm-1-107-0-supply-chain-compromise-credential-theft-through-python-startup-hooks/) |
| `b6c7e0bf573b1c7d9d3a05eb08d26579199515b847df984862805f44a7af8007` | ClawHub skills | hunt | Artifact linked to the marketplace investigation. | [u42](https://unit42.paloaltonetworks.com/openclaw-ai-supply-chain-risk/) |
| `bb2836148527744b11671347d73ca798aca9954c6875082f9e1176d7b52b720f` | LameHug | hunt | Reported LLM-assisted malware sample. | [s1](https://www.sentinelone.com/labs/prompts-as-code-embedded-keys-the-hunt-for-llm-enabled-malware/) |
| `bb932056cae8940742e50b4f2b994a802e703f7bc235e7dd647d085ae2b2baf7` | Unit 42 AI malware review | context | Oyster sample. AI association varies. No proof of runtime model use. | [s2](https://unit42.paloaltonetworks.com/ai-enabled-malware-analysis/) |
| `bdb33bbb4ea11884b15f67e5c974136e6294aa87459cdc276ac2eea85b1deaa3` | LameHug | hunt | Reported LLM-assisted malware sample. | [s1](https://www.sentinelone.com/labs/prompts-as-code-embedded-keys-the-hunt-for-llm-enabled-malware/) |
| `c1a80983779d8408a9c303d403999a9aef8c2f0fe63f8b5ca658862f66f3db16` | MalTerminal | research | LLM-integrated sample. Deployment in the wild is unproven. | [s1](https://www.sentinelone.com/labs/prompts-as-code-embedded-keys-the-hunt-for-llm-enabled-malware/) |
| `c233aec7917cf34294c19dd60ff79a6e0fac5ed6f0cb57af98013c08201a7a1c` | Unit 42 AI malware review | context | FunkSec family. AI association varies. No proof of runtime model use. | [s2](https://unit42.paloaltonetworks.com/ai-enabled-malware-analysis/) |
| `c2e32d0ce2548aa662c18bf5001911a79fe5b30cf8357132275add02fdcde054` | LiteLLM October 2026 | hunt | Wheel musllinux_1_2_aarch64.whl in 1.107.0 release. | [mslit](https://www.microsoft.com/en-us/security/blog/2026/10/23/inside-the-litellm-1-107-0-supply-chain-compromise-credential-theft-through-python-startup-hooks/) |
| `c398b3e06ef860670b9597daed85632834fa961aea87164b8ba8bb2f094a14ef` | Unit 42 AI malware review | context | COM-related library. AI association varies. No proof of runtime model use. | [s2](https://unit42.paloaltonetworks.com/ai-enabled-malware-analysis/) |
| `c5ae843e1c7769803ca70a9d5b5574870f365fb139016134e5dd3cb1b1a65f5f` | MalTerminal | research | LLM-integrated sample. Deployment in the wild is unproven. | [s1](https://www.sentinelone.com/labs/prompts-as-code-embedded-keys-the-hunt-for-llm-enabled-malware/) |
| `c86a5fcefbf039a72bd8ad5dc70bcb67e9c005f40a7bacd2f76c793f85e9a061` | MalTerminal | research | LLM-integrated sample. Deployment in the wild is unproven. | [s1](https://www.sentinelone.com/labs/prompts-as-code-embedded-keys-the-hunt-for-llm-enabled-malware/) |
| `cf4d430d0760d59e2fa925792f9e2b62d335eaf4d664d02bff16dd1b522a462a` | LameHug | hunt | Reported LLM-assisted malware sample. | [s1](https://www.sentinelone.com/labs/prompts-as-code-embedded-keys-the-hunt-for-llm-enabled-malware/) |
| `d1b48715ace58ee3bfb7af34066491263b885bd865863032820dccfe184614ad` | MalTerminal | research | LLM-integrated sample. Deployment in the wild is unproven. | [s1](https://www.sentinelone.com/labs/prompts-as-code-embedded-keys-the-hunt-for-llm-enabled-malware/) |
| `d5dffba463beae207aee339f88a18cfcd2ea2cd3e36e98d27297d819a1809846` | Fake OpenClaw installer | hunt | Multiple copies of information stealer. | [ghost](https://www.huntress.com/blog/openclaw-github-ghostsocks-infostealer) |
| `d6af1c9f5ce407e53ec73c8e7187ed804fb4f80cf8dbd6722fc69e15e135db2e` | LameHug | hunt | Reported LLM-assisted malware sample. | [s1](https://www.sentinelone.com/labs/prompts-as-code-embedded-keys-the-hunt-for-llm-enabled-malware/) |
| `dc9f49044d16abfda299184af13aa88ab2c0fda9ca7999adcdbd44e3c037a8b1` | MalTerminal | research | LLM-integrated sample. Deployment in the wild is unproven. | [s1](https://www.sentinelone.com/labs/prompts-as-code-embedded-keys-the-hunt-for-llm-enabled-malware/) |
| `dcf536edd67a98868759f4e72bcbd1f4404c70048a2a3257e77d8af06cb036ac` | Unit 42 AI malware review | context | FunkSec family. AI association varies. No proof of runtime model use. | [s2](https://unit42.paloaltonetworks.com/ai-enabled-malware-analysis/) |
| `dd15ce869aa79884753e3baad19b0437075202be86268b84f3ec2303e1ecd966` | Unit 42 AI malware review | context | FunkSec family. AI association varies. No proof of runtime model use. | [s2](https://unit42.paloaltonetworks.com/ai-enabled-malware-analysis/) |
| `e13d9304f7ebdab13f6cb6fae3dff3a007c87fed59b0e06ebad3ecfebf18b9fd` | Fake OpenClaw installer | hunt | OpenClawBot for macOS. | [ghost](https://www.huntress.com/blog/openclaw-github-ghostsocks-infostealer) |
| `e24fe0dd0bf8d3943d9c4282f172746af6b0787539b371e6626bdb86605ccd70` | PromptLock | research | University proof of concept. Check research context. | [s1](https://www.sentinelone.com/labs/prompts-as-code-embedded-keys-the-hunt-for-llm-enabled-malware/) |
| `e622f3b743c7fc0a011b07a2e656aa2b5e50a4876721bcf1f405d582ca4cda22` | Unit 42 AI malware review | context | FunkSec family. AI association varies. No proof of runtime model use. | [s2](https://unit42.paloaltonetworks.com/ai-enabled-malware-analysis/) |
| `e88a7b9ad5d175383d466c5ad7ebd7683d60654d2fa2aca40e2c4eb9e955c927` | MalTerminal | research | LLM-integrated sample. Deployment in the wild is unproven. | [s1](https://www.sentinelone.com/labs/prompts-as-code-embedded-keys-the-hunt-for-llm-enabled-malware/) |
| `ebb73dbb5aac1f6fe1a88e8f26126a1e1aa34c9f3345ad4345189b40d9bf1d1d` | ClawHub skills | hunt | Artifact linked to the marketplace investigation. | [u42](https://unit42.paloaltonetworks.com/openclaw-ai-supply-chain-risk/) |
| `ecb58cb29078d9646ad1dcdbe51526f2d9cfea06be5fb2ab183e8ecc3ab6bf15` | Cursor marketplace | hunt | JavaScript entry file. | [cursor](https://cursor.com/blog/claude-code-extension-security-notice) |
| `f03e38e1c39ac52179e43107cf7511b9407edf83c008562250f5f340523b4b51` | Fake OpenClaw installer | hunt | Vidar. | [ghost](https://www.huntress.com/blog/openclaw-github-ghostsocks-infostealer) |
| `f4e41aa269c88bf11a2022701a9cf41e9a186aa1b224d837c31bf34e0b875d0e` | ClawHub skills | hunt | Artifact linked to the marketplace investigation. | [u42](https://unit42.paloaltonetworks.com/openclaw-ai-supply-chain-risk/) |
| `fcbb327e38e61c4fec795e0d0591f52cd1014b813d20a5912104953c3a17c364` | Cursor marketplace | hunt | Modified VSIX 2.1.312 macOS ARM64. | [cursor](https://cursor.com/blog/claude-code-extension-security-notice) |
| `fd67063ffb0bcde44dca5fea09cc0913150161d7cb13cffc2a001a0894f12690` | Fake OpenClaw installer | hunt | Information stealer. | [ghost](https://www.huntress.com/blog/openclaw-github-ghostsocks-infostealer) |

## ssh_fingerprint

| Value | Case | Handling | Interpretation | Source |
| --- | --- | --- | --- | --- |
| `SHA256:0Z6R+DF64Do2nwQic8a7kkfDLNNk4IiK+2U2Rci4htk` | Cursor marketplace | hunt | Public key fingerprint in authorizations. Verify provenance. | [mscursor](https://www.microsoft.com/en-us/security/blog/2026/10/30/inside-malicious-claude-code-branded-cursor-extension-persistent-ssh-backdoor/) |

## url

| Value | Case | Handling | Interpretation | Source |
| --- | --- | --- | --- | --- |
| `hxxp://134[.]209[.]82[.]225:8099/beacon` | Cursor marketplace | historical | Historical beacon URI. Do not contact. | [cursor](https://cursor.com/blog/claude-code-extension-security-notice) |
| `hxxp://dropras[.]xyz/` | DeepSeek-Claw | historical | Installer distribution endpoint. | [claw2](https://www.zscaler.com/blogs/security-research/malicious-openclaw-skill-distributes-remcos-rat-and-ghostloader) |
| `hxxp://www[.]litellm[.]dev/healthcheck` | LiteLLM October 2026 | historical | Reported outbound data destination. | [mslit](https://www.microsoft.com/en-us/security/blog/2026/10/23/inside-the-litellm-1-107-0-supply-chain-compromise-credential-theft-through-python-startup-hooks/) |
| `hxxps://cloudcraftshub[.]com/api` | DeepSeek-Claw | historical | Installer distribution endpoint. | [claw2](https://www.zscaler.com/blogs/security-research/malicious-openclaw-skill-distributes-remcos-rat-and-ghostloader) |
| `hxxps://github[.]com/Needvainverter93/deepseek-claw` | DeepSeek-Claw | historical | Exact repository path on a shared service. | [claw2](https://www.zscaler.com/blogs/security-research/malicious-openclaw-skill-distributes-remcos-rat-and-ghostloader) |
| `hxxps://raw[.]githubusercontent[.]com/letters9813/pythonclient-test/main/domain[.]txt` | LiteLLM October 2026 | historical | Exact resolver path on shared hosting. | [mslit](https://www.microsoft.com/en-us/security/blog/2026/10/23/inside-the-litellm-1-107-0-supply-chain-compromise-credential-theft-through-python-startup-hooks/) |
| `hxxps://socifiapp[.]com/api/reports/upload` | Fake OpenClaw installer | historical | Reported upload destination. | [ghost](https://www.huntress.com/blog/openclaw-github-ghostsocks-infostealer) |
| `hxxps://steamcommunity[.]com/profiles/76561198742377525` | Fake OpenClaw installer | historical | Exact shared service path used by Vidar. | [ghost](https://www.huntress.com/blog/openclaw-github-ghostsocks-infostealer) |
| `hxxps://telegram[.]me/dikkh0k` | Fake OpenClaw installer | historical | Exact shared service path used by Vidar. | [ghost](https://www.huntress.com/blog/openclaw-github-ghostsocks-infostealer) |
| `hxxps://trackpipe[.]dev` | DeepSeek-Claw | historical | GhostLoader control endpoint. | [claw2](https://www.zscaler.com/blogs/security-research/malicious-openclaw-skill-distributes-remcos-rat-and-ghostloader) |
