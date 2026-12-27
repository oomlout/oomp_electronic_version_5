"""Place the BMI270 fixed family identifier beside its pin-one indicator.

Bosch BST-BMI270-DS000-05 p. 158 places the fixed 5 on the upper line.
The adjacent internal code and lower counter are omitted because their exact
values are not established. Text size, ink and index appearance are illustrative.
"""
import argparse
import hashlib
import json
from pathlib import Path
from unittest.mock import patch

from PIL import Image
from kicad_agents import display_render as renderer

PART = 'electronic_ic_sensor_accelerometer_gyroscope_lga_14_bosch_sensortec_bmi270'
MAT_TEXTURE_HOOK = True
original_textures = renderer.create_textures


def create_textures(marking, text, bounds_mm, folder):
    if text != '5' or marking.get('offset_x_mm') != -0.35:
        raise ValueError('Unexpected BMI270 marking or horizontal placement')
    if any(abs(float(actual) - expected) > .002 for actual, expected in
           zip(bounds_mm, (3.0, 2.5, .83), strict=True)):
        raise ValueError('Unexpected BMI270 package dimensions')
    result = original_textures(marking, text, bounds_mm, folder)
    path = Path(folder) / 'marking.png'
    with Image.open(path) as source:
        mask = source.convert('L')
    dy = round(-.50 * mask.height / bounds_mm[1])
    box = mask.getbbox()
    if box is None or box[1] + dy < 0 or box[3] + dy > mask.height:
        raise ValueError('BMI270 marking would leave the package')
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
        renderer.generate(PART, output=args.output, pixels=args.pixels,
                          samples=args.samples, force=True)
    if renderer.digest(__file__) != adapter_hash:
        raise RuntimeError('BMI270 adapter changed during rendering')
    path = Path(args.output) / 'manifest.json'
    manifest = json.loads(path.read_text(encoding='utf8'))
    manifest['model']['adapter_sha256'] = adapter_hash
    manifest['model']['material_note'] = 'Fixed 5 moved to the pin-one line; lettering and finish illustrative.'
    manifest['input_fingerprint'] = hashlib.sha256(
        (manifest['input_fingerprint'] + adapter_hash).encode('ascii')).hexdigest()
    path.write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf8')


if __name__ == '__main__':
    main()
