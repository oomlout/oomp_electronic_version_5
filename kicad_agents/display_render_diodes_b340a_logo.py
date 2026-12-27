"""Stage the B340A with the manufacturer code mark shown in its datasheet.

The date code is intentionally omitted. Placement and ink are illustrative.
"""
import argparse
import hashlib
import json
from pathlib import Path
from unittest.mock import patch

from PIL import Image, ImageChops
from kicad_agents import display_render as renderer

PART = 'electronic_diode_schottky_sma_diodes_incorporated_b340a_13_f'
LOGO = renderer.ROOT / 'source_file/display_render/evidence/diodes_b340a_logo/logo.png'
LOGO_SHA256 = 'dca51f4d8e5fc7d192e85b2434808fcf4a53d44ce3be2ba7576826fe45d3c9d3'
MAT_TEXTURE_HOOK = True
original_textures = renderer.create_textures


def create_textures(marking, text, bounds_mm, folder):
    if text != 'B340A' or marking.get('rotation_degrees', 0) != 0:
        raise ValueError('Unexpected B340A marking')
    if renderer.digest(LOGO) != LOGO_SHA256:
        raise ValueError('B340A logo evidence changed')
    result = original_textures(marking, text, bounds_mm, folder)
    path = Path(folder) / 'marking.png'
    mask = Image.open(path).convert('L')
    box = mask.getbbox()
    if not box:
        raise ValueError('Missing B340A text')
    text_image = mask.crop(box)
    canvas = Image.new('L', mask.size, 0)
    text_xy = (box[0], box[1] + round(text_image.height * .3))
    logo = Image.open(LOGO).convert('L')
    logo.thumbnail((round(text_image.width * .45), round(text_image.height * .8)), Image.Resampling.LANCZOS)
    logo_xy = (text_xy[0], text_xy[1] - logo.height - round(text_image.height * .3))
    for img, (x, y) in ((text_image, text_xy), (logo, logo_xy)):
        if x < 0 or y < 0 or x + img.width > canvas.width or y + img.height > canvas.height:
            raise ValueError('B340A marking would fall outside the texture')
        layer = Image.new('L', canvas.size, 0)
        layer.paste(img, (x, y))
        canvas = ImageChops.lighter(canvas, layer)
    canvas.save(path)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('part', choices=[PART])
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
    manifest['recipe']['marking']['appearance_status'] = ('Diodes datasheet p. 1 shows the manufacturer code mark, B340A and cathode band. Font and placement are illustrative; variable date code omitted.')
    manifest['recipe_sha256'] = hashlib.sha256(json.dumps(manifest['recipe'], sort_keys=True).encode()).hexdigest()
    manifest['model']['adapter_sha256'] = digest
    manifest['model']['marking_symbol_sha256'] = {'logo': LOGO_SHA256}
    manifest['model']['material_note'] = 'Diodes B340A datasheet p. 1 code mark; ink and placement illustrative; date code omitted.'
    manifest['input_fingerprint'] = hashlib.sha256((manifest['input_fingerprint'] + manifest['recipe_sha256'] + digest + LOGO_SHA256).encode('ascii')).hexdigest()
    path.write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf8')


if __name__ == '__main__':
    main()
