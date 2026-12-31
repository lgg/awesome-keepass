import tempfile
import unittest
from pathlib import Path

from scripts.validate_catalog import REQUIRED, canonical_url, check_catalog, scan_catalog


class CatalogTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        (self.root / "contributing.md").write_text("# Guidelines\n", encoding="utf-8")
        for file, sections in REQUIRED.items():
            text = "# Catalog\n\n"
            for i, section in enumerate(sections):
                text += f"## {section}\n\n- [Project {i}](https://example.org/{file}/{i}) - Description.\n\n"
            (self.root / file).write_text(text, encoding="utf-8")

    def append(self, file, text):
        with (self.root / file).open("a", encoding="utf-8") as stream:
            stream.write(text + "\n")

    def test_valid_catalog(self):
        self.assertEqual(check_catalog(self.root), ([], {"README.md": 6, "deprecated.md": 4}))

    def test_duplicate_github_repository_alias(self):
        self.append("README.md", "- [First](https://github.com/Owner/Repo/) - Description.")
        self.append("deprecated.md", "- [Second](http://github.com/owner/repo.git) - Description.")
        self.assertTrue(any("Duplicate primary URL" in e for e in check_catalog(self.root)[0]))

    def test_shared_official_reference_is_allowed_only_for_named_pair(self):
        self.append("README.md", "- [KeePass](https://keepass.info/download.html) - Description.")
        self.append("deprecated.md", "- [KeePassMobile](https://keepass.info/download.html) - Historical port.")
        self.assertEqual(check_catalog(self.root)[0], [])
        self.append("README.md", "- [Another](https://keepass.info/download.html) - Description.")
        self.assertTrue(any("Duplicate primary URL" in e for e in check_catalog(self.root)[0]))

    def test_distinct_github_paths_are_preserved(self):
        self.assertNotEqual(canonical_url("https://github.com/a/b/tree/main/x"), canonical_url("https://github.com/a/b/tree/main/y"))

    def test_catalog_format_and_description(self):
        self.append("README.md", "- [Bad](https://example.org/bad)")
        self.append("README.md", "- [No period](https://example.org/no-period) - Description")
        errors, _ = check_catalog(self.root)
        self.assertTrue(any("expected a catalog entry" in e for e in errors))
        self.assertTrue(any("ending in a period" in e for e in errors))

    def test_missing_and_empty_sections(self):
        (self.root / "README.md").write_text("# Catalog\n\n## Clients\n", encoding="utf-8")
        errors, _ = check_catalog(self.root)
        self.assertTrue(any("sections missing or out of order" in e for e in errors))
        self.assertTrue(any("empty required section Clients" in e for e in errors))

    def test_missing_catalog(self):
        (self.root / "deprecated.md").unlink()
        self.assertIn("Required document missing: deprecated.md", check_catalog(self.root)[0])

    def test_historical_unavailable_source_and_local_document(self):
        self.append("deprecated.md", "- **Unavailable** - Historical tool; source unavailable.")
        self.append("README.md", "- [Documentation](./doc/example.md) - Local documentation.")
        self.assertEqual(check_catalog(self.root)[0], [])
        self.append("README.md", "- **Unavailable** - Historical tool; source unavailable.")
        self.assertTrue(any("expected a catalog entry" in e for e in check_catalog(self.root)[0]))

    def test_contents_is_not_a_catalog_entry(self):
        _, errors = scan_catalog("README.md", "## Contents\n- [Clients](#clients)\n")
        self.assertFalse(any("expected a catalog entry" in e for e in errors))


if __name__ == "__main__":
    unittest.main()
