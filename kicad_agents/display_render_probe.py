"""List outstanding display candidates and the actual model references in their KiCad footprints."""
import argparse
from collections import Counter
from functools import lru_cache
import json
from pathlib import Path
import re

import yaml

from kicad_agents import kicad_sexpr as sx
from kicad_agents.display_render import ROOT, RECIPES, locate_model
from kicad_agents.kicad_library_agent import Masters


CATEGORIES = ('connector', 'led', 'diode', 'crystal', 'switch', 'sensor')


def footprint_models(path):
    if path is None:
        return []
    entries = []
    for node in sx.children(sx.parse(path.read_text(encoding='utf8')), 'model'):
        reference = str(node[1])
        match = re.fullmatch(r'\$\{KICAD(?:\d+_)?3DMODEL_DIR\}/(.+)', reference)
        step = None
        if match:
            relative = Path(match[1])
            if relative.suffix.lower() in {'.step', '.stp', '.wrl'}:
                candidate = relative.with_suffix('.step') if relative.suffix.lower() == '.wrl' else relative
                try:
                    locate_model(candidate)
                    step = candidate.as_posix()
                except FileNotFoundError:
                    pass
        entries.append({'reference': reference, 'installed_step': step,
                        'placement': [sx.dumps(child) for child in node[2:] if isinstance(child, list)]})
    return entries


def probe(categories, *, include_published=False):
    masters = Masters()
    models = lru_cache(maxsize=None)(lambda footprint: footprint_models(masters.footprint_path(footprint)))
    recipes = json.loads(RECIPES.read_bytes())
    rows = []
    for category in categories:
        for source in sorted((ROOT / 'parts_source').glob(f'electronic_{category}_*/working.yaml')):
            part_id = source.parent.name
            dest = ROOT / 'parts' / part_id / 'data'
            published = (dest / 'display_render/manifest.json').is_file()
            if published and not include_published:
                continue  # Full published-output integrity is checked by display_render_inventory.
            data = yaml.load(source.read_bytes(), Loader=getattr(yaml, 'CSafeLoader', yaml.SafeLoader))
            footprints = data.get('kicad') or {}
            footprint = footprints.get('machine_solder') or footprints.get('hand_solder') or ''
            candidates = models(footprint)
            if published:
                state = 'studio files'
            elif part_id in recipes:
                state = 'prepared'
            elif (dest / 'model_3d_render.png').is_file():
                state = 'legacy image'
            elif any(row['installed_step'] for row in candidates):
                state = 'footprint STEP'
            else:
                state = 'research'
            rows.append(dict(id=part_id, category=category, family=data.get('taxonomy_3'),
                             construction=data.get('taxonomy_5'), pitch_or_mount=data.get('taxonomy_4'),
                             state=state, footprint=footprint, models=candidates,
                             prepared_model=recipes.get(part_id, {}).get('model', {}).get('relative_path'),
                             local_drawing=(source.parent / 'datasheet.pdf').is_file() or (dest / 'datasheet.pdf').is_file()))
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--category', choices=CATEGORIES, action='append')
    parser.add_argument('--output', type=Path, help='Optional JSON report with every ID and all model references')
    args = parser.parse_args()
    categories = list(dict.fromkeys(args.category or CATEGORIES))
    rows = probe(categories)
    for category in categories:
        print(category, dict(Counter(row['state'] for row in rows if row['category'] == category)))
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(rows, indent=2) + '\n', encoding='utf8')


if __name__ == '__main__':
    main()
