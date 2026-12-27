"""Prepare the reviewed package meshes, UVs and ink for the Blender mat."""
import argparse
import ast
import importlib.util
import json
from pathlib import Path
import re
import sys
import types
from unittest.mock import patch

import numpy as np

from kicad_agents import display_render
from kicad_agents.display_render import ROOT, digest


def checked_module(path, expected_hash):
    if digest(path) != expected_hash:
        raise ValueError(f'Reviewed source changed: {path}')
    spec = importlib.util.spec_from_file_location('kicad_agents.' + path.stem, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def checked_renderer(path, expected_hash):
    """Load an archived split renderer with its exact, hash-checked texture helper.

    Split renderers resolve their project root from ``__file__``. An archive
    lives elsewhere, so executing it at the archive path changes that root.
    The historical code is executed unchanged with its original virtual path;
    a historical helper is substituted only after verifying its pinned hash.
    """
    current = Path(display_render.__file__).resolve()
    if path.resolve() == current:
        return checked_module(path, expected_hash)
    if digest(path) != expected_hash:
        raise ValueError(f'Reviewed source changed: {path}')
    source = path.read_text(encoding='utf-8')
    tree = ast.parse(source)
    assignments = [node for node in tree.body if isinstance(node, ast.Assign)
                   and any(isinstance(t, ast.Name) and t.id == 'RENDER_SOURCES' for t in node.targets)]
    if not assignments:
        return checked_module(path, expected_hash)
    if len(assignments) != 1:
        raise ValueError('Archived split renderer has no unambiguous dependency list')
    dependencies = ast.literal_eval(assignments[0].value)
    texture_name = 'helper/render/studio/textures.py'
    texture_hash = dependencies.get(texture_name)
    if not isinstance(texture_hash, str) or not re.fullmatch('[0-9a-f]{64}', texture_hash):
        raise ValueError('Archived renderer has no pinned texture helper')
    for name, expected in dependencies.items():
        dependency = (ROOT / name).resolve()
        if not dependency.is_relative_to(ROOT) or not re.fullmatch('[0-9a-f]{64}', expected):
            raise ValueError('Invalid archived renderer dependency')
        if name != texture_name and (not dependency.is_file() or digest(dependency) != expected):
            raise ValueError(f'Historical renderer dependency unavailable: {name}')
    texture_path = ROOT / texture_name
    if not texture_path.is_file() or digest(texture_path) != texture_hash:
        texture_path = ROOT / 'source_file/display_render/renderer_versions' / (texture_hash + '.py')
    if not texture_path.is_file() or digest(texture_path) != texture_hash:
        raise ValueError('Historical renderer texture helper unavailable')
    texture = checked_module(texture_path, texture_hash)
    actual_digest = texture.digest

    def historical_digest(candidate):
        if Path(candidate).resolve() == (ROOT / texture_name).resolve():
            return actual_digest(texture_path)
        return actual_digest(candidate)

    texture.digest = historical_digest
    module = types.ModuleType('kicad_agents.archived_display_render_' + expected_hash)
    module.__file__ = str(current)
    module.__package__ = 'kicad_agents'
    with patch.dict(sys.modules, {'helper.render.studio.textures': texture}):
        exec(compile(source, str(path), 'exec'), module.__dict__)
    return module


def apply_package_adapter(part, manifest, renderer, scratch):
    """Reuse the studio adapter's geometry and marking hooks in the CAD worker."""
    expected = manifest['model'].get('adapter_sha256')
    if not expected:
        return
    path = next((p for p in Path(__file__).parent.glob('display_render_*.py')
                 if digest(p) == expected), None)
    if path is None:
        archive = ROOT / 'source_file/display_render/renderer_versions' / (expected + '.py')
        if not re.fullmatch('[0-9a-f]{64}', expected) or not archive.is_file():
            raise ValueError('Reviewed package adapter unavailable')
        path = archive
    adapter = checked_module(path, expected)
    source = path.read_text(encoding='utf-8')
    # Explicit opt-in for reviewed texture-only adapters. Geometry adapters
    # can also opt in; the hash above pins the entire hook implementation.
    if getattr(adapter, 'MAT_TEXTURE_HOOK', False):
        if not callable(getattr(adapter, 'create_textures', None)):
            raise ValueError('Package texture hook is unavailable')
        if not callable(getattr(renderer, 'create_textures', None)):
            raise ValueError('Reviewed renderer texture helper is unavailable')
        if not hasattr(adapter, 'original_textures'):
            raise ValueError('Package texture hook has no original helper binding')
        # Use the helper belonging to the hash-checked renderer, including an
        # archived helper when the original render used an older version.
        adapter.original_textures = renderer.create_textures
        renderer.create_textures = adapter.create_textures
    needs_hooks = (re.search(r'renderer\.(write_meshes|create_textures)\s*=', source)
                   or (not hasattr(adapter, 'load') and 'display_lead_length_mm' in manifest['recipe']['model']))
    if not needs_hooks:
        if hasattr(adapter, 'load') and not manifest['recipe']['model']['relative_path'].endswith('.py'):
            renderer.load_coloured_step = adapter.load
        return

    # These older studio commands install their part-specific hooks inside main.
    # Capture them at the generate call, before the studio render or publication.
    class HooksInstalled(Exception):
        pass

    def capture(part_id, **kwargs):
        if part_id != part.name:
            raise ValueError('Studio adapter selected a different part')
        for key in ('load_coloured_step', 'write_meshes', 'create_textures'):
            setattr(renderer, key, getattr(display_render, key))
        raise HooksInstalled

    args = [str(path)]
    if re.search(r"add_argument\(['\"]part['\"]", source):
        args.append(part.name)
    args.extend(['--output', str(scratch / 'studio')])
    with patch.object(sys, 'argv', args), patch.multiple(
            display_render, generate=capture, locate_model=display_render.locate_model,
            load_coloured_step=renderer.load_coloured_step, create_textures=renderer.create_textures,
            write_meshes=renderer.write_meshes):
        try:
            adapter.main()
        except HooksInstalled:
            return
    raise ValueError('Studio adapter did not provide package hooks')


def package_geometry(part, manifest, renderer):
    model = manifest['recipe']['model']
    relative = model['relative_path']
    recorded = manifest['model']
    if re.fullmatch(r'kicad_agents/display_model_[a-z0-9_]+\.py', relative):
        generator = checked_module(ROOT / relative, model['sha256'])
        if 'source_step' in recorded:
            source = (ROOT / recorded['source_step']).resolve()
            if not source.is_relative_to(ROOT) or digest(source) != recorded['source_step_sha256']:
                raise ValueError('Package source STEP changed')
            if generator.__name__.endswith(('long_header', 'oobb_vertical')):
                mapping = json.loads((source.parent / 'model_3d_source.json').read_bytes())
                return generator.build(source, mapping['positions'], mapping['retained'])
            if generator.__name__.endswith('harwin_housing_detail'):
                positions = int(re.search(r'_(\d+)_pin', part.name)[1])
                return generator.build(source, model['expected_bounds_mm'], positions)
            return generator.build(source, model['expected_bounds_mm'])
        if generator.__name__.endswith(('jst_ph_sm4_top', 'jst_ph_sm4_side', '4ucon_1406')):
            return generator.build(int(re.search(r'_(\d+)_pin', part.name)[1]))
        if generator.__name__.endswith('idc_box_header'):
            return generator.build(model['supplier_reference'])
        return generator.build()
    local = part / 'data/kicad_models'
    source = display_render.locate_model(relative, local if (local / relative).is_file() else None)
    if digest(source) != model['sha256']:
        raise ValueError(f'Package source changed: {source}')
    return renderer.load_coloured_step(source, model)


def material_settings(manifest):
    if 'materials' in manifest['render']:
        return manifest['render']['materials']
    reference = manifest['composite']
    source = (ROOT / reference['master_manifest']).resolve()
    if not source.is_relative_to(ROOT / 'source_file/display_render/masters') or digest(source) != reference['master_manifest_sha256']:
        raise ValueError('Shared package material manifest changed')
    master = json.loads(source.read_bytes())
    if 'reference_manifests' in master:
        return master['reference_manifests']['black']['render']['materials']
    return master['render']['body.png']['materials']


def prepare(part, scratch):
    manifest = json.loads((part / 'data/display_render/manifest.json').read_bytes())
    recipe = manifest['recipe']
    model = recipe['model']
    renderer_hash = manifest['renderer_source_sha256']
    if not re.fullmatch('[0-9a-f]{64}', renderer_hash):
        raise ValueError('Invalid renderer digest')
    archive = ROOT / 'source_file/display_render/renderer_versions' / (renderer_hash + '.py')
    renderer = checked_renderer(archive if archive.exists() else Path(display_render.__file__), renderer_hash)
    apply_package_adapter(part, manifest, renderer, scratch)
    groups, lower, upper, _ = package_geometry(part, manifest, renderer)
    radial = recipe['family'] == 'radial_aluminum_capacitor'
    axial = recipe['family'] == 'axial_resistor'
    if radial:
        groups, lower, upper = renderer.prepare_radial(groups, lower, upper, recipe, manifest['studio'])
    if model.get('display_orientation') == 'to220_face_up':
        from kicad_agents.display_render_orientation import orient_to220_face_up
        lower, upper = orient_to220_face_up(groups, lower, upper)
    if 'display_scale_xyz' in model:
        lower, upper = renderer.scale_display_geometry(groups, lower, upper, model['display_scale_xyz'])
    bounds = upper - lower
    if not np.allclose(bounds, manifest['model']['actual_bounds_mm'], atol=.002, rtol=0):
        raise ValueError('Prepared package differs from the reviewed display dimensions')
    marking = recipe['marking']
    text = manifest['marking']['text']
    if radial:
        font = renderer.create_radial_textures(marking, text, model['radial_stretch'], scratch)
    else:
        font = renderer.create_textures(marking, '' if axial else text, bounds, scratch)
    if axial:
        renderer.create_axial_band_texture(marking, lower, upper, scratch)
    if text and not axial and (manifest['marking'].get('font') or {}).get('sha256') not in (None, font['sha256']):
        raise ValueError('Package marking font changed')
    scale = renderer.write_meshes(groups, lower, upper, scratch)
    materials = material_settings(manifest)
    package = {'bounds_mm': bounds.tolist(), 'unit_mm': scale,
               'materials': {role: materials[role] for role in groups},
               'bump_disabled_roles': recipe.get('disable_bump_for', [])}
    (scratch / 'package.json').write_text(json.dumps(package), encoding='utf-8')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('part', type=Path)
    parser.add_argument('scratch', type=Path)
    args = parser.parse_args()
    prepare(args.part, args.scratch)
