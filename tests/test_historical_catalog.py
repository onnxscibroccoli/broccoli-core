"""Synthetic history tests: no historical tool payloads are executed."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "historical_catalog.py"

class HistoricalCatalogTests(unittest.TestCase):
    def test_deleted_renamed_aliased_and_branch_only_paths(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            repo = root / "repo"
            repo.mkdir()
            def git(*args):
                return subprocess.check_output(
                    ["git", "-c", "core.hooksPath=/dev/null", "-C", str(repo), *args],
                    stderr=subprocess.PIPE,
                ).decode().strip()
            git("init", "-b", "main")
            git("config", "user.email", "fixture@example.invalid")
            git("config", "user.name", "Fixture")
            (repo / "tools").mkdir()
            (repo / "tools" / "old.sh").write_text("fixture only\n")
            git("add", ".")
            git("commit", "-m", "initial")
            old_commit = git("rev-parse", "HEAD")
            old_blob = git("rev-parse", "HEAD:tools/old.sh")
            git("branch", "archive")
            git("mv", "tools/old.sh", "tools/new.sh")
            (repo / "alias").mkdir()
            (repo / "alias" / "copy.sh").write_text("fixture only\n")
            git("add", ".")
            git("commit", "-m", "rename and alias")
            git("rm", "tools/new.sh")
            git("commit", "-m", "delete")
            git("checkout", "archive")
            (repo / "branch-only.py").write_text("# fixture only\n")
            git("add", ".")
            git("commit", "-m", "archive-only")
            git("checkout", "main")
            out = root / "catalog"
            subprocess.run([sys.executable, str(SCRIPT), "--repo", str(repo),
                            "--out", str(out)], check=True, capture_output=True)
            def read(name):
                return [json.loads(line) for line in (out / name).read_text().splitlines()]
            rows = read("historical-paths.jsonl")
            by_path = {r["path"]: r for r in rows}
            for path in ("tools/old.sh", "tools/new.sh", "alias/copy.sh"):
                self.assertEqual(by_path[path]["oid"], old_blob)
            self.assertIn("branch-only.py", by_path)
            self.assertIn(old_commit, {r["commit"] for r in read("commits.jsonl")})
            self.assertEqual(len(rows), len({(r["path"],r["mode"],r["type"],r["oid"]) for r in rows}))
            tools = read("tool-paths.jsonl")
            self.assertEqual({r["path"] for r in tools}, set(by_path))
            summary = json.loads((out / "summary.json").read_text())
            self.assertEqual(summary["historical_paths"], len(rows))
            self.assertEqual(summary["tool_path_versions"], len(tools))
            self.assertEqual(summary["runtime_acceptance"], "NOT_RUN")

if __name__ == "__main__":
    unittest.main()
