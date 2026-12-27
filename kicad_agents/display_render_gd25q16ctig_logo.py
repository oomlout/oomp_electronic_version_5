"""Staged GD25Q16CTIG sample marking, with a datasheet-derived GigaDevice logo.

The retained sample establishes the logo and text-to-pin-one relationship. The
logo was extracted from page 1 of the saved datasheet; sizes, typeface and the
flat dark pin index are illustrative. Production-dependent lines are omitted.
"""
import argparse
import hashlib
import json
from pathlib import Path
from unittest.mock import patch
from PIL import Image, ImageChops
from kicad_agents import display_render as renderer
from kicad_agents.display_render_dark_index import darken_scene, DARK_INDEX

PART = 'electronic_ic_memory_serial_nor_flash_16_megabit_soic_8_150_mil_gigadevice_gd25q16ctig'
LOGO = renderer.ROOT / 'source_file/display_render/evidence' / PART / 'datasheet_p1_logo_mask.png'
LOGO_SHA256 = '8e23bca8bde07a68b31c09f49f7f15337c93582960406fde1116b980dc384ac4'
DARK_SOURCE = renderer.ROOT / 'kicad_agents/display_render_dark_index.py'
DARK_SHA256 = 'c4691a4f71e813ce3f3d2b47d5b29b8a87b70b7235a7d79cc05e25eaf42136c1'
MAT_TEXTURE_HOOK = True
original_textures = renderer.create_textures


def create_textures(marking, text, bounds_mm, folder):
    if text != '25Q16CT' or marking.get('rotation_degrees') != 270:
        raise ValueError('Unexpected package code or direction')
    if renderer.digest(LOGO) != LOGO_SHA256:
        raise ValueError('Logo evidence has changed')
    result = original_textures(marking, text, bounds_mm, folder)
    path = Path(folder) / 'marking.png'
    mask = Image.open(path).convert('L').transpose(Image.Transpose.ROTATE_90)
    box = mask.getbbox()
    if not box:
        raise ValueError('Code mask missing')
    text_image = mask.crop(box)
    logo = Image.open(LOGO).convert('L')
    logo.thumbnail((round(text_image.height * 1.8), round(text_image.height * .9)), Image.Resampling.LANCZOS)
    gap = max(1, round(text_image.height * .25))
    total = logo.width + gap + text_image.width
    x = (mask.width - total) // 2
    y = box[1]
    if x < 0 or y < 0 or x + total > mask.width or y + text_image.height > mask.height:
        raise ValueError('Marking outside package texture')
    canvas = Image.new('L', mask.size, 0)
    for im, xy in ((logo, (x, y + (text_image.height - logo.height) // 2)),
                   (text_image, (x + logo.width + gap, y))):
        layer = Image.new('L', mask.size, 0)
        layer.paste(im, xy)
        canvas = ImageChops.lighter(canvas, layer)
    canvas.transpose(Image.Transpose.ROTATE_270).save(path)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('part', choices=[PART])
    parser.add_argument('--output', required=True)
    parser.add_argument('--pixels', type=int)
    parser.add_argument('--samples', type=int)
    args = parser.parse_args()
    if not Path(args.output).resolve().is_relative_to((renderer.ROOT / 'tmp/candidates').resolve()):
        raise ValueError('Prototype output must remain staged')
    if renderer.digest(DARK_SOURCE) != DARK_SHA256:
        raise ValueError('Dark index helper changed')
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
    if renderer.digest(__file__) != adapter_hash or renderer.digest(DARK_SOURCE) != DARK_SHA256:
        raise RuntimeError('Adapter source changed while rendering')
    path = Path(args.output) / 'manifest.json'
    manifest = json.loads(path.read_text(encoding='utf8'))
    manifest['model']['adapter_sha256'] = adapter_hash
    manifest['model']['marking_symbol_sha256'] = {'logo': LOGO_SHA256}
    manifest['model']['dark_index_source_sha256'] = DARK_SHA256
    manifest['model']['material_note'] = 'Datasheet p. 1 logo; illustrative size and dark flat index.'
    manifest['input_fingerprint'] = hashlib.sha256((manifest['input_fingerprint'] + adapter_hash + LOGO_SHA256 + DARK_SHA256).encode('ascii')).hexdigest()
    path.write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf8')


if __name__ == '__main__':
    main()
