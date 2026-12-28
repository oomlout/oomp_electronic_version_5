"""Staged TI SN74AHCT245DBR marking from the retained exact-order photo.

The TI symbol is extracted from the saved datasheet. Size, typography,
materials and the flat representation of the pin-one recess are illustrative.
Variable production lines in the sample are intentionally omitted.
"""
import argparse
import hashlib
import json
from pathlib import Path
from unittest.mock import patch

from PIL import Image, ImageChops
from kicad_agents import display_render as renderer
from kicad_agents.display_render_ads1015_dark_index import DARK_INDEX, darken_scene

PART = 'electronic_ic_logic_octal_bus_transceiver_tri_state_ssop_20_texas_instruments_sn74ahct245dbr'
LOGO = renderer.ROOT / 'source_file/display_render/evidence/electronic_ic_logic_octal_bus_transceiver_tri_state_ssop_20_texas_instruments_sn74ahct245dbr/datasheet_p1_ti_logo_mask.png'
LOGO_SHA256 = '5e14449d06e355735e31018741b4a7513fd1c2608c0a2ee9071f013853c483c0'
DARK_SOURCE = renderer.ROOT / 'kicad_agents/display_render_ads1015_dark_index.py'
DARK_SHA256 = 'b6caddf6580e49409189f236abc030675501924d9a12a48ec686f9d6092b2725'
MAT_TEXTURE_HOOK = True
original_textures = renderer.create_textures


def create_textures(marking, text, bounds_mm, folder):
    if text != 'HB245' or marking.get('rotation_degrees') != 270:
        raise ValueError('Unexpected code or orientation')
    if renderer.digest(LOGO) != LOGO_SHA256:
        raise ValueError('TI logo evidence changed')
    result = original_textures(marking, text, bounds_mm, folder)
    path = Path(folder) / 'marking.png'
    mask = Image.open(path).convert('L').transpose(Image.Transpose.ROTATE_90)
    box = mask.getbbox()
    if not box:
        raise ValueError('Code mask missing')
    # Make room for the sample's logo below the fixed code.
    shift = round((box[3] - box[1]) * 0.9)
    moved = Image.new('L', mask.size, 0)
    moved.paste(mask, (0, -shift))
    mask = moved
    box = mask.getbbox()
    if not box:
        raise ValueError('Shifted code mask missing')
    logo = Image.open(LOGO).convert('L')
    target = max(1, round((box[3] - box[1]) * .8))
    logo.thumbnail((target, target), Image.Resampling.LANCZOS)
    # The sample places the symbol below-left of the code, above the pin-one recess.
    xy = (box[0], box[3] + round(logo.height * .35))
    if xy[0] < 0 or xy[1] < 0 or xy[0] + logo.width > mask.width or xy[1] + logo.height > mask.height:
        raise ValueError('TI symbol extends outside the package texture')
    layer = Image.new('L', mask.size, 0)
    layer.paste(logo, xy)
    ImageChops.lighter(mask, layer).transpose(Image.Transpose.ROTATE_270).save(path)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('part', choices=[PART])
    parser.add_argument('--output', required=True)
    parser.add_argument('--pixels', type=int)
    parser.add_argument('--samples', type=int)
    parser.add_argument('--recipes', type=Path, required=True)
    args = parser.parse_args()
    if not Path(args.output).resolve().is_relative_to((renderer.ROOT / 'tmp/candidates').resolve()):
        raise ValueError('Prototype output must remain staged')
    if renderer.digest(DARK_SOURCE) != DARK_SHA256:
        raise ValueError('Dark index helper changed')
    renderer.RECIPES = args.recipes
    import mitsuba as mi
    adapter_hash = renderer.digest(__file__)
    original_scene, original_load = renderer.render_scene, mi.load_dict
    def render_scene(*pos, **kw):
        def load_scene(scene, *more, **extra):
            return original_load(darken_scene(scene), *more, **extra)
        with patch.object(mi, 'load_dict', load_scene):
            image, details = original_scene(*pos, **kw)
        details['materials']['pin_indicator'] = DARK_INDEX.copy()
        return image, details
    with patch.object(renderer, 'create_textures', create_textures), patch.object(renderer, 'render_scene', render_scene):
        renderer.generate(args.part, output=args.output, pixels=args.pixels, samples=args.samples, force=True)
    if (renderer.digest(__file__) != adapter_hash or renderer.digest(DARK_SOURCE) != DARK_SHA256
            or renderer.digest(LOGO) != LOGO_SHA256):
        raise RuntimeError('Adapter source or logo changed while rendering')
    path = Path(args.output) / 'manifest.json'
    manifest = json.loads(path.read_text(encoding='utf8'))
    manifest['model']['adapter_sha256'] = adapter_hash
    manifest['model']['marking_symbol_sha256'] = {'logo': LOGO_SHA256}
    manifest['model']['dark_index_source_sha256'] = DARK_SHA256
    manifest['model']['material_note'] = 'TI symbol from a saved TI datasheet, layout from the exact-order supplier photo; size, finish and flat index are illustrative.'
    manifest['input_fingerprint'] = hashlib.sha256((manifest['input_fingerprint'] + adapter_hash + LOGO_SHA256 + DARK_SHA256).encode('ascii')).hexdigest()
    path.write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf8')


if __name__ == '__main__':
    main()
