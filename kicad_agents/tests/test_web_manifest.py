import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import yaml

import working_oomp
from kicad_agents.web_manifest_action import build_web_manifest
from kicad_agents.part_file_table import file_table
from kicad_agents import archive_header_reference


class WebManifestTests(unittest.TestCase):
    def test_archived_reference_keeps_download_links_without_thumbnails(self):
        original = "data/model_3d_render.png"
        archived = "data/archive/model_3d_render.png"
        studio = "data/display_render/render.png"
        table = file_table({original, archived, studio})
        self.assertIn(f'[PNG]({original})', table)
        self.assertIn(f'[PNG]({archived})', table)
        self.assertNotIn(f'<img src="{original}"', table)
        self.assertNotIn(f'<img src="{archived}"', table)
        self.assertIn(f'<img src="{studio}"', table)
        self.assertIn(f'<img src="{original}"', file_table({original}))

    def test_archived_arrangement_retains_links_without_competing_thumbnails(self):
        original = "data/model_3d_arrangement.png"
        archived = "data/archive/model_3d_arrangement.png"
        reference = "data/archive/model_3d_render.png"
        studio = "data/display_render/render.png"
        table = file_table({original, archived, reference, studio})
        self.assertIn(f'[PNG]({original})', table)
        self.assertIn(f'[PNG]({archived})', table)
        self.assertNotIn(f'<img src="{original}"', table)
        self.assertNotIn(f'<img src="{archived}"', table)
        self.assertIn(f'<img src="{studio}"', table)
        self.assertIn(f'<img src="{original}"', file_table({original}))

    def test_arrangement_archive_preserves_files_and_is_idempotent(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            part = 'electronic_connector_test_vertical'
            source = root / 'parts_source' / part
            page = root / 'parts' / part / 'data'
            source.mkdir(parents=True)
            page.mkdir(parents=True)
            data = {'model_3d': {'provenance': 'data/model_3d_source.json',
                                 'arrangement_render': 'data/model_3d_arrangement.png'},
                    'file_copy': [{'file_destination': 'original', 'file_source': 'source'}]}
            (source / 'working.yaml').write_text(yaml.safe_dump(data), encoding='utf-8')
            for name in ('model_3d_render.png', 'model_3d_source.json', 'model_3d_arrangement.png'):
                (source / name).write_bytes(name.encode())
                (page / name).write_bytes(name.encode())
            with patch.object(archive_header_reference, 'ROOT', root):
                archive_header_reference.archive(part)
                first = (source / 'working.yaml').read_bytes()
                archive_header_reference.archive(part)
                self.assertEqual(first, (source / 'working.yaml').read_bytes())
            updated = yaml.safe_load(first)
            self.assertEqual(updated['model_3d']['archived_arrangement'], 'data/archive/model_3d_arrangement.png')
            self.assertEqual(len(updated['file_copy']), 4)
            for name in ('model_3d_render.png', 'model_3d_source.json', 'model_3d_arrangement.png'):
                self.assertEqual((source / 'archive' / name).read_bytes(), (source / name).read_bytes())
                self.assertEqual((page / 'archive' / name).read_bytes(), (source / name).read_bytes())

    def test_manifest_has_metadata_inventory_stats_descriptions_and_urls(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            part_directory = Path(temporary_directory) / "electronic_test_part"
            (part_directory / "data").mkdir(parents=True)
            working = {
                "id": "electronic_test_part",
                "name_readable": "Electronic test part",
                "taxonomy_1": "electronic",
                "taxonomy_2": "resistor",
                "dimensions_mm": {"length": 1.6, "width": 0.8},
                "pins": {"pin_1": {"name": "one"}, "pin_2": {"name": "two"}},
                "oomlout_ai_roboclick_1": {
                    "actions": [{"command": "example", "file_output": "data/missing.svg"}],
                    "file_test": "data/present.svg",
                },
            }
            (part_directory / "working.yaml").write_text(yaml.safe_dump(working), encoding="utf-8")
            page = part_directory / "README.md"
            page.write_text("# Test\n\n## Files\n\n<!-- oomp-part-file-table -->\n"
                            "<!-- /oomp-part-file-table -->\n", encoding="utf-8")
            (part_directory / "data" / "present.svg").write_text("<svg/>", encoding="utf-8")

            # Roboclick resolves file_output to an absolute path before it
            # launches run_python; cover that real invocation shape here.
            action_details = {
                "directory": str(part_directory),
                "file_output": str(part_directory / "web.yaml"),
            }
            manifest = build_web_manifest(action_details)
            first_render = (part_directory / "web.yaml").read_bytes()
            build_web_manifest(action_details)

            self.assertEqual((part_directory / "web.yaml").read_bytes(), first_render)
            table = page.read_text(encoding="utf-8")
            self.assertIn('| Image type | Image | Link |', table)
            self.assertIn('[SVG](data/present.svg)', table)
            self.assertNotIn('data/missing.svg', table)
            self.assertIn('[YAML](web.yaml)', table)
            self.assertEqual(manifest["id"], "electronic_test_part")
            self.assertEqual(manifest["highlights"]["pin_count"], 2)
            self.assertEqual(manifest["file_stats"]["file_count"], 3)
            self.assertNotIn("total_size", manifest["file_stats"])
            self.assertNotIn("total_size_bytes", manifest["file_stats"])
            self.assertNotIn("oomlout_ai_roboclick_1", manifest["metadata"])
            self.assertEqual([item["path"] for item in manifest["files"]], ["data/present.svg", "README.md", "working.yaml"])
            readme = next(item for item in manifest["files"] if item["path"] == "README.md")
            self.assertIn("Human-readable overview", readme["description"])
            self.assertNotIn("size", readme)
            self.assertNotIn("size_bytes", readme)
            self.assertEqual(readme["media_type"], "text/markdown")
            self.assertEqual(
                readme["github_url"],
                "https://github.com/oomlout/oomp_electronic_version_5/blob/main/parts/electronic_test_part/README.md",
            )
            self.assertTrue(manifest["links"]["manifest_github"].endswith("/electronic_test_part/web.yaml"))
            declared = {item["path"]: item for item in manifest["generation"]["declared_outputs"]}
            self.assertTrue(declared["data/present.svg"]["available"])
            self.assertFalse(declared["data/missing.svg"]["available"])

    def test_web_manifest_action_is_always_run_and_appended(self):
        part = {"oomlout_ai_roboclick_1": {"actions": []}}
        count = working_oomp.add_web_manifest_action(part, 1)

        self.assertEqual(count, 2)
        final_mode = part["oomlout_ai_roboclick_2"]
        self.assertTrue(final_mode["always_run_on_regeneration"])
        self.assertEqual(final_mode["file_test"], "")
        self.assertEqual(final_mode["actions"][0]["command"], "run_python")
        self.assertEqual(final_mode["actions"][0]["file_python"], "kicad_agents/web_manifest_action.py")
        self.assertEqual(final_mode["actions"][0]["manifest_config"], "config_web_manifest.yaml")


if __name__ == "__main__":
    unittest.main()
