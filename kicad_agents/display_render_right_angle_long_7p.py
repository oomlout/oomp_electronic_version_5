"""Render the dimension-checked seven-position long-tail candidate."""
import argparse
import hashlib
import json
from pathlib import Path
from kicad_agents import display_render as renderer
from kicad_agents.display_render_right_angle_long_family import load
from kicad_agents.display_render_right_angle_long_7p_queue import PART, prepare

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', required=True)
    parser.add_argument('--pixels', type=int)
    parser.add_argument('--samples', type=int)
    args = parser.parse_args()
    recipes = json.loads(renderer.RECIPES.read_bytes())
    if recipes.get(PART) != prepare(recipes):
        raise ValueError('Recipe differs from reviewed candidate')
    adapter_hash = renderer.digest(__file__)
    renderer.load_coloured_step = load
    renderer.generate(PART, output=args.output, pixels=args.pixels, samples=args.samples, force=True)
    if renderer.digest(__file__) != adapter_hash:
        raise ValueError('Adapter changed during rendering')
    path = Path(args.output) / 'manifest.json'
    manifest = json.loads(path.read_text(encoding='utf8'))
    manifest['model']['adapter_sha256'] = adapter_hash
    manifest['input_fingerprint'] = hashlib.sha256((manifest['input_fingerprint'] + adapter_hash).encode('ascii')).hexdigest()
    path.write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf8')

if __name__ == '__main__':
    main()
