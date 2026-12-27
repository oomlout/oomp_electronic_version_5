"""Staged AR1100 SSOP marking from the Microchip datasheet example.

The logo and e3 symbol come from DS41606B page 41. Sizes, typeface, finish
and the flat dark pin index are illustrative. Production fields are omitted.
"""
import argparse
import hashlib
import json
from pathlib import Path
from unittest.mock import patch
from PIL import Image, ImageChops
from kicad_agents import display_render as renderer
from kicad_agents.display_render_dark_index import darken_scene, DARK_INDEX

PART = 'electronic_ic_controller_resistive_touch_screen_ssop_20_microchip_ar1100_i_ss'
LOGO = renderer.ROOT / 'source_file/display_render/evidence' / PART / 'microchip_logo_mask.png'
LOGO_SHA256 = '1d3ec8bf890d3d4e7bfef3b058daaa8f3298f81b1c2790f312b6e27c7eae323a'
E3 = LOGO.with_name('e3_symbol_mask.png')
E3_SHA256 = '25cecba9a5fdf55c84b35bfb4a3659462257ae268fa507bdb2f86e26f81d1c59'
DARK_SOURCE = renderer.ROOT / 'kicad_agents/display_render_dark_index.py'
DARK_SHA256 = 'c4691a4f71e813ce3f3d2b47d5b29b8a87b70b7235a7d79cc05e25eaf42136c1'
MAT_TEXTURE_HOOK = True
original_textures = renderer.create_textures


def create_textures(marking, text, bounds_mm, folder):
    if text != 'AR1100\nI/SS' or marking.get('rotation_degrees') != 270:
        raise ValueError('Unexpected package code or direction')
    if renderer.digest(LOGO) != LOGO_SHA256 or renderer.digest(E3) != E3_SHA256:
        raise ValueError('Logo evidence has changed')
    result = original_textures(marking, text, bounds_mm, folder)
    path = Path(folder) / 'marking.png'
    mask = Image.open(path).convert('L').transpose(Image.Transpose.ROTATE_90)
    box = mask.getbbox()
    if not box:
        raise ValueError('Code mask missing')
    text_image = mask.crop(box)
    logo = Image.open(LOGO).convert('L')
    e3 = Image.open(E3).convert('L')
    target = max(1, round(text_image.height * .38))
    logo.thumbnail((target, target), Image.Resampling.LANCZOS)
    e3.thumbnail((target, target), Image.Resampling.LANCZOS)
    gap = max(1, round(text_image.height * .12))
    total = logo.width + gap + text_image.width + gap + e3.width
    x = (mask.width-total)//2
    y = box[1]
    if x < 0 or y < 0 or x+total > mask.width or y+text_image.height > mask.height:
        raise ValueError('Marking outside package texture')
    canvas = Image.new('L', mask.size, 0)
    for im, xy in ((logo,(x, y+text_image.height-logo.height)),
                   (text_image,(x+logo.width+gap,y)),
                   (e3,(x+logo.width+gap+text_image.width+gap,y+text_image.height-e3.height))):
        layer = Image.new('L',mask.size,0)
        layer.paste(im,xy)
        canvas=ImageChops.lighter(canvas,layer)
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
    if (renderer.digest(__file__) != adapter_hash or renderer.digest(DARK_SOURCE) != DARK_SHA256
        or renderer.digest(LOGO) != LOGO_SHA256 or renderer.digest(E3) != E3_SHA256):
        raise RuntimeError('Adapter source changed while rendering')
    path = Path(args.output) / 'manifest.json'
    manifest = json.loads(path.read_text(encoding='utf8'))
    manifest['model']['adapter_sha256'] = adapter_hash
    manifest['model']['marking_symbol_sha256'] = {'logo': LOGO_SHA256, 'e3': E3_SHA256}
    manifest['model']['dark_index_source_sha256'] = DARK_SHA256
    manifest['model']['material_note'] = 'Datasheet p. 41 example symbols; illustrative size and dark flat index.'
    manifest['input_fingerprint'] = hashlib.sha256((manifest['input_fingerprint'] + adapter_hash + LOGO_SHA256 + E3_SHA256 + DARK_SHA256).encode('ascii')).hexdigest()
    path.write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf8')


if __name__ == '__main__':
    main()
