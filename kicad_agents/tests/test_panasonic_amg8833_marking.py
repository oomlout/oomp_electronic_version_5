import pytest
from PIL import Image

from kicad_agents import display_render_panasonic_amg8833 as adapter


def test_p_is_added_above_suffix(tmp_path):
    marking = {'font_file': 'arialbd.ttf', 'rotation_degrees': 0,
               'physical_aspect': True, 'offset_x_mm': -2.2,
               'maximum_width_mm': 1.3, 'maximum_height_mm': .8}
    adapter.create_textures(marking, '33', (11.6, 8, 4.3), tmp_path)
    mask = Image.open(tmp_path / 'marking.png').convert('L')
    upper = mask.crop((0, 0, mask.width, mask.height // 2 - 15)).getbbox()
    lower = mask.crop((0, mask.height // 2 - 15, mask.width, mask.height)).getbbox()
    assert upper and lower
    assert upper[0] <= lower[0] + 2


def test_rejects_other_marking_and_package(tmp_path):
    with pytest.raises(ValueError):
        adapter.create_textures({}, '51', (11.6, 8, 4.3), tmp_path)
    with pytest.raises(ValueError):
        adapter.create_textures({}, '33', (10, 8, 4.3), tmp_path)
