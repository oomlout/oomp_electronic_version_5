"""Stage the AW9523B package with its datasheet top-side manufacturer logo.

The production-dependent XXXX field is deliberately omitted. Typeface, ink,
and placement are illustrative; the symbol comes from the saved datasheet.
"""
import argparse
import hashlib
import json
from pathlib import Path
from unittest.mock import patch

from PIL import Image, ImageChops
from kicad_agents import display_render as renderer

PART = 'electronic_ic_interface_gpio_expander_led_driver_tqfn_24_awinic_aw9523btqr'
LOGO = renderer.ROOT / 'source_file/display_render/evidence/awinic_aw9523b_marking/logo.png'
LOGO_SHA256 = '6e8dd6331cb82543768f9136b4d3e1a1bc39ffdbcfd003c0d60397e7a2d5c693'
MAT_TEXTURE_HOOK = True
original_textures = renderer.create_textures


def create_textures(marking, text, bounds_mm, folder):
    if text != 'AW9523B' or marking.get('rotation_degrees') != 270:
        raise ValueError('Unexpected AW9523B marking')
    if renderer.digest(LOGO) != LOGO_SHA256:
        raise ValueError('AWINIC logo evidence changed')
    result = original_textures(marking, text, bounds_mm, folder)
    path = Path(folder) / 'marking.png'
    mask = Image.open(path).convert('L').transpose(Image.Transpose.ROTATE_90)
    box = mask.getbbox()
    if not box:
        raise ValueError('Missing AW9523B text')
    text_image = mask.crop(box)
    height = text_image.height
    canvas = Image.new('L', mask.size, 0)
    # Keep the text centred horizontally, shift slightly below centre to leave
    # room for the logo above, as shown in the manufacturer's top view.
    text_xy = (box[0], box[1] + round(height * .3))
    logo = Image.open(LOGO).convert('L')
    logo.thumbnail((round(text_image.width * 1.2), round(height * 1.3)), Image.Resampling.LANCZOS)
    logo_xy = (round((mask.width - logo.width) / 2), text_xy[1] - logo.height - round(height * .55))
    for img, (x, y) in ((text_image, text_xy), (logo, logo_xy)):
        if x < 0 or y < 0 or x + img.width > canvas.width or y + img.height > canvas.height:
            raise ValueError('AW9523B marking would fall outside the texture')
        layer = Image.new('L', canvas.size, 0)
        layer.paste(img, (x, y))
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
        raise ValueError('Prototype output must stay in tmp/candidates')
    digest = renderer.digest(__file__)
    with patch.object(renderer, 'create_textures', create_textures):
        renderer.generate(args.part, output=args.output, pixels=args.pixels, samples=args.samples, force=True)
    path = Path(args.output) / 'manifest.json'
    manifest = json.loads(path.read_text(encoding='utf8'))
    manifest['model']['adapter_sha256'] = digest
    manifest['model']['marking_symbol_sha256'] = {'logo': LOGO_SHA256}
    manifest['model']['material_note'] = 'Awinic datasheet p. 1 logo; ink and placement illustrative; production field omitted.'
    manifest['input_fingerprint'] = hashlib.sha256((manifest['input_fingerprint'] + digest + LOGO_SHA256).encode('ascii')).hexdigest()
    path.write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf8')


if __name__ == '__main__':
    main()
