"""Composition checks for the unregistered AR1100 marking adapter."""
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from PIL import Image, ImageDraw
from kicad_agents import display_render_ar1100_symbols as adapter

class SymbolCompositionTest(unittest.TestCase):
    def create_base(self, marking, text, bounds, folder):
        im=Image.new("L",(512,512),0)
        upright=Image.new("L",(512,512),0)
        draw=ImageDraw.Draw(upright)
        draw.rectangle((210,200,300,220),fill=255)
        draw.rectangle((230,230,280,250),fill=255)
        upright.transpose(Image.Transpose.ROTATE_270).save(Path(folder)/"marking.png")
        return {"test":True}

    def test_both_symbols_are_composed(self):
        with tempfile.TemporaryDirectory() as d, patch.object(adapter,"original_textures",self.create_base):
            adapter.create_textures({"rotation_degrees":270},"AR1100\nI/SS",[7.8,7.2,2],d)
            im=Image.open(Path(d)/"marking.png").convert("L").transpose(Image.Transpose.ROTATE_90)
            self.assertGreater(sum(1 for value in im.crop((150,230,210,260)).getdata() if value),20)
            self.assertGreater(sum(1 for value in im.crop((300,230,365,260)).getdata() if value),20)

    def test_rejects_other_code_and_changed_artwork(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(ValueError): adapter.create_textures({"rotation_degrees":270},"AR1101",[7,7,2],d)
            with patch.object(adapter.renderer,"digest",return_value="changed"):
                with self.assertRaises(ValueError): adapter.create_textures({"rotation_degrees":270},"AR1100\nI/SS",[7,7,2],d)

if __name__=="__main__": unittest.main()
