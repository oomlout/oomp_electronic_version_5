"""Stage 24LC02BT-I/OT with the blank top seen in the retained sample.

The sample and one-line manufacturer diagram do not show a top-side pin-one
dot. This suppresses the KiCad dot, without asserting that every lot is blank.
The prototype needs both-view review and is not registered for publication.
"""
import argparse
import hashlib
import json
from pathlib import Path
from unittest.mock import patch

from helper.three_d.kicad_step.step import load_coloured_step
from kicad_agents import display_render as renderer

PART = 'electronic_ic_memory_serial_eeprom_2_kilobit_sot_23_5_microchip_24lc02bt_i_ot'


def cover_index(groups):
    index = groups['pin_indicator']
    if not index['vertices'] or not index['triangles']:
        raise ValueError('Expected original KiCad index surface')
    coating = dict(groups['coating'])
    offset = len(coating['vertices'])
    coating['vertices'] = list(coating['vertices']) + list(index['vertices'])
    coating['normals'] = list(coating['normals']) + list(index['normals'])
    coating['triangles'] = list(coating['triangles']) + [
        tuple(offset + i for i in triangle) for triangle in index['triangles']]
    return {**{key: value for key, value in groups.items() if key != 'pin_indicator'},
            'coating': coating}


def load(path, model):
    groups, lower, upper, colours = load_coloured_step(path, model)
    return cover_index(groups), lower, upper, colours


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', required=True)
    parser.add_argument('--pixels', type=int)
    parser.add_argument('--samples', type=int)
    args = parser.parse_args()
    adapter_hash = renderer.digest(__file__)
    with patch.object(renderer, 'load_coloured_step', load):
        renderer.generate(PART, output=args.output, pixels=args.pixels,
                          samples=args.samples, force=True)
    if renderer.digest(__file__) != adapter_hash:
        raise RuntimeError('Package adapter changed during rendering')
    path = Path(args.output) / 'manifest.json'
    manifest = json.loads(path.read_text(encoding='utf8'))
    manifest['model']['adapter_sha256'] = adapter_hash
    manifest['model']['material_note'] = 'No top pin-one dot is visible in the retained sample; other lots may differ.'
    manifest['input_fingerprint'] = hashlib.sha256(
        (manifest['input_fingerprint'] + adapter_hash).encode('ascii')).hexdigest()
    path.write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf8')


if __name__ == '__main__':
    main()
