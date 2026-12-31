#!/usr/bin/env python3
"""Check Awesome KeePass catalog entries, not general Markdown syntax or links."""

from __future__ import annotations

import re
import sys
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = {
    "README.md": ("Clients", "API Libraries", "Plugins", "Tools", "Security", "Docs and Articles"),
    "deprecated.md": ("Clients", "API Libraries", "Plugins", "Tools"),
}
ENTRY = re.compile(r"^- \[([^\]]+)\]\(([^\s)]+)\) - (\S.*)$")
HISTORICAL = re.compile(r"^- \*\*([^*]+)\*\* - (\S.*)$")
HEADING = re.compile(r"^## (.+)$")
DESCRIPTION = re.compile(r"\.(?: \(.+\))?$")
# The archived J2ME port and original KeePass share the official downloads page.
SHARED_REFERENCES = {
    "https://keepass.info/download.html": {
        ("README.md", "KeePass"),
        ("deprecated.md", "KeePassMobile"),
    },
}


@dataclass(frozen=True)
class Entry:
    file: str
    line: int
    name: str
    url: str | None


def canonical_url(url: str) -> str:
    """Normalize equivalent GitHub repository roots, not distinct resource paths."""
    parts = urlsplit(url)
    if parts.scheme in ("http", "https") and parts.netloc.lower() in ("github.com", "www.github.com"):
        segments = parts.path.strip("/").split("/")
        if len(segments) == 2 and all(segments) and not parts.query and not parts.fragment:
            owner, repo = (segment.lower() for segment in segments)
            return f"https://github.com/{owner}/{repo.removesuffix('.git')}"
    return parts._replace(netloc=parts.netloc.lower(), path=parts.path.rstrip("/")).geturl()


def scan_catalog(file: str, content: str) -> tuple[list[Entry], list[str]]:
    entries: list[Entry] = []
    errors: list[str] = []
    sections: dict[str, int] = {}
    current = None
    for lineno, line in enumerate(content.splitlines(), 1):
        heading = HEADING.fullmatch(line)
        if heading:
            current = heading.group(1)
            if current in sections:
                errors.append(f"{file}:{lineno}: duplicate section {current}")
            sections.setdefault(current, 0)
            continue
        if current is None or current == "Contents":
            continue
        if not re.match(r"^\s*[-+*]\s", line):
            continue
        match = ENTRY.fullmatch(line)
        if match:
            name, url, description = match.groups()
        else:
            historical = HISTORICAL.fullmatch(line) if file == "deprecated.md" else None
            if historical and "unavailable" in historical.group(2).lower():
                name, description = historical.groups()
                url = None
            else:
                errors.append(f"{file}:{lineno}: expected a catalog entry in '- [Name](URL) - Description.' format")
                continue
        if not name.strip() or not DESCRIPTION.search(description):
            errors.append(f"{file}:{lineno}: entry requires a name and a description ending in a period")
        if url is not None:
            try:
                parsed = urlsplit(url)
                if parsed.scheme and (parsed.scheme not in ("http", "https") or not parsed.netloc):
                    raise ValueError("unsupported primary link")
                if not parsed.scheme and (not parsed.path or parsed.netloc):
                    raise ValueError("missing relative path")
            except ValueError:
                errors.append(f"{file}:{lineno}: invalid primary URL {url}")
                continue
        entries.append(Entry(file, lineno, name, url))
        sections[current] += 1
    expected = REQUIRED[file]
    present = tuple(section for section in sections if section in expected)
    if present != expected:
        errors.append(f"{file}: required catalog sections missing or out of order: {', '.join(expected)}")
    for section in expected:
        if section in sections and sections[section] == 0:
            errors.append(f"{file}: empty required section {section}")
    return entries, errors


def check_catalog(root: Path) -> tuple[list[str], dict[str, int]]:
    errors: list[str] = []
    counts: dict[str, int] = {}
    urls: dict[str, list[Entry]] = defaultdict(list)
    if not (root / "contributing.md").is_file():
        errors.append("Required document missing: contributing.md")
    for file in REQUIRED:
        path = root / file
        if not path.is_file():
            errors.append(f"Required document missing: {file}")
            continue
        entries, findings = scan_catalog(file, path.read_text(encoding="utf-8"))
        counts[file] = len(entries)
        errors.extend(findings)
        for entry in entries:
            if entry.url:
                urls[canonical_url(entry.url)].append(entry)
    for url, entries in urls.items():
        if len(entries) < 2:
            continue
        identities = {(entry.file, entry.name) for entry in entries}
        if len(entries) == len(identities) and identities == SHARED_REFERENCES.get(url):
            continue
        locations = ", ".join(f"{e.file}:{e.line} ({e.name})" for e in entries)
        errors.append(f"Duplicate primary URL {url}: {locations}")
    return errors, counts


def main() -> int:
    errors, counts = check_catalog(ROOT)
    for error in errors:
        print(f"FAIL: {error}", file=sys.stderr)
    print("Checked " + ", ".join(f"{count} entries in {file}" for file, count in counts.items()))
    if errors:
        return 1
    print("Catalog validation passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
