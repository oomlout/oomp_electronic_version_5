"""Render one evidence-backed intake recipe without modifying the recipe catalogue."""
import argparse
import json
import tempfile
from pathlib import Path

from kicad_agents import display_render


def main():
    # Avoid exhausting Windows worker-thread resources when denoising after a
    # GPU render. This does not change the marking or rendering recipe.
    import cv2
    cv2.setNumThreads(1)
    parser = argparse.ArgumentParser()
    parser.add_argument('part_id')
    parser.add_argument('recipe_path', type=Path)
    parser.add_argument('--output', type=Path)
    parser.add_argument('--pixels', type=int)
    parser.add_argument('--samples', type=int)
    args = parser.parse_args()
    recipe = json.loads(args.recipe_path.read_text(encoding='utf-8'))
    with tempfile.TemporaryDirectory(prefix='oomp-recipe-') as temporary:
        registry = Path(temporary) / 'recipes.json'
        registry.write_text(json.dumps({args.part_id: recipe}), encoding='utf-8')
        display_render.RECIPES = registry
        display_render.generate(args.part_id, output=args.output, pixels=args.pixels, samples=args.samples)


if __name__ == '__main__':
    main()
