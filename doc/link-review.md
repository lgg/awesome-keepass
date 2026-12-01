# Catalog link review

2026-12-01 — best-effort audit for issue #1. Scope: README.md and deprecated.md, not the entire internet or the contents of downloaded binaries. Unavailable resources may be skipped at the maintainer's request.

## Results

- Main external-link entries: 519; historical entries: 73.
- Unique Markdown external URLs: 612, including secondary links and fragment variants.
- GitHub repository roots: 441 in README and 43 in deprecated.md. Root existence checked through topic search results and individual GitHub API queries for the remaining roots. Historical repository roots individually queried. Repository existence is not proof of current maintenance. The Bypass web directory and the pre-existing John source-file path were checked separately.
- Non-GitHub URL variants: 126; 88 base URLs after removing fragments. Checked landing pages via web retrieval; redirects, anti-bot pages, unsupported content types and unreadable responses are exceptions. Fragment targets, all binary downloads, and live service behavior were not independently tested.
- Duplicate primary URLs: 0; GitHub root overlaps between lists: 0; unmatched table-of-contents anchors: 0.
- KeePassHax remains listed.

## Corrections

- pass-import: GitHub reported a permanent move; the new pass-extension/pass-import repository has the same repository ID (78456127).
- Tusk: returned to main list after checking the upstream revival notice, latest tagged release (2024-08-03), and repository activity (2026-11-10).
- Updated kpcli, KyPass, Strongbox App Store and BrowsePass redirect targets; removed inaccessible secondary KashPass homepage while retaining its repository; used official KeePass catalog reference for KeePerso instead of an inaccessible author page.

## Skipped or limited verification

- KyPass Companion original macOS page unavailable; entry retained with historical caveat. The combined KyPass page returned content on the first attempt but subsequent retrieval failed; no further retries.
- BrowsePass Bitbucket redirect returned no readable content. No availability guarantee.
- KeePass Help Center returned an anti-bot page; other official KeePass documentation retrieved successfully.
- NVD CVE page redirected but returned no readable content; the existing advisory reference is retained.
- Pastilda Wayback wildcard URL did not yield a readable result; the project page and GitHub root were checked.
- Awesome badge SVG is not supported by the text retrieval tool; the Awesome destination page opened.
- The four unavailable official plugin candidates remain skipped as documented in the official plugin ledger.

No CI run, application installation, license-by-license review, compatibility test or source-code security audit was performed. A listed application is not endorsed for use with real credentials. This closes the finite discovery and catalog-maintenance scope of issue #1; future discoveries may be proposed separately.
