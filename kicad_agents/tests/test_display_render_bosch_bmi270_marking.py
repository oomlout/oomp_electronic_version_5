from pathlib import Path
from unittest.mock import patch

from PIL import Image, ImageDraw
import pytest

from kicad_agents import display_render_bosch_bmi270_marking as adapter


def test_fixed_mark_is_shifted_to_pin_one_line(tmp_path):
    def original(marking, text, bounds, folder):
        image = Image.new('L', (1024, 512), 0)
        ImageDraw.Draw(image).rectangle((350, 240, 400, 270), fill=255)
        image.save(Path(folder) / 'marking.png')
        return {'file': 'font'}

    with patch.object(adapter, 'original_textures', original):
        result = adapter.create_textures({'offset_x_mm': -.35}, '5', [3, 2.5, .83], tmp_path)
    assert result == {'file': 'font'}
    with Image.open(tmp_path / 'marking.png') as mask:
        assert mask.getbbox() == (350, 138, 401, 169)


@pytest.mark.parametrize('text,bounds', [('6', [3, 2.5, .83]), ('5', [3, 2.5, .78])])
def test_wrong_mark_or_geometry_rejected(tmp_path, text, bounds):
    with pytest.raises(ValueError):
        adapter.create_textures({'offset_x_mm': -.35}, text, bounds, tmp_path)
