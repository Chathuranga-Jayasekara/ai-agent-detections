# Publishing the repository

The archive contains one root directory. Place **its contents** at the top of a new repository so GitHub displays the main README. Keep the hidden .github directory if you want the test workflow. Use a Git client for the full tree because the collection includes more than a thousand generated files.

## Review before publishing

- Confirm the project name and desired owner. Review the public-source citations, retained threat observables and release date. This project is independent of the named vendors.
- Choose a license for original contributions you have authority to license. No license is selected in the draft. A software license does not automatically grant redistribution rights over third-party reporting or indicators. Review upstream terms separately.
- Run the [offline checks](../tests/). Inspect workflow permissions before enabling GitHub Actions. Check that all example records are synthetic and no exports or local credentials have been added.
- Keep the experimental status until a reviewer has replayed each target in the intended product version and logged the results. Record tenant-specific changes outside the public tree.

## First publication

For a **new, empty remote only**, run these from the extracted project root after review. Replace the example owner and repository in the remote address. If you already have a repository, copy this tree onto a review branch in that clone and use a pull request. Keep existing history, configuration and license decisions intact.

```bash
python3 tests/verify.py
git init -b main
git add .
git status --short
git diff --cached --stat
git commit -m "Add experimental AI and agentic detection catalog and public indicators"
git remote add origin https://github.com/OWNER/REPOSITORY.git
git push -u origin main
```

Publishing is a separate action. Neither the generator nor the tests perform it. For future updates submit reviewed changes through a branch. Include source date, changes in handling or coverage and new validation evidence in the release notes.

## Folder map

| Location | What belongs there |
| --- | --- |
| [README](../README.md) | Landing page and quick start |
| [rules](../rules/) | Canonical JSON definitions and generated Markdown cards grouped by detection topic |
| [platforms](../platforms/) | Generated artifacts grouped by platform, then event, sequence and volume files where supported |
| [native](../native/) | Source-specific hunts and conventional Windows Sigma |
| [adapters](../adapters/) | Example trusted log mappings |
| [schemas](../schemas/) | JSON Schema, SQL DDL, Sentinel columns and search mapping |
| [intelligence](../intelligence/) | Curated CSV and generated Markdown, JSON and exact-match extracts |
| [docs](../docs/) | Detection engineering, deployment, coverage, sources and review decisions |
| [scripts](../scripts/) | Reproducible generator and local SQLite evaluator |
| [tests](../tests/) | JSONL fixtures, adapter expectations and offline regression checks |
| [GitHub workflow](../.github/workflows/validate.yml) | Read-only validation on push and pull request |
