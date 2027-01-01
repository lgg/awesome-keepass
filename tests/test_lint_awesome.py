import unittest

from scripts.lint_awesome import AUXILIARY_SECTIONS, TITLE, prepare


def sample(body=""):
    return (
        f'<h1 align="center">{TITLE}</h1>\n\n'
        '<a href="https://awesome.re">\n'
        '  <img src="https://awesome.re/badge.svg" alt="Awesome"/>\n'
        '</a>\n\n' + body
    )


class AwesomeLintProfileTests(unittest.TestCase):
    def test_title_and_badge_are_adapted(self):
        result = prepare(sample("## Contents\n\n- [Projects](#projects)\n"))
        self.assertIn(f"# {TITLE} [![Awesome]", result)
        self.assertNotIn("<h1", result)
        self.assertIn("- [Projects](#projects)", result)
        self.assertEqual(result.count("https://awesome.re/badge.svg"), 1)

    def test_missing_title_or_badge_is_rejected(self):
        for text in (sample().replace(TITLE, "Other"), sample().replace("badge.svg", "other.svg")):
            with self.subTest(text=text), self.assertRaises(ValueError):
                prepare(text)

    def test_catalog_profile(self):
        result = prepare(sample("- [Historic](./doc/kdbx_format.html) - Reference.\n"))
        self.assertIn("https://github.com/lgg/awesome-keepass/blob/main/doc/kdbx_format.html", result)
        self.assertIn(" - Reference.", result)
        self.assertNotIn("awesome-list-item", result.splitlines()[0])

