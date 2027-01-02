"""Regression data captured in memory from the pre-migration implementations."""

from copy import deepcopy
import hashlib
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

import yaml

from helper._framework.discovery import ROOT, registry
from helper.catalogue import lookup


class TestMigration(unittest.TestCase):
    def test_six_pilots(self):
        import working_svg as svg
        import working_drawer_labels as labels
        from helper.label.layout import drawing_identity
        from kicad_agents.draw_dc_022b import make_svg

        expected = json.loads(
            Path(__file__).with_name("pilot_digests.json").read_bytes()
        )
        ids = sorted({key.split("/")[0] for key in expected if "/" in key})
        self.assertEqual(len(ids), 6)
        outputs = {"dc_drawing": make_svg()}
        for part_id in ids:
            part = yaml.safe_load(
                (ROOT / "parts" / part_id / "working.yaml").read_bytes()
            )
            choices = {c: k for c, k, _ in registry().explain(lookup(part_id))}
            phrase, code = drawing_identity(part)
            for category in ("dimension", "label", "three_d"):
                self.assertTrue(choices[category], part_id)
            for view in part["svg_details"]:
                thing = svg.svg_help.get_default_thing(**view)
                thing.update(deepcopy(part))
                if part_id == "electronic_connector_header_2_54_mm_pitch_through_hole_10_pin":
                    # The pilot predates the current explicit Pin_1 … Pin_10 names.
                    self.assertEqual({p["name"] for p in part["pins"].values()},
                                     {f"Pin_{n}" for n in range(1, 11)})
                    thing.pop("pins")
                getattr(svg, "get_" + view["svg_name"])(thing, **view)
                # Test today's identifiers, then compare all other properties
                # against the archived pre-migration component hashes.
                if view["filename_extra"].endswith("bip_39_3_word"):
                    # These links retain old filenames. The fourth row also
                    # changes the canvas, so test its actual print geometry.
                    shapes = thing["svg_components"]
                    width, height, _ = shapes[0]["size"]
                    rows = [s for s in shapes if s.get("style_name") == "label.word"]
                    self.assertEqual([s["text"] for s in rows], phrase.split())
                    for i, row in enumerate(rows):
                        x, y, _ = row["pos"]
                        self.assertLess(abs(x) + len(row["text"]) * row["size"] * .32, width / 2)
                        self.assertLess(abs(y) + row["size"] / 2, height / 2)
                        if i:
                            self.assertGreater(rows[i - 1]["pos"][1] - y, row["size"])
                    expected.pop(part_id + "/" + view["filename_extra"])
                    continue
                if view["filename_extra"].startswith("square"):
                    fields = {item.get("style_name"): item for item in thing["svg_components"]}
                    words = fields["label.summary_words"]
                    alpha = fields["label.summary_code"]
                    self.assertEqual((words["text"], alpha["text"]), (phrase, code))
                    words.update(text=part["bip_39_3_word_space"], size=2.8)
                if view["filename_extra"].startswith("square") or view["filename_extra"].endswith("md5_6_alpha"):
                    # The fixture predates the six-character OOMP display code.
                    self.assertTrue(any(item.get("text") == code for item in thing["svg_components"]))
                    for item in thing["svg_components"]:
                        if item.get("text") == code:
                            item["text"] = part.get("md5_6_alpha_legacy", part["md5_6_alpha"]).upper()
                outputs[part_id + "/" + view["filename_extra"]] = thing[
                    "svg_components"
                ]
            for size in labels.FORMATS:
                context = labels.layout(part)
                current = labels.render(context, size)
                self.assertIn(f'>{code}</text>', current)
                self.assertIn(f'>{phrase}</text>', current)
                # Compare the pre-MD5 context with the original migration hashes.
                # Saved legacy contexts lack the new field and used the full row.
                if part_id == "electronic_resistor_quarter_watt_through_hole_1000_ohm":
                    # The historical axial pilot preceded tolerance enrichment.
                    self.assertIn("+/-1%", current)
                    context = labels.layout(dict(part, electrical={}))
                context["bip39_size"] = labels.fit(part["bip_39_3_word_space"], 2.85)
                legacy = labels.render(context, size)
                legacy = legacy.replace(phrase, part["bip_39_3_word_space"])
                legacy = legacy.replace(f"; {code}</title>", "</title>")
                legacy = "\n".join(row for row in legacy.splitlines()
                                   if not row.startswith('<text id="md5-6"'))
                if part_id.endswith("_dc_022b"):
                    # The old connector label lost the second decimal point.
                    self.assertIn("2.1 mm x 5.5 mm", current)
                    legacy = legacy.replace("2.1 mm x 5.5 mm", "2.1 mm x 5 5 mm")
                outputs[part_id + "/" + size] = legacy

        self.assertEqual(outputs.keys(), expected.keys())
        for key, result in outputs.items():
            with self.subTest(view=key):
                payload = json.dumps(result, sort_keys=True, default=str).encode()
                self.assertEqual(hashlib.sha256(payload).hexdigest(), expected[key])

    def test_data_only_overrides(self):
        import zcode_part_details as intake

        part_id = "electronic_capacitor_1210_100_micro_farad"
        original = ROOT / intake.SOURCE / part_id / "working.yaml"
        part = yaml.safe_load(original.read_bytes())
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / part_id / "working.yaml"
            path.parent.mkdir()
            part["helpers"] = {"label": "label/capacitor"}
            path.write_text(yaml.safe_dump(part), encoding="utf-8")
            restored = intake.read_definition(path)
            self.assertEqual(registry().select("label", restored)[1], "explicit")
            for invalid in (
                {"label": "dimension/capacitor"},
                {"unknown": "label/generic"},
                {"dimension": "dimension/../escape"},
                ["label"],
            ):
                part["helpers"] = invalid
                path.write_text(yaml.safe_dump(part), encoding="utf-8")
                with self.assertRaises(ValueError):
                    intake.read_definition(path)

    def test_header_and_fallback(self):
        part = {
            "taxonomy_2": "connector",
            "taxonomy_3": "header",
            "taxonomy_4": "2_54_mm_pitch",
            "taxonomy_5": "through_hole",
            "package_drawing": {"body": [1, 2]},
        }
        from helper.catalogue import drawing

        self.assertEqual(drawing(part), "header_2_54")
        self.assertEqual(drawing(dict(part, taxonomy_7="socket")), "populated")
        for family, expected in (("crystal", "crystal"), ("unknown", "generic")):
            selected, _ = registry().select(
                "dimension", {"taxonomy_2": family, "drawing": "standard"}
            )
            self.assertEqual(selected.key, "dimension/" + expected)
