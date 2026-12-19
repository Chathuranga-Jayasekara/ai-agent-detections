# Threat intelligence and handling

[Human-readable register](indicators.md) · [CSV](indicators.csv) · [JSON](indicators.json) · [Source index](../docs/references.md)

This is a curated retrospective hunting set assembled from analyst reports, security bulletins and public package advisories. It includes malicious activity, supporting context, and explicitly marked research artifacts. **No record asserts current infrastructure ownership.** Review date is the catalog snapshot, never first seen, last seen or a freshness guarantee.

| Policy | Rows | How to use |
| --- | ---: | --- |
| hunt | 126 | 49 [SHA-256 file hashes](hunt-sha256.txt), 76 [registry-qualified package versions](hunt-package.txt) and one SSH public key fingerprint. Verify presence, execution, signer, registry and scope. Compare the fingerprint only to an authorized-key inventory. |
| corroborate | 18 | Older hash algorithms. Add another observation such as trusted file origin, a SHA-256 digest or a matching execution chain. |
| historical | 54 | All network observations, including IPs, domains and exact paths. Use retrospective telemetry in the report window. Review provider reassignment, shared hosting and time of use. |
| context | 49 | Extension versions, paths, mutexes, related samples and other supporting evidence. Look for independent behavioral confirmation. |
| research | 22 | Experimental or research samples including PromptLock and MalTerminal. Keep out of production detection lists pending review. |

### Matching details

- Each row is unique on type and value. Several digests may describe one file. A package with many versions contributes multiple rows. These counts describe observables, not campaigns or victims.
- Network values are defanged. No tool here connects to, resolves or retrieves them. In a controlled log pipeline compare exact hostnames after case and trailing-dot normalization. Keep URL and path case and port. Match `host_path` as a pair. Never generalize a single repository or profile to a shared service.
- `package` uses `registry:name@version`. Preserve the leading scope marker for npm. Compare the exact recorded version and registry after name normalization. Check mirrors and immutable artifact digests. This list implements no version ranges. For postmark-mcp it includes the named initial version only. Check the [upstream advisory](https://github.com/ossf/malicious-packages/blob/main/osv/malicious/npm/postmark-mcp/MAL-2025-47604.json) for the complete range.
- `extension` includes marketplace, ID and version. Confirm the distribution channel, target platform and digest. Browser IDs are from a high-risk assessment. They are context for investigation. `model_repo` refers to a historical model path whose owner or contents may have changed.
- File hashes are lowercase hex. An SSH SHA256 fingerprint uses a different encoding and comparison domain. `path` can be a filename or a path with a home-directory shorthand. Expand only in the context of the correct OS user.
- `source_id` points to [references](../docs/references.md). `source_url` records the primary report and `also` contains a secondary source when available. `case` is a grouping label. `match_policy` is an editorial handling recommendation. No probability or confidence score is implied.

### Collection decisions

The set includes model archives, runtime LLM-enabled malware, agent skills, dependency compromises, extensions, AI-themed installers, cloud sign-ins and related infrastructure. Public GitHub advisories provided exact releases, including 49 listed versions of one agent package. That concentration should inform any coverage metric.

The extract excludes personal addresses, live secrets, generic AI service domains, shared service roots, localhost, private addresses, hashes of advisory metadata, uncertain similar repositories and examples used only for illustration. It omits many unrelated dependencies in multi-stage campaigns, gated collections and indicators unavailable in public text. Consult the original reports for corrections or omissions. The matching text files intentionally contain only the two types understood by the inventory adapter.

### Review workflow

1. Compare each candidate with the original report and subsequent corrections. Confirm the digest is of the artifact you intend to match.
2. Record the local observation time, asset ID, registry or destination, telemetry source and evidence owner. Preserve original logs in a protected case system.
3. Confirm a second signal before disruptive action. Historical infrastructure needs a fresh ownership and time assessment before any current enforcement. No network indicator in this snapshot is approved for automated blocking.
4. For updates edit `indicators.csv`, update source metadata and snapshot dates where applicable, rebuild and run the tests. Document removals and reclassifications in the release notes. Keep source attribution and review redistribution terms.
