"""Stage AP3012 with its datasheet-derived manufacturer logo.

AP3012 p. 7 shows the same logo extracted from the AP3429 p. 9 top view;
its size and finish in this display render are illustrative. The KiCad index
spot still requires an exact-order photograph. Prototype output stays staged.
"""
import argparse
import hashlib
import json
from pathlib import Path
from unittest.mock import patch

from PIL import Image, ImageChops
from kicad_agents import display_render as renderer

PART = 'electronic_ic_power_management_boost_converter_adjustable_sot_23_5_diodes_incorporated_ap3012ktr_g1'
LOGO = renderer.ROOT / 'source_file/display_render/evidence/electronic_ic_power_management_adjustable_buck_converter_tsot_23_5_diodes_incorporated_ap3429akttr_g1/datasheet_p9_logo_mask.png'
LOGO_SHA256 = '28d79087056431234331a3557825b268542ebb118828b293cbaed0f4ca3f66aa'
MAT_TEXTURE_HOOK = True
original_textures = renderer.create_textures


def create_textures(marking, text, bounds_mm, folder):
    if text != 'G6B' or marking.get('rotation_degrees') != 270:
        raise ValueError('Unexpected AP3012 text or direction')
    if renderer.digest(LOGO) != LOGO_SHA256:
        raise ValueError('Datasheet logo mask changed')
    result = original_textures(marking, text, bounds_mm, folder)
    path = Path(folder) / 'marking.png'
    mask = Image.open(path).convert('L')
    box = mask.getbbox()
    if not box:
        raise ValueError('Missing code mask')
    # 270-degree code runs down the texture. Before rotation the datasheet
    # shows the logo immediately left of the code, so it sits above the mask.
    width = max(1, round(.26 * mask.width / bounds_mm[0]))
    height = max(1, round(.26 * mask.height / bounds_mm[1]))
    logo = Image.open(LOGO).convert('L').transpose(Image.Transpose.ROTATE_270)
    logo = logo.resize((width, height), Image.Resampling.LANCZOS)
    x = (box[0] + box[2] - width) // 2
    y = box[1] - height - max(1, round(.08 * mask.height / bounds_mm[1]))
    if x < 0 or y < 0 or x + width > mask.width:
        raise ValueError('Logo would fall outside top surface')
    layer = Image.new('L', mask.size, 0)
    layer.paste(logo, (x, y))
    ImageChops.lighter(mask, layer).save(path)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', required=True)
    parser.add_argument('--pixels', type=int)
    parser.add_argument('--samples', type=int)
    args = parser.parse_args()
    if not Path(args.output).resolve().is_relative_to((renderer.ROOT / 'tmp/candidates').resolve()):
        raise ValueError('Prototype output must stay in tmp/candidates')
    digest = renderer.digest(__file__)
    with patch.object(renderer, 'create_textures', create_textures):
        renderer.generate(PART, output=args.output, pixels=args.pixels, samples=args.samples, force=True)
    if renderer.digest(__file__) != digest:
        raise RuntimeError('Adapter changed during rendering')
    path = Path(args.output) / 'manifest.json'
    manifest = json.loads(path.read_text(encoding='utf8'))
    manifest['model']['adapter_sha256'] = digest
    manifest['model']['logo_mask_sha256'] = LOGO_SHA256
    manifest['model']['material_note'] = 'Logo extracted from datasheet p. 9; size and finish illustrative. Index spot unverified.'
    manifest['input_fingerprint'] = hashlib.sha256((manifest['input_fingerprint'] + digest + LOGO_SHA256).encode('ascii')).hexdigest()
    path.write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf8')


if __name__ == '__main__':
    main()
