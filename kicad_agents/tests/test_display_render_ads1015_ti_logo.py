"""Checks for the staging-only ADS1015 source-backed logo composition."""
from pathlib import Path
from unittest.mock import patch

from PIL import Image, ImageDraw
import pytest

from kicad_agents import display_render_ads1015_ti_logo as adapter


def fake_textures(marking, text, bounds, folder):
    upright = Image.new('L', (400, 400))
    ImageDraw.Draw(upright).rectangle((140, 180, 260, 210), fill=255)
    upright.transpose(Image.Transpose.ROTATE_270).save(Path(folder) / 'marking.png')
    return 'sentinel'


def test_logo_above_code_and_code_preserved(tmp_path):
    with patch.object(adapter, 'original_textures', fake_textures):
        assert adapter.create_textures({'rotation_degrees': 270}, 'BRPI', (3, 3, 1), tmp_path) == 'sentinel'
    with Image.open(tmp_path / 'marking.png') as raw:
        image = raw.transpose(Image.Transpose.ROTATE_90)
    assert image.crop((140, 180, 261, 211)).getbbox()
    assert image.crop((200, 0, 400, 180)).getbbox()
    assert not image.crop((0, 211, 400, 400)).getbbox()


def test_unexpected_code_and_orientation_fail_closed(tmp_path):
    for marking, text in [({'rotation_degrees': 270}, 'other'), ({'rotation_degrees': 0}, 'BRPI')]:
        with pytest.raises(ValueError):
            adapter.create_textures(marking, text, (3, 3, 1), tmp_path)
