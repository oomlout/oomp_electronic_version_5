"""Render the six ready specialist recipes into a portable, review-only bundle."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import time
import traceback
import zipfile

ROOT = Path(__file__).resolve().parents[2]
os.chdir(ROOT)
sys.path.insert(0, str(ROOT))

PARTS = (
    'electronic_ic_power_management_buck_converter_adjustable_v_dfn3020_13_diodes_incorporated_ap63357dv_7',
    'electronic_ic_power_management_battery_fuel_gauge_wlcsp_9_onsemi_lc709203fxe_01mh',
    'electronic_ic_sensor_infrared_thermal_array_smd_14_panasonic_amg8833',
    'electronic_ic_sensor_air_quality_lga_9_sciosense_ens160_bglm',
    'electronic_ic_sensor_barometric_pressure_lcc_8_bosch_sensortec_bmp085',
    'electronic_sensor_microphone_digital_i2s_bottom_port_lga_6_invensense_ics_43434',
)
OUT = ROOT / 'tmp/candidates/faster_pc_results'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run_phase(command, phase, number, total, env, log):
    print(f'[{number}/{total}] {phase} started; detailed output is in the item log.', flush=True)
    start = time.monotonic()
    proc = subprocess.Popen(command, cwd=ROOT, env=env, stdout=log, stderr=subprocess.STDOUT)
    while True:
        try:
            code = proc.wait(timeout=20)
            break
        except subprocess.TimeoutExpired:
            elapsed = int(time.monotonic() - start)
            print(f'[{number}/{total}] {phase} still running ({elapsed}s elapsed)', flush=True)
    if code:
        raise subprocess.CalledProcessError(code, command)
    print(f'[{number}/{total}] {phase} finished in {int(time.monotonic() - start)}s.', flush=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--preflight', action='store_true')
    parser.add_argument('--limit', type=int, help='Only process the first N items (for testing).')
    args = parser.parse_args()
    import cadquery  # noqa: F401
    import cv2  # noqa: F401
    import mitsuba  # noqa: F401
    import PIL  # noqa: F401
    import yaml  # noqa: F401
    from kicad_agents.intake_render import blender_path
    from kicad_agents.render_device import report_devices
    from kicad_agents.specialized_render_dispatch import REGISTRY, validate_bundle
    # Validate imports that the bundle checker loads only after rendering.
    from kicad_agents.display_render import locate_model  # noqa: F401
    from kicad_agents.display_render_studio import studio_for_recipe  # noqa: F401
    from kicad_agents.mat_render_action import current  # noqa: F401
    from kicad_agents.publish_reviewed_display import validate_images  # noqa: F401
    from kicad_agents.package_markings import marking_text  # noqa: F401
    from working_oomp_populate_display_render import (  # noqa: F401
        renderer_source_available, renderer_supports_marking, source_available,
    )

    blender = Path(blender_path())
    if not blender.is_file():
        raise FileNotFoundError(f'Blender executable not found: {blender}')
    os.environ['OOMP_RENDER_BACKEND'] = 'auto_cuda'
    report_devices(blender)
    recipes = json.loads((ROOT / 'source_file/display_render/recipes.json').read_bytes())
    for part in PARTS:
        recipe = recipes[part]
        model = recipe['model']
        adapter = model['required_adapter']
        if adapter['module'] not in REGISTRY:
            raise ValueError(f'{part}: adapter is not registered')
        for item in (model, adapter, recipe['marking']['evidence']):
            path = item.get('relative_path') or item.get('file')
            if item is adapter:
                path = 'kicad_agents/' + adapter['module'] + '.py'
            if path and sha(ROOT / path) != item['sha256']:
                raise ValueError(f'{part}: source hash mismatch: {path}')
    print(f'Preflight passed: {len(PARTS)} pinned recipes; Blender: {blender}', flush=True)
    if args.preflight:
        return 0
    if args.limit is not None and args.limit < 1:
        parser.error('--limit must be at least 1')
    selected = PARTS[:args.limit] if args.limit else PARTS
    OUT.mkdir(parents=True, exist_ok=True)
    env = os.environ.copy()
    env['OOMP_DETAILED_RENDER_PYTHON'] = sys.executable
    outcomes = []
    for number, part in enumerate(selected, 1):
        recipe = recipes[part]
        module = recipe['model']['required_adapter']['module']
        folder = OUT / part
        display = folder / 'data/display_render'
        try:
            if folder.exists():
                validate_bundle(part, recipe, display)
                status = 'already_validated'
            else:
                display.mkdir(parents=True)
                with (OUT / (part + '.log')).open('w', encoding='utf8') as log:
                    print(f'[{number}/{len(selected)}] {part}', flush=True)
                    run_phase([sys.executable, '-m', 'kicad_agents.' + module,
                               *REGISTRY[module](part, display)], 'Studio', number, len(selected), env, log)
                    run_phase([sys.executable, '-c',
                               'from kicad_agents.mat_render_action import build; import sys; build(sys.argv[1])',
                               str(folder)], 'Measuring mat', number, len(selected), env, log)
                    run_phase([sys.executable, '-c',
                               'from kicad_agents.pinout_render_action import build; import sys; build(sys.argv[1])',
                               str(folder)], 'Pinout', number, len(selected), env, log)
                validate_bundle(part, recipe, display)
                status = 'rendered_and_validated'
            print(f'{part}: {status}', flush=True)
            outcomes.append({'id': part, 'status': status})
        except Exception as exc:
            print(f'{part}: FAILED: {exc}', flush=True)
            outcomes.append({'id': part, 'status': 'failed', 'error': str(exc),
                             'traceback': traceback.format_exc()})
        (OUT / 'results.json').write_text(json.dumps(outcomes, indent=2), encoding='utf8')
    archive = ROOT / 'faster_pc_render_results.zip'
    with zipfile.ZipFile(archive, 'w', compression=zipfile.ZIP_DEFLATED, compresslevel=3) as z:
        for file in sorted(OUT.rglob('*')):
            if file.is_file():
                z.write(file, file.relative_to(ROOT))
    print(f'Return this file for inspection: {archive}', flush=True)
    return int(any(x['status'] == 'failed' for x in outcomes))


if __name__ == '__main__':
    raise SystemExit(main())
