import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from kicad_agents import render_missing as runner


class MissingRenders(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / "checkout"
        self.work = Path(temp.name) / "external"
        self.work.mkdir()
        self.enterContext(patch.object(runner, "WORK", self.work))
        self.recipe = {"family": "ic", "model": {"relative_path": "test.step"}}
        self.key = "electronic_test"
        self.output = runner.staged(self.key)
        self.add_part(self.key)

    def add_part(self, key):
        record = self.root / "config/zcode_part_details" / key / "working.yaml"
        record.parent.mkdir(parents=True)
        record.touch()

    def bundle(self, folder):
        folder.mkdir(parents=True, exist_ok=True)
        for name in runner.ARTIFACTS:
            (folder / name).write_bytes(b"image")
        studio = {"part_id": self.key, "purpose": "display_only", "recipe": self.recipe,
                  "recipe_sha256": hashlib.sha256(json.dumps(self.recipe, sort_keys=True).encode()).hexdigest(),
                  "artifacts": {name: {"sha256": runner.digest(folder / name)}
                                for name in ("render.png", "preview.webp")}}
        (folder / "manifest.json").write_text(json.dumps(studio))
        mat = {"part_id": self.key, "inputs": {"manifest.json": runner.digest(folder / "manifest.json")},
               "artifacts": {name: runner.digest(folder / name) for name in ("mat.png", "mat_preview.webp")}}
        (folder / "mat_manifest.json").write_text(json.dumps(mat))

    def test_discovery_tracks_new_batches_split_variants_and_added_parts(self):
        recipes = {self.key: self.recipe}
        self.assertEqual(runner.discover(self.root, recipes)["pending"], [self.key])
        path = self.root / "queue/another_batch/progress.csv"
        path.parent.mkdir(parents=True)
        path.write_text("status,catalogue_id\nscene prepared,electronic_test | electronic_variant\n"
                        "research,electronic_hold\npending,electronic_wait\n")
        self.add_part("electronic_new")
        self.add_part("electronic_draft")
        recipes.update(electronic_variant={}, electronic_new={})
        groups = runner.discover(self.root, recipes)
        self.assertEqual(groups["pending"], ["electronic_new", self.key, "electronic_variant"])
        self.assertEqual(groups["no_recipe"], ["electronic_draft"])

    def test_older_catalogue_parts_and_repairs_are_discovered(self):
        key = "electronic_older"
        record = self.root / "parts_source" / key / "working.yaml"
        record.parent.mkdir(parents=True)
        record.touch()
        self.recipe["package"] = "bga_144"
        recipes = {key: self.recipe, self.key: self.recipe}
        published = self.root / "parts" / self.key / runner.DISPLAY
        self.bundle(published)
        groups = runner.discover(self.root, recipes)
        self.assertEqual(groups["pending"], [key])
        self.assertEqual(groups["published"], [self.key])
        (published / "mat.png").unlink()
        self.assertEqual(runner.discover(self.root, recipes)["refresh"], [self.key])
        self.assertTrue((published / "render.png").is_file())

    def test_discovery_defers_unknown_renderer_and_changed_evidence(self):
        bad = dict(self.recipe, marking={"evidence": {"file": "record.md", "sha256": "stale"}})
        drawing = dict(self.recipe, model={"relative_path": "kicad_agents/display_model_unknown.py"})
        recipes = {"missing": drawing, "bad": bad, "ok": self.recipe}
        groups = {"pending": ["missing", "ok"], "refresh": ["bad"], "pinout": [], "ready": []}
        (self.root / "record.md").write_text("changed")
        with patch.object(runner, "ROOT", self.root):
            review = runner.filter_jobs(groups, recipes)
        self.assertEqual(groups["pending"], ["ok"])
        self.assertEqual(groups["refresh"], [])
        self.assertEqual(groups["review"], ["bad", "missing"])
        self.assertIn("Source hash mismatch", review["bad"])
        self.assertIn("no registered renderer", review["missing"])

    def test_ready_bundle_detects_damage_stale_and_protects_published(self):
        def status(recipe):
            return next(name for name, ids in runner.discover(self.root, {self.key: recipe}).items() if ids)

        self.bundle(self.output)
        self.assertEqual(status(self.recipe), "ready")
        self.assertEqual(status({"family": "changed"}), "refresh")
        (self.output / "mat.png").write_bytes(b"bad")
        self.assertEqual(status(self.recipe), "refresh")
        (self.output / "mat_manifest.json").unlink()
        self.assertEqual(status(self.recipe), "refresh")
        published = self.root / "parts" / self.key / runner.DISPLAY
        published.mkdir(parents=True)
        (published / "render.png").touch()
        self.assertEqual(status(self.recipe), "published")

    def test_only_matching_archived_step_is_selected(self):
        archive = self.root / "source_file/display_render/kicad-10.0.5"
        archive.mkdir(parents=True)
        step = archive / "test.step"
        step.write_bytes(b"reviewed")
        self.recipe["model"]["sha256"] = runner.digest(step)
        proof = self.root / "record.md"
        proof.write_text("evidence")
        self.recipe["marking"] = {"evidence": {"file": proof.name, "sha256": runner.digest(proof)}}
        with patch.object(runner, "ROOT", self.root), patch("kicad_agents.display_render.locate_model") as locate:
            self.assertEqual(runner.check_inputs(self.key, self.recipe), archive)
            locate.assert_not_called()
            step.write_bytes(b"changed")
            locate.return_value = step
            with self.assertRaisesRegex(ValueError, "Source hash mismatch"):
                runner.check_inputs(self.key, self.recipe)
            locate.assert_called_once_with(step.name)

    def test_registered_drawing_without_separate_queue_must_match_recipe(self):
        source = self.root / "kicad_agents/model.py"
        source.parent.mkdir()
        source.write_bytes(b"reviewed")
        relative = source.relative_to(self.root).as_posix()
        model = {"relative_path": relative, "sha256": runner.digest(source), "studio_bridge_sha256": "bridge"}
        proof = {"file": relative, "sha256": runner.digest(source)}
        recipe = dict(self.recipe, model=model, marking={"evidence": proof})
        with (patch.object(runner, "ROOT", self.root),
              patch.dict(runner._REVIEWED_LED_RENDERERS, {self.key: "display_render_test"}),
              patch("importlib.import_module") as load):
            load.return_value.PART = self.key
            load.return_value.recipe.return_value = recipe
            runner.check_inputs(self.key, recipe)
            load.assert_called_once_with("kicad_agents.display_render_test")
            load.return_value.recipe.return_value = {}
            with self.assertRaisesRegex(ValueError, "Registered drawing differs"):
                runner.check_inputs(self.key, recipe)

    def test_install_only_generated_outputs_and_restore_if_move_fails(self):
        staged, backup = self.root / "stage", self.root / "previous"
        self.bundle(staged)
        self.bundle(self.output)
        extra = self.output / "notes.txt"
        extra.touch()
        with self.assertRaises(ValueError):
            runner.install(staged, self.output, backup)
        self.assertTrue(extra.exists())
        extra.unlink()
        rename = Path.rename

        def fail_once(path, target):
            if path == staged:
                raise OSError("interrupted")
            rename(path, target)

        with patch.object(Path, "rename", fail_once), self.assertRaises(OSError):
            runner.install(staged, self.output, backup)
        self.assertTrue(runner.complete(self.output, self.key, self.recipe))
        runner.install(staged, self.output, backup)
        self.assertTrue(runner.complete(backup, self.key, self.recipe))
        self.assertTrue(runner.complete(self.output, self.key, self.recipe))

    def test_launch_starts_external_batch_and_dry_run_does_not(self):
        recipes = self.root / runner.RECIPES
        recipes.parent.mkdir(parents=True)
        recipes.write_text(json.dumps({self.key: self.recipe}))
        with (patch.object(runner, "ROOT", self.root),
              patch.object(runner, "environment", return_value=self.work / "python.exe"),
              patch.dict(runner.os.environ, COMSPEC="cmd.exe"),
              patch.object(runner.subprocess, "call", return_value=0) as start):
            args = runner.argparse.Namespace(limit=None, preflight=False, dry_run=True, publish_ready=False)
            runner.launch(args)
            start.assert_not_called()
            args.dry_run = False
            runner.launch(args)
            start.assert_called_once()
            run = start.call_args.kwargs["cwd"]
            self.assertEqual(run.parent, self.work)
            self.assertEqual(runner.read(run / "queue.json"), [self.key])
            self.assertEqual(start.call_args.args[0][-1], "run_queue.bat")
            self.assertIn("--worker", (run / "run_queue.bat").read_text())
            self.assertFalse(self.output.exists())

    def test_ready_moves_to_parts_without_blender_and_rerun_skips(self):
        recipes = self.root / runner.RECIPES
        recipes.parent.mkdir(parents=True)
        recipes.write_text(json.dumps({self.key: self.recipe}))
        self.bundle(self.output)
        target = self.root / "parts" / self.key / runner.DISPLAY
        with patch.object(runner, "ROOT", self.root), patch.object(runner, "environment") as setup:
            with patch.object(runner, "check_inputs"):
                self.assertEqual(runner.process(self.work, self.key, self.recipe, True, None), "ready")
            self.assertFalse(target.exists())
            args = runner.argparse.Namespace(limit=None, preflight=False, dry_run=False, publish_ready=True)
            self.assertEqual(runner.launch(args), 0)
            setup.assert_not_called()
            self.assertTrue(runner.complete(target, self.key, self.recipe))
            self.assertFalse(self.output.exists())
            self.assertFalse((self.root / "queue").exists())
            self.assertEqual(runner.process(self.work, self.key, self.recipe, False, None), "skipped")

    def test_render_stays_external_until_success_and_can_retry_publication(self):
        recipes = self.root / runner.RECIPES
        recipes.parent.mkdir(parents=True)
        recipes.write_text(json.dumps({self.key: self.recipe}))
        target = self.root / "parts" / self.key / runner.DISPLAY
        target.mkdir(parents=True)
        notes = target / "keep.txt"
        notes.touch()

        def render(command, **kwargs):
            self.assertFalse((target / "render.png").exists())
            folder = Path(command[-1])
            self.assertTrue(folder.is_relative_to(self.work))
            if command[-2] == "--output":
                self.bundle(folder)

        with (patch.object(runner, "ROOT", self.root), patch.object(runner, "check_inputs", return_value=None),
              patch.object(runner.subprocess, "run", side_effect=render) as run):
            with self.assertRaisesRegex(ValueError, "other files"):
                runner.process(self.work, self.key, self.recipe, False, None)
            self.assertTrue(notes.exists())
            self.assertTrue(runner.complete(self.output, self.key, self.recipe))
            notes.unlink()
            self.assertEqual(runner.process(self.work, self.key, self.recipe, False, None), "published")
            self.assertEqual(run.call_count, 2)
            self.assertTrue(runner.complete(target, self.key, self.recipe))

    def test_corrupt_staging_preserves_published_and_queued_files(self):
        target = self.root / "parts" / self.key / runner.DISPLAY
        self.bundle(target)
        self.bundle(self.output)
        (self.output / "render.png").write_bytes(b"unfinished")
        with patch.object(runner, "ROOT", self.root), self.assertRaisesRegex(ValueError, "incomplete"):
            runner.publish(self.work, self.key, self.recipe)
        self.assertTrue(runner.complete(target, self.key, self.recipe))
        self.assertTrue(self.output.exists())

    def test_refresh_backs_up_only_display_render_and_keeps_siblings(self):
        self.recipe["package"] = "bga_144"
        target = self.root / "parts" / self.key / runner.DISPLAY
        self.bundle(target)
        sibling = target.parent / "keep.txt"
        sibling.write_text("other output")
        (target / "mat.png").write_bytes(b"old")
        self.bundle(self.output)
        with patch.object(runner, "ROOT", self.root):
            self.assertEqual(runner.publish(self.work, self.key, self.recipe), "published")
        self.assertEqual((self.work / "previous" / self.key / "mat.png").read_bytes(), b"old")
        self.assertEqual(sibling.read_text(), "other output")
        self.assertTrue(runner.complete(target, self.key, self.recipe))
        self.assertFalse(self.output.parents[1].exists())

    def test_checkout_on_another_drive_keeps_previous_outputs_in_run_folder(self):
        staged, backup = self.root / "stage", self.root / "previous"
        self.bundle(staged)
        self.bundle(self.output)
        (self.output / "mat.png").write_bytes(b"prior")
        with patch.object(runner, "same_volume", return_value=False):
            runner.install(staged, self.output, backup)
        self.assertFalse(staged.exists())
        self.assertEqual((backup / "mat.png").read_bytes(), b"prior")
        self.assertTrue(runner.complete(self.output, self.key, self.recipe))
        self.assertEqual(list(self.output.parent.iterdir()), [self.output])

    def test_worker_continues_after_failure(self):
        keys = [self.key, "electronic_next"]
        recipes = self.root / runner.RECIPES
        recipes.parent.mkdir(parents=True)
        recipes.write_text(json.dumps(dict.fromkeys(keys, self.recipe)))
        (self.root / "queue.json").write_text(json.dumps(keys))
        with (patch.object(runner, "ROOT", self.root), patch.object(runner, "blender_path", return_value="test"),
              patch.object(runner, "process", side_effect=[ValueError("bad source"), "rendered"])):
            self.assertEqual(runner.worker(self.root, False), 1)
        rows = (self.root / "results.jsonl").read_text().splitlines()
        self.assertEqual([json.loads(row)["status"] for row in rows], ["failed", "rendered"])

    def test_radial_backend_selection(self):
        from helper.render.radial.scene import render_variant
        from types import SimpleNamespace

        devices = SimpleNamespace(CUDA="CUDA", LLVM="LLVM")
        available = {"CUDA", "LLVM"}
        dr = SimpleNamespace(JitBackend=devices, has_backend=available.__contains__)
        with patch.dict("sys.modules", drjit=dr), patch.dict(runner.os.environ):
            for mode in ("auto", "auto_cuda", "cuda"):
                runner.os.environ["OOMP_RENDER_BACKEND"] = mode
                self.assertEqual(render_variant(), "cuda_ad_rgb")
            runner.os.environ["OOMP_RENDER_BACKEND"] = "scalar"
            self.assertEqual(render_variant(), "scalar_rgb")
            available.remove("CUDA")
            runner.os.environ["OOMP_RENDER_BACKEND"] = "cuda"
            with self.assertRaises(RuntimeError):
                render_variant()
            runner.os.environ["OOMP_RENDER_BACKEND"] = "auto"
            self.assertEqual(render_variant(), "llvm_ad_rgb")
            available.clear()
            self.assertEqual(render_variant(), "scalar_rgb")

    def test_routes_radial_standard_registered_and_rejects_unknown_drawing(self):
        path = self.root / "out"
        self.assertEqual(runner.studio_args(self.key, self.recipe, path), ["display_render", self.key, "--output", str(path)])
        radial = dict(self.recipe, family=runner.RADIAL)
        self.assertEqual(runner.studio_args(self.key, radial, path)[0], "display_render_radial")
        drawing = {"model": {"relative_path": "kicad_agents/display_model_test.py"}}
        with self.assertRaises(ValueError):
            runner.studio_args(self.key, drawing, path)
        with patch.dict(runner._REVIEWED_LED_RENDERERS, {self.key: "display_render_test"}):
            self.assertEqual(runner.studio_args(self.key, drawing, path), ["display_render_test", "--output", str(path)])
