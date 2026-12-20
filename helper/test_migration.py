"""Protect the mapping from published recipes to the modular implementations."""

from hashlib import sha256
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from helper._framework.discovery import ROOT, registry
from helper.catalogue import recipes, record
import working_oomp_populate_display_render as publication


class MigrationTests(unittest.TestCase):
    def test_all_reviewed_recipes_select_their_own_sources(self):
        checked = set()
        for part_id, recipe in recipes().items():
            part = record({"id": part_id})
            renderer, _ = registry().select("render", part)
            geometry, _ = registry().select("three_d", part)
            expected = "radial" if recipe["family"] == "radial_aluminum_capacitor" else "studio"
            self.assertEqual(renderer.key, "render/" + expected, part_id)
            if part["model_type"] == "step":
                self.assertEqual(geometry.key, "three_d/kicad_step", part_id)
                continue
            model = recipe["model"]
            self.assertEqual(part["model_type"], "py", part_id)
            pair = (model["relative_path"], model["sha256"], geometry.key)
            if pair in checked:
                continue
            for source in (ROOT / model["relative_path"], geometry.directory / "geometry.py"):
                self.assertEqual(sha256(source.read_bytes()).hexdigest(), model["sha256"], source)
            checked.add(pair)
        self.assertTrue(checked)

    def test_no_invented_model_or_studio_for_unknown_part(self):
        part = record({"id": "electronic_unknown"})
        for category in ("three_d", "render"):
            self.assertEqual(registry().select(category, part), (None, "unmatched"))
        for category in ("dimension", "label"):
            helper, reason = registry().select(category, part)
            self.assertEqual((helper.key, reason), (category + "/generic", "default"))

    def test_model_import_uses_helper_geometry(self):
        from kicad_agents import display_model_kento_3528r

        folder = registry().require("three_d/kento_3528r").directory
        self.assertEqual(Path(display_model_kento_3528r.__file__), folder / "geometry.py")

    def test_renderer_history_and_current_bundles(self):
        archived = "d7dab3e97bf09662361542e41411337ee90ac594a921b37ab37c42ebc903ea62"
        for name in ("display_render", "display_render_radial"):
            live = (ROOT / "kicad_agents" / (name + ".py")).read_bytes()
            digest = sha256(live).hexdigest()
            self.assertTrue(publication.renderer_source_available(digest), name)
            if name == "display_render":
                for version in (digest, archived):
                    self.assertTrue(publication.renderer_supports_marking(
                        version, {"underline_character": 0}
                    ))

    def test_missing_or_changed_texture_requires_an_exact_archive(self):
        with TemporaryDirectory() as folder, patch.object(publication, "ROOT", Path(folder)):
            name = "helper/render/studio/textures.py"
            texture = Path(folder) / name
            texture.parent.mkdir(parents=True)
            original = b"marking.get('underline_character')"
            digest = sha256(original).hexdigest()
            source = b"\nRENDER_SOURCES = " + json.dumps({name: digest}).encode()
            renderer = sha256(source).hexdigest()
            archive = Path(folder) / "source_file/display_render/renderer_versions"
            archive.mkdir(parents=True)
            (archive / (renderer + ".py")).write_bytes(source)
            self.assertFalse(publication.renderer_source_available(renderer))
            texture.write_bytes(original)
            self.assertTrue(publication.renderer_source_available(renderer))
            texture.write_bytes(b"changed")
            self.assertFalse(publication.renderer_source_available(renderer))
            (archive / (digest + ".py")).write_bytes(original)
            self.assertTrue(publication.renderer_supports_marking(
                renderer, {"underline_character": 0}
            ))
