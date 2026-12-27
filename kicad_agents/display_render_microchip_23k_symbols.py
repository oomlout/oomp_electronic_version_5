"""Stage Microchip 23K SOIC package markings, including datasheet symbols.

The logo and e3 are extracted from the saved 23K256 marking diagram. The
23K640 diagram shows the same arrangement. Production-dependent date and
traceability codes are intentionally absent. Outputs are staging-only.
"""
import argparse
import hashlib
import json
from pathlib import Path
from unittest.mock import patch

from PIL import Image, ImageChops
from kicad_agents import display_render as renderer

PARTS = {
    'electronic_ic_memory_serial_sram_256_kilobit_soic_8_microchip_23k256_i_sn': '23K256I\nSN',
    'electronic_ic_memory_serial_sram_64_kilobit_soic_8_microchip_23k640_i_sn': '23K640I\nSN',
}
SYMBOLS = renderer.ROOT / 'source_file/display_render/evidence/microchip_23k_soic_markings'
HASHES = {'logo': '3916c8dc835364829792c8a31fd8dbcb808c3605e64d95dad1e20c5d071d7b0f',
          'e3': 'eaf019ddc0527446c763115058d55481bc96f8c3741ba14497e1c0f74b8cc434'}
MAT_TEXTURE_HOOK = True
original_textures = renderer.create_textures


def create_textures(marking, text, bounds_mm, folder):
    if text not in PARTS.values() or marking.get('rotation_degrees') != 270:
        raise ValueError('Unexpected Microchip SRAM marking')
    for symbol, expected in HASHES.items():
        if renderer.digest(SYMBOLS / (symbol + '.png')) != expected:
            raise ValueError('Manufacturer symbol evidence changed')
    result = original_textures(marking, text, bounds_mm, folder)
    path = Path(folder) / 'marking.png'
    mask = Image.open(path).convert('L').transpose(Image.Transpose.ROTATE_90)
    row_ranges = []
    for y in range(mask.height):
        nonempty = mask.crop((0, y, mask.width, y + 1)).getbbox() is not None
        if nonempty and (not row_ranges or row_ranges[-1][1] != y):
            row_ranges.append([y, y + 1])
        elif nonempty:
            row_ranges[-1][1] = y + 1
    if len(row_ranges) != 2:
        raise ValueError(f'Expected two marking lines, found {len(row_ranges)}')
    boxes = []
    for y1, y2 in row_ranges:
        box = mask.crop((0, y1, mask.width, y2)).getbbox()
        boxes.append((box[0], y1, box[2], y2))
    first, second = boxes
    first_img, second_img = mask.crop(first), mask.crop(second)
    canvas = Image.new('L', mask.size, 0)
    canvas.paste(first_img, first[:2])
    canvas.paste(second_img, (first[0], second[1]))
    row_height = second[3] - second[1]
    e3 = Image.open(SYMBOLS / 'e3.png').convert('L')
    e3.thumbnail((round(row_height * 1.3), round(row_height * 1.3)), Image.Resampling.LANCZOS)
    e3_xy = (first[0] + second_img.width + round(row_height * .3), second[1] - round(row_height * .1))
    logo = Image.open(SYMBOLS / 'logo.png').convert('L')
    logo.thumbnail((round(row_height * 1.2), round(row_height * 1.2)), Image.Resampling.LANCZOS)
    logo_xy = (first[0], second[3] + round(row_height * .35))
    for img, (x, y) in ((e3, e3_xy), (logo, logo_xy)):
        if x < 0 or y < 0 or x + img.width > canvas.width or y + img.height > canvas.height:
            raise ValueError('Manufacturer symbol would fall outside package texture')
        layer = Image.new('L', canvas.size, 0)
        layer.paste(img, (x, y))
        canvas = ImageChops.lighter(canvas, layer)
    canvas.transpose(Image.Transpose.ROTATE_270).save(path)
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
    manifest['model']['marking_symbol_sha256'] = HASHES
    manifest['model']['material_note'] = 'Logo and e3 from saved manufacturer diagram; symbol size and finish illustrative; variable codes omitted.'
    manifest['input_fingerprint'] = hashlib.sha256((manifest['input_fingerprint'] + digest + ''.join(HASHES.values())).encode('ascii')).hexdigest()
    path.write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf8')


if __name__ == '__main__':
    main()
