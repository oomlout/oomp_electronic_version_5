"""Check the studio and measuring mat inputs without invoking a renderer."""
from types import SimpleNamespace
import unittest
from unittest.mock import Mock, patch

from kicad_agents import display_package_studio as package


class PackageStudioTests(unittest.TestCase):
    def test_clear_lens_and_pins_reach_mat(self):
        lens = ("lens", [.7, .8, .9], .1)
        pins = ("metal", [.5, .6, .7], .3)
        model = SimpleNamespace(MATERIALS={"coating": lens, "termination": pins})
        materials = {"coating": {"type": "blendbsdf"}, "termination": {}}
        with patch.object(package, "_scene", return_value=(None, {"materials": materials})):
            package.drawing_scene(model=model, check=False)
        self.assertEqual(materials["coating"]["spec_trans"], .96)
        self.assertEqual(materials["termination"], package.drawing.surface(*pins))
        self.assertEqual(package.drawing.surface(*lens)["spec_trans"], .24)

    def test_marked_coating_retains_ink(self):
        model = SimpleNamespace(MATERIALS={"coating": ("plastic", [.2] * 3, .4)},
                                MARKING={"text": "123"})
        blend = {"type": "blendbsdf", "ink": {}, "body": {}}
        materials = {"coating": blend}
        with patch.object(package, "_scene", return_value=(None, {"materials": materials})):
            package.drawing_scene(model=model, check=False)
        self.assertIs(materials["coating"], blend)

    def test_turn_only_applies_in_studio(self):
        shape = Mock()
        model = SimpleNamespace(STUDIO_TURN=True, solids=lambda: [("body", shape)])
        with patch.object(package.drawing, "main") as run:
            run.side_effect = lambda m, adapter: self.assertEqual(
                list(m.solids()), [("body", shape.rotate.return_value)])
            package.main(model, "adapter")
        shape.rotate.assert_called_once_with((0, 0, 0), (0, 0, 1), 180)
        self.assertEqual(model.solids(), [("body", shape)])
