"""Generate a provenance-checked mat for an explicitly provisional intake render."""
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile

from kicad_agents.intake_render import AGENTS, ROOT, apply_placement, blender_path, cad_python
from kicad_agents.mat_render_action import SCENE

SCRIPT = AGENTS / 'intake_mat_blender.py'
OUTPUTS = ('mat.png', 'mat_preview.webp')


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def inputs(folder, sideways):
    return {'studio_manifest': digest(folder / 'manifest.json'), 'scene': digest(SCENE),
            'renderer': digest(SCRIPT), 'camera': digest(AGENTS / 'mat_blender.py'),
            'mesh_exporter': digest(AGENTS / 'intake_step_mesh.py'),
            'placement': digest(AGENTS / 'intake_render.py'), 'action': digest(Path(__file__)),
            'sideways': sideways}


def lay_on_side(part):
    footprint = part.get('kicad', {}).get('machine_solder') or ''
    return part.get('taxonomy_2') == 'led' and footprint.startswith('LED_THT:LED_D')


def current(folder, sideways):
    try:
        plain = json.loads((folder / 'manifest.json').read_bytes())
        manifest = json.loads((folder / 'mat_manifest.json').read_bytes())
        data = folder.parent
        model = (data / plain['source_model']).resolve()
        return (model.is_relative_to((data / 'kicad_models').resolve())
                and digest(model) == plain['source_model_sha256']
                and digest(folder / 'render.png') == plain['artifacts']['render.png']
                and manifest['inputs'] == inputs(folder, sideways) and all(
            digest(folder / name) == manifest['artifacts'][name] for name in OUTPUTS)
                )
    except (OSError, KeyError, TypeError, ValueError):
        return False


def build(directory, part):
    from PIL import Image
    directory = Path(directory).resolve()
    folder = directory / 'data/intake_render'
    plain = json.loads((folder / 'manifest.json').read_bytes())
    if plain['part_id'] != directory.name or plain['status'] != 'placeholder':
        raise ValueError('Intake manifest does not describe this part')
    if digest(folder / 'render.png') != plain['artifacts']['render.png']:
        raise ValueError('Provisional studio render changed')
    model = (directory / 'data' / plain['source_model']).resolve()
    if not model.is_relative_to((directory / 'data/kicad_models').resolve()) or digest(model) != plain['source_model_sha256']:
        raise ValueError('Provisional STEP model changed or is outside the model directory')
    sideways = lay_on_side(part)
    if current(folder, sideways):
        return
    fingerprint = inputs(folder, sideways)
    with tempfile.TemporaryDirectory(prefix='.intake-mat-', dir=folder) as temporary:
        scratch = Path(temporary)
        mesh = scratch / 'mesh.json'
        subprocess.run([cad_python(), str(AGENTS / 'intake_step_mesh.py'), str(model), str(mesh)], check=True, timeout=300)
        apply_placement(mesh, plain['placement'])
        subprocess.run([blender_path(), '-b', str(SCENE), '--python-exit-code', '1', '-P', str(SCRIPT),
                        '--', str(scratch), '1' if sideways else '0'], check=True, timeout=1800)
        with Image.open(scratch / 'mat.png') as image:
            if image.size != (900, 900):
                raise ValueError('Unexpected measuring-mat image size')
            image.thumbnail((300, 300), Image.Resampling.LANCZOS)
            image.convert('RGB').save(scratch / 'mat_preview.webp', quality=90, method=6)
        manifest = {'part_id': directory.name, 'status': 'placeholder', 'inputs': fingerprint,
                    'view': json.loads((scratch / 'view.json').read_bytes()),
                    'artifacts': {name: digest(scratch / name) for name in OUTPUTS}}
        (scratch / 'mat_manifest.json').write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf-8')
        if inputs(folder, sideways) != fingerprint or digest(model) != plain['source_model_sha256']:
            raise RuntimeError('Provisional model or mat inputs changed during rendering')
        for name in (*OUTPUTS, 'mat_manifest.json'):
            (scratch / name).replace(folder / name)
