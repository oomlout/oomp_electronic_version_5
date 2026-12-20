"""Render reviewed JST SH side-entry connectors with natural-ivory housing."""
import argparse, hashlib, json
from pathlib import Path
import mitsuba as mi
from kicad_agents import display_render as renderer

PARTS = {
    'electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_12_pin_jst_sm12b_srss_tb',
    'electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_13_pin_jst_sm13b_srss_tb',
    'electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_14_pin_jst_sm14b_srss_tb',
}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('part', choices=sorted(PARTS))
    parser.add_argument('--output', required=True)
    parser.add_argument('--pixels', type=int)
    parser.add_argument('--samples', type=int)
    args = parser.parse_args()
    output = Path(args.output)
    if output.exists() and any(output.iterdir()):
        raise FileExistsError('Existing output preserved')
    renderer.STUDIO = renderer.ROOT / 'source_file/display_render/studio_jst_sh_front.json'
    recipe = json.loads(renderer.RECIPES.read_bytes())[args.part]
    if recipe['represented_manufacturer'] != 'JST' or recipe['package'] not in ('jst_sh_side_entry_12p', 'jst_sh_side_entry_13p', 'jst_sh_side_entry_14p'):
        raise ValueError('Unexpected reviewed package')
    adapter_hash = renderer.digest(__file__)
    original = mi.load_dict
    seen = []
    def ivory(scene, *a, **kw):
        body = scene['coating']['bsdf']['body']
        body['diffuse_reflectance'] = {'type': 'rgb', 'value': [.53, .51, .44]}
        seen.append(True)
        return original(scene, *a, **kw)
    mi.load_dict = ivory
    try:
        renderer.generate(args.part, output=output, pixels=args.pixels, samples=args.samples, force=True)
    finally:
        mi.load_dict = original
    if len(seen) != 1 or renderer.digest(__file__) != adapter_hash:
        raise RuntimeError('Material adapter changed during rendering')
    path = output / 'manifest.json'
    manifest = json.loads(path.read_text(encoding='utf8'))
    manifest['model']['adapter_sha256'] = adapter_hash
    manifest['input_fingerprint'] = hashlib.sha256((manifest['input_fingerprint'] + adapter_hash).encode('ascii')).hexdigest()
    path.write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf8')

if __name__ == '__main__':
    main()
