import configparser
import json
import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
INTEGRATION = ROOT / "integrations" / "kit4initA145g"


class Kit4InitSubmoduleManifestTests(unittest.TestCase):
    def setUp(self):
        self.manifest = json.loads((INTEGRATION / "IMPORT_MANIFEST.json").read_text())
        self.config = configparser.ConfigParser(interpolation=None)
        self.config.read(ROOT / ".gitmodules")

    def test_all_expected_source_branches_are_pinned(self):
        expected = {
            "main",
            "feat/agentic-blocker-resolution",
            "feat/dirtyinit-sud-shim",
            "feat/disu-kali-production-rc1",
            "feat/kali-root-gui-prompt-spec-resolution",
            "feat/kernelsu-lkm-a146u",
            "feature/kali-nethunter",
        }
        records = self.manifest["branches"]
        self.assertEqual({r["source_branch"] for r in records}, expected)
        self.assertEqual(len(records), len(expected))

    def test_manifest_commit_and_path_metadata_is_complete(self):
        for record in self.manifest["branches"]:
            self.assertRegex(record["source_commit"], re.compile(r"^[0-9a-f]{40}$"))
            self.assertRegex(record["source_tree"], re.compile(r"^[0-9a-f]{40}$"))
            self.assertTrue(record["submodule_path"].startswith(
                "integrations/kit4initA145g/branches/"
            ))
            self.assertEqual(
                record["source_url"],
                "https://github.com/onnxscibroccoli/kit4initA145g/tree/"
                + record["source_branch"],
            )

    def test_gitmodules_and_manifest_match_exactly(self):
        sections = [
            (name, dict(self.config[name]))
            for name in self.config.sections()
            if name.startswith('submodule ')
        ]
        self.assertEqual(len(sections), 7)
        by_path = {values["path"]: values for _, values in sections}
        self.assertEqual(len(by_path), 7)
        for record in self.manifest["branches"]:
            entry = by_path[record["submodule_path"]]
            self.assertEqual(
                entry["url"], "https://github.com/onnxscibroccoli/kit4initA145g.git"
            )
            self.assertEqual(entry["branch"], record["source_branch"])

    def test_setup_documentation_is_present(self):
        readme = (INTEGRATION / "README.md").read_text()
        self.assertIn("git submodule update --init --recursive", readme)
        self.assertIn("IMPORT_MANIFEST.json", readme)


if __name__ == "__main__":
    unittest.main()
