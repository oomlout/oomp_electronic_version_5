"""Staging-only TXB0104D package, using the retained exact-order sample.

The stripe and TI logo are fixed visible features in the retained sample.
The photographed production codes are omitted; layout and finish are illustrative.
"""
import argparse
import hashlib
import json
from pathlib import Path
from unittest.mock import patch

import numpy as np
from PIL import Image, ImageChops
from helper.three_d.kicad_step.step import load_coloured_step
from kicad_agents import display_render as renderer
from kicad_agents import display_render_txb0104_stripe as stripe

PART = stripe.PART
LOGO = renderer.ROOT / 'source_file/display_render/evidence/electronic_ic_logic_octal_bus_transceiver_tri_state_ssop_20_texas_instruments_sn74ahct245dbr/datasheet_p1_ti_logo_mask.png'
LOGO_SHA256 = '5e14449d06e355735e31018741b4a7513fd1c2608c0a2ee9071f013853c483c0'
STRIPE_SHA256 = 'f91dff2816781cb51ae175671dbb23b3cbbd53e9957104fd63c51a9b859c2d7b'
MAT_TEXTURE_HOOK = True
original_textures = renderer.create_textures


def load(path, model):
    if renderer.digest(stripe.__file__) != STRIPE_SHA256:
        raise ValueError('Stripe source changed')
    groups, lower, upper, colours = load_coloured_step(path, model)
    dot = groups['pin_indicator']
    verts = np.asarray(dot['vertices'], dtype=float)
    if len(verts) == 0 or not np.allclose(verts[:, 2], upper[2], atol=.002):
        raise ValueError('Unexpected recess cap geometry')
    # The original indicator face fills the recess. Reassign it to the body
    # material, then use the separate pin_indicator role for the sample stripe.
    groups = dict(groups)
    body = {k: list(v) for k, v in groups['coating'].items()}
    offset = len(body['vertices'])
    body['vertices'].extend(dot['vertices'])
    body['normals'].extend(dot['normals'])
    body['triangles'].extend([tuple(int(n) + offset for n in t) for t in dot['triangles']])
    groups['coating'] = body
    return stripe.replace_index(groups, lower, upper), lower, upper, colours


def create_textures(marking, text, bounds_mm, folder):
    if text != 'TXB0104' or marking.get('rotation_degrees') != 270:
        raise ValueError('Unexpected TXB0104 marking')
    if renderer.digest(LOGO) != LOGO_SHA256:
        raise ValueError('TI logo evidence changed')
    result = original_textures(marking, text, bounds_mm, folder)
    path = Path(folder) / 'marking.png'
    image = Image.open(path).convert('L').transpose(Image.Transpose.ROTATE_90)
    box = image.getbbox()
    if not box:
        raise ValueError('Code mask missing')
    logo = Image.open(LOGO).convert('L')
    target = max(1, round((box[3] - box[1]) * .8))
    logo.thumbnail((target, target), Image.Resampling.LANCZOS)
    # In the photographed sample the TI symbol is above-left of TXB0104.
    xy = (box[0], box[1] - round(logo.height * 1.3))
    if xy[0] < 0 or xy[1] < 0 or xy[0] + logo.width > image.width or xy[1] + logo.height > image.height:
        raise ValueError('Logo extends outside the package texture')
    layer = Image.new('L', image.size, 0)
    layer.paste(logo, xy)
    ImageChops.lighter(image, layer).transpose(Image.Transpose.ROTATE_270).save(path)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', required=True)
    parser.add_argument('--recipes', type=Path, required=True)
    parser.add_argument('--pixels', type=int)
    parser.add_argument('--samples', type=int)
    args = parser.parse_args()
    if not Path(args.output).resolve().is_relative_to((renderer.ROOT / 'tmp/candidates').resolve()):
        raise ValueError('Prototype output must remain staged')
    if renderer.digest(stripe.__file__) != STRIPE_SHA256:
        raise ValueError('Stripe source changed')
    renderer.RECIPES = args.recipes
    adapter_hash = renderer.digest(__file__)
    with patch.object(renderer, 'load_coloured_step', load), patch.object(renderer, 'create_textures', create_textures):
        renderer.generate(PART, output=args.output, pixels=args.pixels, samples=args.samples, force=True)
    if (renderer.digest(__file__) != adapter_hash or renderer.digest(LOGO) != LOGO_SHA256
            or renderer.digest(stripe.__file__) != STRIPE_SHA256):
        raise RuntimeError('Adapter or evidence changed during rendering')
    path = Path(args.output) / 'manifest.json'
    manifest = json.loads(path.read_text(encoding='utf8'))
    manifest['model']['adapter_sha256'] = adapter_hash
    manifest['model']['stripe_source_sha256'] = STRIPE_SHA256
    manifest['model']['marking_symbol_sha256'] = {'logo': LOGO_SHA256}
    manifest['model']['material_note'] = 'Sample stripe and TI logo; proportions and finish illustrative.'
    manifest['input_fingerprint'] = hashlib.sha256((manifest['input_fingerprint'] + adapter_hash + LOGO_SHA256 + STRIPE_SHA256).encode('ascii')).hexdigest()
    path.write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf8')


if __name__ == '__main__':
    main()
