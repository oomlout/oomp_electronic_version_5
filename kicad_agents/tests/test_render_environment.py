import hashlib
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from kicad_agents import render_environment as setup


class RenderEnvironment(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.env = Path(tmp.name)
        self.python = self.env / "Scripts/python.exe"
        self.python.parent.mkdir()
        self.python.touch()
        self.marker = self.env / "requirements.sha256"
        self.digest = hashlib.sha256(setup.REQUIREMENTS.read_bytes()).hexdigest()

    def run_setup(self, *codes):
        with patch.object(setup.subprocess, "run") as run:
            run.side_effect = [subprocess.CompletedProcess([], c) for c in codes]
            self.assertEqual(setup.ensure_environment(self.env), self.python)
        self.assertEqual(self.marker.read_text(), self.digest)
        calls = [call.args[0] for call in run.call_args_list]
        self.assertTrue(all(args[0] == self.python for args in calls))
        self.assertEqual(calls[-1][-1], setup.PROBE)
        return calls

    def test_existing_python_without_install(self):
        calls = self.run_setup(0, 0, 0)
        self.assertIn("install", calls[1])
        self.assertEqual(calls[1][-1], setup.REQUIREMENTS)

    def test_current_hash_but_missing_import(self):
        self.marker.write_text(self.digest)
        calls = self.run_setup(1, 0, 0, 0)
        self.assertIn("cadquery", calls[0][-1])
        self.assertIn("install", calls[2])

    def test_current_and_healthy_skips_pip(self):
        self.marker.write_text(self.digest)
        self.assertEqual(len(self.run_setup(0)), 1)

    def test_bootstraps_missing_pip(self):
        calls = self.run_setup(1, 0, 0, 0)
        self.assertIn("ensurepip", calls[1])
        self.assertIn("install", calls[2])

    def test_broken_import_after_install_stops_before_worker(self):
        with self.assertRaisesRegex(SystemExit, "Render imports still failed"):
            self.run_setup(0, 0, 1)
        self.assertFalse(self.marker.exists())
