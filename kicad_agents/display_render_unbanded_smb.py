"""Adapt the KiCad SMB body to the reviewed bidirectional TVS outlines."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
from kicad_agents import display_render as renderer

PARTS = (
    'electronic_diode_tvs_smb_brightking_p6smb6_8ca_tr13',
    'electronic_diode_tvs_smb_hongjiacheng_smbj6_5ca',
)
_load_step = renderer.load_coloured_step


def load(path, model):
    groups, lower, upper, colours = _load_step(path, model)
    # The original body is 4.86 mm long. Retain the 5.30 mm terminal
    # span while shortening the body to 4.47 mm, within both drawings.
    body = groups['coating']
    vertices = np.asarray(body['vertices'], dtype=float)
    centre = (lower[0] + upper[0]) / 2
    vertices[:, 0] = centre + (vertices[:, 0] - centre) * 0.92
    normals = np.asarray(body['normals'], dtype=float)
    normals[:, 0] /= 0.92
    normals /= np.linalg.norm(normals, axis=1)[:, None]
    body['vertices'] = vertices.tolist()
    body['normals'] = normals.tolist()
    # Bring the inner faces of each terminal onto the shortened body. Keep
    # the outermost faces fixed so the drawing's overall span is preserved.
    terminal = groups['termination']
    vertices = np.asarray(terminal['vertices'], dtype=float)
    normals = np.asarray(terminal['normals'], dtype=float)
    x = vertices[:, 0] - centre
    outer = (upper[0] - lower[0]) / 2
    original_body_end = 2.43
    shift = original_body_end * 0.08
    ax = np.abs(x)
    inboard = ax <= original_body_end
    gradient = np.where(inboard, 1.0,
                        1.0 + shift / (outer - original_body_end))
    adjusted = np.where(inboard, ax - shift,
                        ax - shift * (outer - ax) / (outer - original_body_end))
    vertices[:, 0] = centre + np.sign(x) * adjusted
    normals[:, 0] /= gradient
    normals /= np.linalg.norm(normals, axis=1)[:, None]
    terminal['vertices'] = vertices.tolist()
    terminal['normals'] = normals.tolist()
    return groups, lower, upper, colours


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('part', choices=PARTS)
    parser.add_argument('--output', required=True)
    parser.add_argument('--pixels', type=int)
    parser.add_argument('--samples', type=int)
    args = parser.parse_args()
    output = Path(args.output)
    if output.exists() and (not output.is_dir() or any(output.iterdir())):
        raise FileExistsError('Existing output preserved')
    adapter_hash = renderer.digest(__file__)
    renderer.load_coloured_step = load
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
