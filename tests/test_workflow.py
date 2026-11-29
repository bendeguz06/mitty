"""Guard the CLI, lab database, and checker boundaries during refactors."""
import io
import json
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from contextlib import closing, redirect_stdout
from pathlib import Path
from unittest.mock import patch

from mitty.lean import PROMPT, inspect_traces
from mitty.runner import run


class LabWorkflowTest(unittest.TestCase):
    def test_cli_and_runner_share_existing_lab(self):
        with tempfile.TemporaryDirectory() as tmp:
            lab = Path(tmp) / "demo.lab"
            sheet = Path(tmp) / "sheet.txt"
            sheet.write_text("Assume P and P → Q. Show Q.")
            cli = [sys.executable, "-m", "mitty", "--lab", str(lab)]
            subprocess.run([*cli, "init", str(sheet)], check=True, capture_output=True)
            subprocess.run([*cli, "add-agent", "Ada", "--provider", "openai",
                            "--model", "test-model", "--role", "formalizer"],
                           check=True, capture_output=True)
            with closing(sqlite3.connect(lab)) as db:
                db.row_factory = sqlite3.Row
                with patch("mitty.runner.agent_response", return_value=("Draft", {}, "draft")), redirect_stdout(io.StringIO()):
                    self.assertEqual(run(db), 0)
                run_id = db.execute("SELECT run FROM outputs").fetchone()[0]
            result = subprocess.check_output([*cli, "results", run_id], text=True)
            self.assertEqual(json.loads(result)[0]["body"], "Draft")
            trace = subprocess.check_output([*cli, "trace", run_id], text=True)
            self.assertIn("Ada checkpoint []", trace)

    @unittest.skipUnless(shutil.which("lean"), "Lean is required for kernel replay")
    def test_pinned_kernel_accepts_and_rejects(self):
        for policy in ("checkpoint", "each"):
            with self.subTest(policy=policy):
                self.assertEqual(inspect_traces(PROMPT, policy)[0]["status"], "kernel-checked")
                invalid = PROMPT.replace('["h2","h1"]', '["h1"]')
                self.assertEqual(inspect_traces(invalid, policy)[0]["status"], "rejected")
