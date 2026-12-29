"""Use a lower studio viewpoint to show both clipped leads on 10 mm LEDs."""
import argparse
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from kicad_agents import display_render as renderer
from kicad_agents.display_render_studio import studio_for_recipe
from kicad_agents.required_render_adapter import required_adapter


def generate(part, output=None):
    recipe = json.loads(renderer.RECIPES.read_bytes())[part]
    identity = renderer.digest(__file__)
    if (required_adapter(recipe) != ('display_render_led_10mm', identity)
            or recipe['model']['relative_path'] != 'LED_THT.3dshapes/LED_D10.0mm.step'
            or recipe.get('camera_direction') != [.8, -3., .86]):
        raise ValueError('Review the 10 mm LED model and camera')
    studio = studio_for_recipe(json.loads(renderer.STUDIO.read_bytes()), recipe)
    if studio is None:
        raise ValueError('Invalid camera direction')
    if output and output.exists() and (not output.is_dir() or any(output.iterdir())):
        raise FileExistsError('Keep the existing output')
    with TemporaryDirectory() as temp:
        settings = Path(temp) / 'studio.json'
        settings.write_text(json.dumps(studio), encoding='utf8')
        with patch.object(renderer, 'STUDIO', settings):
            renderer.generate(part, output=output, check=output is None, force=True)
    if output is None:
        return
    path = output / 'manifest.json'
    manifest = json.loads(path.read_bytes())
    if (manifest['recipe'] != recipe or manifest['studio'] != studio
            or renderer.digest(__file__) != identity):
        raise ValueError('LED render inputs changed')
    manifest['model']['adapter_sha256'] = identity
    path.write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf8')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('part')
    parser.add_argument('--output', type=Path, help='Omit for geometry checks only')
    args = parser.parse_args()
    generate(args.part, args.output)
