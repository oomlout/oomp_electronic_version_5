"""Check the draft BMP085 logo texture without starting a full render."""
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from PIL import Image, ImageDraw

from kicad_agents import display_render_bosch_bmp085 as adapter


def test_logo_is_on_opposite_side_of_vent_from_text():
    with TemporaryDirectory() as tmp:
        folder = Path(tmp)

        def original(marking, text, bounds, target):
            image = Image.new('L', (1024, 512), 0)
            ImageDraw.Draw(image).rectangle((660, 230, 740, 280), fill=255)
            image.save(Path(target) / 'marking.png')
            return {'font': 'test'}

        with patch.object(adapter, 'original_textures', original):
            assert adapter.create_textures({}, '144', [5, 5, 1.206], folder) == {'font': 'test'}
        result = Image.open(folder / 'marking.png')
        assert result.crop((0, 0, 512, 512)).getbbox()
        assert result.crop((512, 0, 1024, 512)).getbbox()
        assert not result.crop((490, 210, 534, 300)).getbbox()


def test_unexpected_text_is_rejected():
    try:
        adapter.create_textures({}, '144 EXTRA', [5, 5, 1.206], '.')
    except ValueError:
        return
    raise AssertionError('Unexpected production-code text was accepted')
