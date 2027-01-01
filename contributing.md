# Contribution Guidelines

Thanks for helping improve Awesome KeePass Projects.

## Adding Entries

- Add only actively maintained KeePass-related projects, libraries, plugins, tools, security resources, or documentation.
- Do not add archived, discontinued, deprecated, or unmaintained projects to `README.md`.
- Add historically useful deprecated projects to `deprecated.md` instead.
- Use the format `- [Name](URL) - Description.`.
- Write descriptions as sentences ending with a period; preserve official capitalization (such as .NET or macOS). Optional secondary links may follow the sentence.
- Keep descriptions factual and concise. Avoid marketing copy.
- Prefer the official GitHub source repository as the primary link when available. Otherwise, use the canonical upstream repository on another forge or the official project website, then an official app store listing if necessary.
- Optional secondary links may point to official websites or app stores. Do not substitute an unofficial mirror or an unrelated or obsolete fork for the actual upstream. Clearly label historical source links.
- Keep entries in the most specific existing section.

## Pull Requests

- Keep each pull request focused on one category of changes.
- Run the catalog and Markdown-link checks below before submitting.
- Run the pinned Awesome linter with the catalog profile before submitting.
- Explain why new entries are useful for the KeePass ecosystem.

## Local validation

From the repository root, with Python 3.11+, uv, Node.js 24 and npm installed:

```bash
python3 scripts/validate_catalog.py
uvx --from git+https://github.com/Aws-Abdulsattar/Linkguard.git@186aacc69d4b56a110a4d4bb262f95f561b9e559 linkguard --internal-only --fail-on-empty .
python3 -m unittest discover -s tests -p 'test_*.py' -v
python3 scripts/lint_awesome.py
```

[Catalog integrity](.github/workflows/catalog-validation.yml) runs these checks on pull requests and pushes to main. The catalog validator checks required sections, entry format, descriptions and primary URL duplicates across the active and deprecated lists. A historical entry without a surviving upstream link may be listed without a URL only when it explicitly states that the source is unavailable. Shared historical reference URLs must be explicitly documented in the validator.

[Linkguard](https://github.com/Aws-Abdulsattar/Linkguard) checks Markdown links, local paths and heading anchors; its version is pinned to the same commit locally and in CI. The internal-only scan makes no external HTTP requests (initial installation of the pinned tool requires network access). Neither check verifies project security, maintenance status or factual claims: these require editorial review.

## Awesome-list formatting and external-link audit

Run `python3 scripts/lint_awesome.py` (Node.js 24 and npm are required) to use awesome-lint 2.3.0 on a temporary formatting-compatible copy of the README. Navigation repeats anchors. `validate_catalog.py` checks primary duplicates across README and deprecated.md, including the documented KeePass/KeePassMobile exception. A local historical document is not an external resource. The original README and its links are not rewritten; the catalog validator and Linkguard still inspect the real files. Repository metadata is reviewed separately from offline content checks.

A separate weekly or manually triggered Linkguard audit checks external URLs and permanent redirects. This audit is not a PR or push merge gate: rate limits, geography, access restrictions, and temporary network failures require manual review before changing catalog entries. CI does not automatically rewrite links. Run it from GitHub Actions using this repository's catalog workflow.
