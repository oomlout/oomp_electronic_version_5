"""Orient DT1042-04SO ink relative to the pin-1 dot shown in its SOT26 drawing."""
import argparse
import hashlib
import json
from pathlib import Path

from PIL import Image
from kicad_agents import display_render as renderer

PART = 'electronic_diode_tvs_array_sot_26_diodes_incorporated_dt1042_04so'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('part', choices=[PART])
    parser.add_argument('--output', required=True)
    parser.add_argument('--pixels', type=int)
    parser.add_argument('--samples', type=int)
    args = parser.parse_args()
    output = Path(args.output)
    if output.exists() and (not output.is_dir() or any(output.iterdir())):
        raise FileExistsError('Existing output preserved')
    adapter_hash = renderer.digest(__file__)
    original_textures = renderer.create_textures

    def textures(marking, text, bounds, folder):
        if text != 'BC1' or marking.get('rotation_degrees') != 90:
            raise ValueError('Unexpected DT1042 marking')
        font = original_textures(marking, text, bounds, folder)
        path = Path(folder) / 'marking.png'
        with Image.open(path) as image:
            image.transpose(Image.Transpose.ROTATE_180).save(path)
        return font

    renderer.create_textures = textures
    renderer.generate(args.part, output=args.output, pixels=args.pixels, samples=args.samples, force=True)
    if renderer.digest(__file__) != adapter_hash:
        raise RuntimeError('Adapter changed during rendering')
    path = output / 'manifest.json'
    manifest = json.loads(path.read_text(encoding='utf8'))
    manifest['model']['adapter_sha256'] = adapter_hash
    manifest['input_fingerprint'] = hashlib.sha256(
        (manifest['input_fingerprint'] + adapter_hash).encode('ascii')).hexdigest()
    path.write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf8')


if __name__ == '__main__':
    main()
