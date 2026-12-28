"""Place the BNO055 fixed 701 identifier according to Bosch's top view.

The internal-use and counter rows in Bosch BST-BNO055-DS000-14 p. 103
are omitted. Text size, typeface, ink and index finish are illustrative.
"""
import argparse
import hashlib
import json
from pathlib import Path
from unittest.mock import patch

from PIL import Image
from kicad_agents import display_render as renderer

PART = 'electronic_ic_sensor_absolute_orientation_lga_28_bosch_sensortec_bno055'
MAT_TEXTURE_HOOK = True
original_textures = renderer.create_textures


def create_textures(marking, text, bounds_mm, folder):
    if text != '701' or marking.get('offset_x_mm') != 1.25 or marking.get('rotation_degrees') != 0:
        raise ValueError('Unexpected BNO055 marking or horizontal placement')
    if len(bounds_mm) != 3 or any(abs(float(a) - b) > .002 for a, b in zip(bounds_mm, (5.2, 3.8, 1.025))):
        raise ValueError('Unexpected BNO055 package dimensions')
    result = original_textures(marking, text, bounds_mm, folder)
    path = Path(folder) / 'marking.png'
    with Image.open(path) as source:
        mask = source.convert('L')
    dy = round(-.76 * mask.height / bounds_mm[1])
    box = mask.getbbox()
    if box is None or box[1] + dy < 0 or box[3] + dy > mask.height:
        raise ValueError('BNO055 marking would leave the package')
    moved = Image.new('L', mask.size, 0)
    moved.paste(mask, (0, dy))
    moved.save(path)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', required=True)
    parser.add_argument('--pixels', type=int)
    parser.add_argument('--samples', type=int)
    args = parser.parse_args()
    if not Path(args.output).resolve().is_relative_to((renderer.ROOT / 'tmp/candidates').resolve()):
        raise ValueError('Specialist staging output must stay in tmp/candidates')
    adapter_hash = renderer.digest(__file__)
    with patch.object(renderer, 'create_textures', create_textures):
        renderer.generate(PART, output=args.output, pixels=args.pixels, samples=args.samples, force=True)
    if renderer.digest(__file__) != adapter_hash:
        raise RuntimeError('BNO055 adapter changed during rendering')
    path = Path(args.output) / 'manifest.json'
    manifest = json.loads(path.read_text(encoding='utf8'))
    manifest['model']['adapter_sha256'] = adapter_hash
    manifest['model']['material_note'] = 'Fixed 701 aligned to the pin-one line; lettering and finish illustrative.'
    manifest['input_fingerprint'] = hashlib.sha256(
        (manifest['input_fingerprint'] + adapter_hash).encode('ascii')).hexdigest()
    path.write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf8')


if __name__ == '__main__':
    main()
