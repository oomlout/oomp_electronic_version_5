"""Stage the 74HC4050D sample's fixed symbol, code and dark pin-one index.

The symbol mask is extracted from the retained exact-order supplier sample.
Its blurred photographic edges, its placement and the flat dark index are
illustrative. Variable production markings are intentionally omitted.
"""
import argparse
import hashlib
import json
from pathlib import Path
from unittest.mock import patch

from PIL import Image, ImageChops
from kicad_agents import display_render as renderer
from kicad_agents.display_render_dark_index import DARK_INDEX, darken_scene

PART = 'electronic_ic_logic_hex_buffer_level_shifter_soic_16_nexperia_74hc4050d_653'
EVIDENCE = renderer.ROOT / 'source_file/display_render/evidence' / PART
PHOTO = EVIDENCE / 'jlcpcb_sample_photo.jpg'
PHOTO_SHA = 'd1c8412e4e08d39e670a6c91fc044163a4d4d74c129c58b212ba55ebd29e4b2e'
SYMBOL = EVIDENCE / 'jlcpcb_sample_symbol_mask.png'
SYMBOL_SHA = '539a30fd96c705ee49e9aafec4bb0e68c1e7396b707aeb92109decce91498cbc'
DARK_SOURCE = renderer.ROOT / 'kicad_agents/display_render_dark_index.py'
DARK_SHA = 'c4691a4f71e813ce3f3d2b47d5b29b8a87b70b7235a7d79cc05e25eaf42136c1'
MAT_TEXTURE_HOOK = True
original_textures = renderer.create_textures


def check_sources():
    for path, expected in ((PHOTO, PHOTO_SHA), (SYMBOL, SYMBOL_SHA), (DARK_SOURCE, DARK_SHA)):
        if renderer.digest(path) != expected:
            raise ValueError(f'Source changed: {path}')


def create_textures(marking, text, bounds_mm, folder):
    if text != '74HC4050D' or marking.get('rotation_degrees') != 270:
        raise ValueError('Unexpected code or orientation')
    check_sources()
    result = original_textures(marking, text, bounds_mm, folder)
    path = Path(folder) / 'marking.png'
    upright = Image.open(path).convert('L').transpose(Image.Transpose.ROTATE_90)
    box = upright.getbbox()
    if not box:
        raise ValueError('Code mask missing')
    symbol = Image.open(SYMBOL).convert('L')
    # In the retained photograph the symbol spans roughly two text heights.
    # Keep its width below one quarter of the code width so it remains near
    # the beginning of the identifier, as on the photographed package.
    target = max(1, round(min((box[2] - box[0]) * .25, (box[3] - box[1]) * 2.0)))
    symbol.thumbnail((target, target), Image.Resampling.LANCZOS)
    # The photographed symbol sits below and near the left of the fixed code.
    xy = (box[0], box[3] + round(symbol.height * .16))
    if xy[0] < 0 or xy[1] < 0 or xy[0] + symbol.width > upright.width or xy[1] + symbol.height > upright.height:
        raise ValueError('Sample symbol extends outside the package texture')
    layer = Image.new('L', upright.size, 0)
    layer.paste(symbol, xy)
    ImageChops.lighter(upright, layer).transpose(Image.Transpose.ROTATE_270).save(path)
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
    check_sources()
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
    check_sources()
    if renderer.digest(__file__) != adapter_hash:
        raise RuntimeError('Adapter changed while rendering')
    path = Path(args.output) / 'manifest.json'
    manifest = json.loads(path.read_text(encoding='utf8'))
    manifest['model']['adapter_sha256'] = adapter_hash
    manifest['model']['sample_symbol_sha256'] = SYMBOL_SHA
    manifest['model']['sample_photo_sha256'] = PHOTO_SHA
    manifest['model']['dark_index_source_sha256'] = DARK_SHA
    manifest['model']['material_note'] = 'Sample-derived symbol and flat dark index; size, finish and layout illustrative.'
    manifest['input_fingerprint'] = hashlib.sha256((manifest['input_fingerprint'] + adapter_hash + SYMBOL_SHA + PHOTO_SHA + DARK_SHA).encode('ascii')).hexdigest()
    path.write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf8')


if __name__ == '__main__':
    main()
