"""Stage Yageo PE 50 mΩ markings with the datasheet's overbar.

PE_L V.13 page 3 figures 3 and 6 show a white bar over the milliohm code
for these 50 mΩ variants. Ink width and spacing are illustrative. Stage only.
"""
import argparse
import hashlib
import json
from pathlib import Path
from unittest.mock import patch

from PIL import Image, ImageDraw
from kicad_agents import display_render as renderer

PARTS = {'electronic_resistor_0603_0_05_ohm': '50',
         'electronic_resistor_2512_0_05_ohm': 'R050'}
MAT_TEXTURE_HOOK = True
original_textures = renderer.create_textures


def create_textures(marking, text, bounds_mm, folder):
    if text not in PARTS.values() or marking.get('rotation_degrees', 0) != 0:
        raise ValueError('Unexpected Yageo PE marking')
    result = original_textures(marking, text, bounds_mm, folder)
    path = Path(folder) / 'marking.png'
    mask = Image.open(path).convert('L')
    box = mask.getbbox()
    if not box:
        raise ValueError('Missing Yageo value marking')
    width, height = box[2] - box[0], box[3] - box[1]
    line_width = round(width * 1.4)
    thickness = max(2, round(height * .12))
    gap = max(2, round(height * .25))
    x = (box[0] + box[2] - line_width) // 2
    y = box[1] - gap - thickness
    if x < 0 or y < 0 or x + line_width > mask.width:
        raise ValueError('Overbar would fall outside the top texture')
    ImageDraw.Draw(mask).rectangle((x, y, x + line_width - 1, y + thickness - 1), fill=255)
    mask.save(path)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('part', choices=PARTS)
    parser.add_argument('--output', required=True)
    parser.add_argument('--pixels', type=int)
    parser.add_argument('--samples', type=int)
    args = parser.parse_args()
    if not Path(args.output).resolve().is_relative_to((renderer.ROOT / 'tmp/candidates').resolve()):
        raise ValueError('Prototype output must stay in tmp/candidates')
    digest = renderer.digest(__file__)
    with patch.object(renderer, 'create_textures', create_textures):
        renderer.generate(args.part, output=args.output, pixels=args.pixels, samples=args.samples, force=True)
    path = Path(args.output) / 'manifest.json'
    manifest = json.loads(path.read_text(encoding='utf8'))
    manifest['model']['adapter_sha256'] = digest
    manifest['model']['material_note'] = 'Yageo PE_L V.13 p. 3 50 mΩ overbar; bar size and ink finish illustrative.'
    manifest['input_fingerprint'] = hashlib.sha256((manifest['input_fingerprint'] + digest).encode('ascii')).hexdigest()
    path.write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf8')


if __name__ == '__main__':
    main()
