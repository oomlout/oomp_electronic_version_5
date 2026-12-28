"""Exercise the pinned studio and drawing adapters without writing any files."""
import csv
from importlib import import_module
import json
from pathlib import Path
import unittest
from unittest.mock import patch

from kicad_agents import display_drawing_studio as bridge


class DrawingStudioTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        try:
            import mitsuba as mi
            import numpy as np
        except ImportError:
            raise unittest.SkipTest("Use the intake render environment")
        cls.mi = mi
        cls.np = np
        mi.set_variant(bridge.studio.render_variant())
        cls.settings = json.loads(bridge.studio.STUDIO.read_bytes())

    def test_split_legend_preserves_literal_orientation_and_open_port(self):
        from PIL import Image, ImageFont
        from helper.render.studio import textures
        from kicad_agents import display_model_sgp30_2_5k as model
        mask = Image.new("L", (490, 490))
        font = ImageFont.truetype(str(textures.find_font("arialbd.ttf")), 120)
        spec = model.MARKING
        textures.draw_regions(mask, font, spec, "SGP30", model.BOUNDS)
        y, x = self.np.nonzero(self.np.asarray(mask))
        self.assertTrue(self.np.all((x-245)**2 + (y-245)**2 > 160**2))
        self.assertIsNotNone(mask.crop((380, 0, 485, 80)).getbbox())
        self.assertIsNone(mask.crop((380, 450, 485, 490)).getbbox())
        with self.assertRaisesRegex(ValueError, "literal"):
            textures.marking_regions(spec, "SGP40", model.BOUNDS)
        for x in (0, 3, float("nan"), False):
            bad = dict(spec, text_regions_mm=[["S", 0, 0, .2, .2], ["GP30", x, 0, .4, .2]])
            with self.assertRaises(ValueError):
                textures.marking_regions(bad, "SGP30", model.BOUNDS)

    def test_keyed_kls_header_has_ten_contacts_and_two_posts(self):
        from kicad_agents import display_model_kls1_202ce_10_t3_b_r as model
        groups = list(model.solids())
        contacts = [s for role, s in groups if role == "termination"]
        self.assertEqual(len(contacts), 10)
        ends = {(round(s.Center().x, 3), self.np.sign(s.Center().y)) for s in contacts}
        self.assertEqual(ends, {(n * 1.27, sign) for n in range(-2, 3) for sign in (-1, 1)})
        resin = [s for role, s in groups if role == "resin"]
        posts = [s.BoundingBox() for s in resin if s.BoundingBox().zmin < 0]
        self.assertEqual(len(posts), 2)
        for bounds, x in zip(sorted(posts, key=lambda b: b.xmin), (-1.905, 1.905)):
            self.assertAlmostEqual((bounds.xmin + bounds.xmax) / 2, x, places=5)
            self.assertAlmostEqual(bounds.ymin, -.40, places=5)
            self.assertAlmostEqual(bounds.ymax, .40, places=5)
            self.assertAlmostEqual(bounds.zmin, -.80, places=5)
        body, = [s for s in resin if s.BoundingBox().zmin > 0]
        self.assertFalse(body.isInside((0., -2.2, 4.)))
        self.assertTrue(body.isInside((0., 2.2, 4.)))
        self.assertTrue(body.isInside((1.2, -2.2, 4.)))

    def test_reviewed_marking_orientation(self):
        studio = bridge.studio
        recipes = json.loads(studio.RECIPES.read_bytes())
        queue = Path(__file__).resolve().parents[2] / "queue/next_300"
        reviews = json.loads((queue / "orientation.json").read_bytes())
        with (queue / "progress.csv").open(encoding="utf8") as f:
            rows = {int(row["rank"]): row for row in csv.DictReader(f)}
        indicators = {}
        for review in reviews:
            rank = review["rank"]
            with self.subTest(rank=rank):
                recipe = recipes[rows[rank]["catalogue_id"]]
                self.assertEqual(recipe["represented_mpn"], review["order"])
                angle = recipe["marking"]["rotation_degrees"]
                self.assertEqual(angle, review["rotation_degrees"])
                model = recipe["model"]
                path = model["relative_path"]
                if path not in indicators:
                    groups, lo, hi, _ = studio.load_coloured_step(studio.locate_model(path), model)
                    dot = self.np.mean(groups["pin_indicator"]["vertices"], axis=0)
                    indicators[path] = (dot - (lo + hi) / 2)[:2]
                x, y = indicators[path]
                # Express the STEP index in the reading frame of the inscription.
                for _ in range(angle // 90):
                    x, y = y, -x
                upper_right = rank in (11, 180, 201, 233, 234, 235)
                self.assertGreater(x if upper_right or rank == 49 else -x, 0)
                self.assertGreater(y if upper_right else -y, 0)

    def test_every_drawing_assembles_without_rendering(self):
        studio = bridge.studio
        recipes = json.loads(studio.RECIPES.read_bytes())
        count = 0
        with patch.object(self.mi, "render", side_effect=AssertionError("Image generation")), \
                patch.object(studio, "write_meshes", side_effect=AssertionError("Mesh output")):
            for key, recipe in recipes.items():
                if "studio_bridge_sha256" not in recipe["model"]:
                    continue
                with self.subTest(part=key):
                    from kicad_agents.intake_render import _REVIEWED_LED_RENDERERS
                    model = import_module("kicad_agents." + _REVIEWED_LED_RENDERERS[key]).model
                    self.assertEqual(model.PART, key)
                    self.assertEqual(bridge.recipe(model), recipe)
                    groups = dict.fromkeys(model.MATERIALS)
                    bridge.drawing_scene(groups, self.np.zeros(3), self.np.array(model.BOUNDS),
                                         recipe, self.settings, Path("."), 128, 1, model=model, check=True)
                    count += 1
        self.assertGreater(count, 0)

    def test_extra_mesh_and_coating_ink_reach_loader(self):
        from kicad_agents import display_model_mkl02z32vfg4 as model
        from types import SimpleNamespace
        sample = SimpleNamespace(MATERIALS=dict(model.MATERIALS, lens=("lens", [.1, .2, .3], .15)), INK=model.INK)
        groups = dict.fromkeys(sample.MATERIALS)
        recipe = dict(bridge.recipe(model), disable_bump_for=list(groups))
        class SceneReady(Exception):
            pass

        with patch.object(self.mi, "render", side_effect=AssertionError("Image generation")), \
                patch.object(bridge.studio, "write_meshes", return_value=3.) as writer, \
                patch.object(self.mi, "load_dict", side_effect=SceneReady) as loader:
            with self.assertRaises(SceneReady):
                bridge.drawing_scene(groups, self.np.zeros(3), self.np.array(model.BOUNDS),
                                     recipe, self.settings, Path("tmp"), 128, 1, model=sample, check=False)
        self.assertIs(writer.call_args.args[0], groups)
        scene = loader.call_args.args[0]
        self.assertEqual(Path(scene["drawing_lens"]["filename"]), Path("tmp/lens.obj"))
        self.assertEqual(scene["drawing_lens"]["bsdf"], bridge.surface(*sample.MATERIALS["lens"]))
        self.assertEqual(scene["coating"]["bsdf"]["ink"], bridge.surface(*model.INK))
        self.assertEqual(scene["coating"]["bsdf"]["weight"]["type"], "bitmap")


if __name__ == "__main__":
    unittest.main()
