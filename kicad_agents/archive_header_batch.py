"""Archive old labelled header references and refresh up to five studio pages."""
import argparse
import copy
from pathlib import Path

import yaml
from kicad_agents import archive_header_reference as archive
from working_oomp_populate_display_render import ROOT, apply_extras


def run(ids):
    if not 1 <= len(ids) <= 5 or len(set(ids)) != len(ids):
        raise ValueError('Select one to five distinct exact header IDs')
    parts = {}
    for part_id in ids:
        source = ROOT / 'parts_source' / part_id / 'working.yaml'
        if not source.is_file():
            raise FileNotFoundError(source)
        parts[part_id] = yaml.safe_load(source.read_bytes())
    # Validate the installed bundles before changing any source record.
    checked = copy.deepcopy(parts)
    apply_extras(checked)
    if any(not checked[part_id].get('display_render') for part_id in ids):
        raise ValueError('An installed studio render is missing or damaged')
    for part_id in ids:
        archive.archive(part_id)
    # Re-read archived records; the normal publisher derives metadata this way.
    parts = {part_id: yaml.safe_load((ROOT / 'parts_source' / part_id / 'working.yaml').read_bytes())
             for part_id in ids}
    apply_extras(parts)
    if any(not parts[part_id].get('display_render') for part_id in ids):
        raise ValueError('A render became unavailable after archiving')
    for part_id in ids:
        source = ROOT / 'parts_source' / part_id / 'working.yaml'
        source.write_text(yaml.safe_dump(parts[part_id], allow_unicode=True), encoding='utf-8')

    import working_oomp
    from kicad_agents.readme_action import regenerate_readmes
    from kicad_agents.web_manifest_action import build_web_manifest
    working_oomp.main(exact_part_ids=ids, regenerate_pngs=False)
    regenerate_readmes(part_ids=set(ids), output_names={'README.md'})
    for part_id in ids:
        folder = ROOT / 'parts' / part_id
        build_web_manifest({'directory': str(folder)})
        source = ROOT / 'parts_source' / part_id
        rendered = yaml.safe_load((folder / 'working.yaml').read_bytes())
        if rendered.get('model_3d') != parts[part_id].get('model_3d'):
            raise ValueError(f'Source and generated model metadata differ: {part_id}')
        readme = (folder / 'README.md').read_text(encoding='utf-8')
        required = ['data/display_render/render.png', 'data/archive/model_3d_render.png',
                    'data/archive/model_3d_source.json']
        if any(item not in readme or not (folder / item).is_file() for item in required):
            raise ValueError(f'Page or archive links are incomplete: {part_id}')
        if '![AI-generated header reference]' in readme:
            raise ValueError(f'Old illustration is still displayed inline: {part_id}')
        if any(f'<img src="{path}"' in readme for path in
               ('data/model_3d_render.png', 'data/archive/model_3d_render.png')):
            raise ValueError(f'Old illustration is still shown as a thumbnail: {part_id}')
        for name in ('model_3d_render.png', 'model_3d_source.json'):
            if archive.sha(source / name) != archive.sha(folder / 'data/archive' / name):
                raise ValueError(f'Archived content differs: {part_id}/{name}')
        print('Archived and checked', part_id, flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('part_ids', nargs='+')
    run(parser.parse_args().part_ids)
