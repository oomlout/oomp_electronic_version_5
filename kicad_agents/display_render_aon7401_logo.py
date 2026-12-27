"""Staging-only AON7401 display marking, based on the saved AOS drawing.

The drawing identifies the logo and 7401. Fabrication and lot codes vary and
are omitted. Logo size, typeface, indicator and package finish are illustrative.
"""
import hashlib
import json
from pathlib import Path
from unittest.mock import patch

from PIL import Image, ImageChops
from kicad_agents import display_render as renderer
from kicad_agents import display_render_aos_dfn3x3a as geometry_adapter

PART = geometry_adapter.PART
LOGO = renderer.ROOT / 'source_file/display_render/evidence' / PART / 'aon7401_marking_p1_logo_mask.png'
LOGO_SHA256 = 'b8bea80c44dad0c30b688b28f445c7b7eff93321d9e515c39d0278bd92036523'
GEOMETRY_SHA256 = '4c29af2659ac70c97dc4385d4d612304d5745c9af0c1419910a0d7969624b659'
MAT_TEXTURE_HOOK = True
original_textures = renderer.create_textures


def create_textures(marking, text, bounds_mm, folder):
    if text != '7401' or marking.get('rotation_degrees') != 0:
        raise ValueError('Unexpected AON7401 text or orientation')
    if renderer.digest(LOGO) != LOGO_SHA256:
        raise ValueError('AOS logo evidence changed')
    result = original_textures(marking, text, bounds_mm, folder)
    path = Path(folder) / 'marking.png'
    mask = Image.open(path).convert('L')
    box = mask.getbbox()
    if not box:
        raise ValueError('Code mask missing')
    logo = Image.open(LOGO).convert('L')
    height = max(1, round((box[3] - box[1]) * 1.15))
    logo.thumbnail((height * 2, height), Image.Resampling.LANCZOS)
    # The manufacturer example places its logo above-left of upright 7401.
    xy = (box[0] - round(logo.width * .8), box[1] - round(logo.height * .85))
    if xy[0] < 0 or xy[1] < 0 or xy[0] + logo.width > mask.width or xy[1] + logo.height > mask.height:
        raise ValueError('AOS symbol extends outside the package texture')
    layer = Image.new('L', mask.size, 0)
    layer.paste(logo, xy)
    ImageChops.lighter(mask, layer).save(path)
    return result


def main():
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', required=True)
    parser.add_argument('--recipes', type=Path, required=True)
    parser.add_argument('--pixels', type=int)
    parser.add_argument('--samples', type=int)
    args = parser.parse_args()
    if not Path(args.output).resolve().is_relative_to((renderer.ROOT / 'tmp/candidates').resolve()):
        raise ValueError('Prototype output must remain staged')
    if renderer.digest(geometry_adapter.__file__) != GEOMETRY_SHA256:
        raise ValueError('Geometry adapter changed')
    adapter_hash = renderer.digest(__file__)
    with patch.object(renderer, 'create_textures', create_textures):
        geometry_adapter.main()
    if (renderer.digest(__file__) != adapter_hash or renderer.digest(LOGO) != LOGO_SHA256
            or renderer.digest(geometry_adapter.__file__) != GEOMETRY_SHA256):
        raise RuntimeError('Adapter source or evidence changed during rendering')
    path = Path(args.output) / 'manifest.json'
    manifest = json.loads(path.read_text(encoding='utf8'))
    manifest['model']['adapter_sha256'] = adapter_hash
    manifest['model']['geometry_adapter_sha256'] = GEOMETRY_SHA256
    manifest['model']['marking_symbol_sha256'] = {'logo': LOGO_SHA256}
    manifest['model']['material_note'] = 'AOS marking drawing logo; size, finish and typeface illustrative.'
    manifest['input_fingerprint'] = hashlib.sha256((manifest['input_fingerprint'] + adapter_hash + LOGO_SHA256 + GEOMETRY_SHA256).encode('ascii')).hexdigest()
    path.write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf8')


if __name__ == '__main__':
    main()
