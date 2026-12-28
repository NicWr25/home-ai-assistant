import unittest

from scripts.changes import COMPONENTS, SUITES, select
from scripts.check_docs import validate


class SelectionTests(unittest.TestCase):
    def test_docs_only(self):
        self.assertEqual(select(["README.md", "docs/AI.md"]), (True, set(), set()))

    def test_inference(self):
        self.assertEqual(
            select(["inference/src/sampling.py"]),
            (False, {"inference"}, {"backend-inference", "conversation"}),
        )

    def test_backend(self):
        self.assertEqual(select(["backend/src/main.py"]), (False, {"backend"}, set(SUITES)))

    def test_multiple_components_and_docs(self):
        self.assertEqual(
            select(["clients/macos/src/Audio.swift", "admin-web/README.md"]),
            (True, {"macos", "admin-web"},
             {"backend-macos", "backend-admin", "conversation", "administration"}),
        )

    def test_shared_paths_and_unknown_files(self):
        for path in [".github/workflows/ci.yml", "justfile", "contracts/api.json", "new/path"]:
            with self.subTest(path=path):
                self.assertEqual(select([path]), (True, set(COMPONENTS.values()), set(SUITES)))

    def test_root_tests(self):
        self.assertEqual(select(["tests/test_conversation.py"]), (False, set(), set(SUITES)))


class DocumentationTests(unittest.TestCase):
    def test_relative_paths_fragments_and_code(self):
        pages = {
            "README.md": "# Home\n[Guide](docs/)\n[Setup](docs/setup.md#quick-start)",
            "docs/setup.md": "# Quick start\n[Home](../README.md)\n```\n[Example](fake)\n```",
        }
        self.assertEqual(list(validate(set(pages), pages)), [])

    def test_invalid_documentation(self):
        for line in ["#Title", "### Jump", "```python", "[Link](missing.md)", "[Link](#missing)"]:
            with self.subTest(line=line):
                self.assertTrue(list(validate({"a.md"}, {"a.md": "# Title\n" + line})))
