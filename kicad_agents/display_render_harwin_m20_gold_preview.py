"""Render an illustrative gold-contact/tin-termination Harwin M20 preview.

Uses the existing drawing-based tin model only as transient input; no CAD or
catalogue files are changed. The plating split is deliberately approximate.
"""
import argparse
import copy
import hashlib
import json
from pathlib import Path

import cadquery as cq
import mitsuba as mi

from kicad_agents import crimp_studio
from kicad_agents.crimp_3d import verify_solid
from working_oomp_populate_connector_crimp_data import PARTS

PART = 'electronic_connector_header_2_54_mm_pitch_crimp_1_pin_socket_22_to_30_awg_gold_harwin_m20_1180042'
TIN = 'electronic_connector_header_2_54_mm_pitch_crimp_1_pin_socket_22_to_30_awg_tin_harwin_m20_1180046'


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    parser.add_argument('--samples', type=int, default=24)
    parser.add_argument('--resolution', type=int, default=600)
    args = parser.parse_args()
    meta = args.output.with_suffix('.json')
    if args.output.exists() or meta.exists():
        raise FileExistsError('Existing output preserved')
    rows = [r for r in PARTS if r['id'] == PART and r['mpn'] == 'M20-1180042']
    if len(rows) != 1:
        raise ValueError('Gold contact identity is ambiguous')
    row = rows[0]
    model = Path('parts') / TIN / 'data/model_3d.step'
    drawing = Path('parts') / PART / 'data/datasheet.pdf'
    if digest(drawing) != '979e855cdbbca9692c5eaff306cb775658cefeb24303ba21f640e210f1021ca9':
        raise ValueError('Harwin drawing changed')
    frozen = {'model_sha256': digest(model), 'drawing_sha256': digest(drawing),
              'adapter_sha256': digest(__file__), 'studio_sha256': digest(crimp_studio.__file__)}
    shape = cq.importers.importStep(str(model)).val()
    verify_solid(shape, row)
    old_load = mi.load_dict
    seen = []

    def split_materials(scene, *a, **kw):
        if not isinstance(scene, dict) or scene.get('type') != 'scene':
            raise ValueError('Unexpected studio scene')
        if scene.get('camera', {}).get('fov') != 26:
            raise ValueError('Unexpected studio camera')
        scene['camera']['fov'] = 21
        part = scene.get('part', {})
        source = Path(part.get('filename', ''))
        if part.get('type') != 'obj' or not source.is_file():
            raise ValueError('Unexpected studio mesh')
        lines = source.read_text(encoding='ascii').splitlines()
        vertices = [line for line in lines if line.startswith('v ')]
        faces = [line for line in lines if line.startswith('f ')]
        xyz = [tuple(map(float, v.split()[1:4])) for v in vertices]
        # The model's socket runs from x=0 to x=4.5 mm of the 11.7 mm length.
        # crimp_studio centres x and scales by 11.7 mm; assign triangles by
        # centroid. This shows the material roles, not a measured plating edge.
        threshold = (4.5 - 11.7 / 2) / 11.7
        groups = [[], []]
        for face in faces:
            inds = [int(v) - 1 for v in face.split()[1:]]
            cx = sum(xyz[i][0] for i in inds) / len(inds)
            groups[0 if cx < threshold else 1].append(face)
        if not all(groups):
            raise ValueError('Material split produced an empty region')
        parts = []
        for label, group in zip(('gold', 'tin'), groups):
            path = source.with_name(label + '.obj')
            path.write_text('\n'.join(vertices + group) + '\n', encoding='ascii')
            parts.append(path)
        gold = copy.deepcopy(part)
        gold['filename'] = str(parts[0])
        gold['bsdf'] = {'type': 'principled', 'base_color': crimp_studio.rgb(.55, .31, .10),
                        'metallic': 1.0, 'roughness': .24, 'anisotropic': .18}
        tin = copy.deepcopy(part)
        tin['filename'] = str(parts[1])
        tin['bsdf'] = {'type': 'principled', 'base_color': crimp_studio.rgb(.34, .36, .39),
                       'metallic': 1.0, 'roughness': .24, 'anisotropic': .18}
        scene['part'] = gold
        scene['tin_termination'] = tin
        seen.append(True)
        return old_load(scene, *a, **kw)

    mi.load_dict = split_materials
    try:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        crimp_studio.render_studio(shape, row, args.output, samples=args.samples, resolution=args.resolution)
    finally:
        mi.load_dict = old_load
    if len(seen) != 1 or frozen != {'model_sha256': digest(model), 'drawing_sha256': digest(drawing),
                                     'adapter_sha256': digest(__file__), 'studio_sha256': digest(crimp_studio.__file__)}:
        raise RuntimeError('Scene or source changed during render')
    meta.write_text(json.dumps({'part_id': PART, **frozen, 'samples': args.samples,
        'resolution': args.resolution, 'render_sha256': digest(args.output),
        'appearance_status': 'Gold contact region and tin termination; outer coverage and boundary illustrative.',
        'geometry_status': 'Existing drawing-based simplified tin model; spring and latch omitted.',
        'finish_source': 'https://www.harwin.com/products/M20-1180042'}, indent=2) + '\n', encoding='utf8')
    print('Rendered illustrative contact preview:', args.output, flush=True)


if __name__ == '__main__':
    main()
