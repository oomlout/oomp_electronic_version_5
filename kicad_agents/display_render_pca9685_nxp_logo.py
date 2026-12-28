"""Stage a PCA9685 marking with the datasheet logo and sample-derived layout.

The fixed order code and NXP artwork are supported by retained evidence.
Typeface, exact placement, finish and the flat dark pin-one marker are
illustrative. Sample-specific production rows are intentionally omitted.
"""
import argparse
import hashlib
import json
from pathlib import Path
from unittest.mock import patch

from PIL import Image, ImageChops

from kicad_agents import display_render as renderer
from kicad_agents.display_render_dark_index import DARK_INDEX, darken_scene

PART = 'electronic_ic_driver_led_pwm_16_channel_tssop_28_nxp_pca9685pw_118'
PHOTO = renderer.ROOT / 'source_file/display_render/evidence' / PART / 'jlcpcb_sample_photo.jpg'
PHOTO_SHA = '29538dd3d2db16b45d4ddfe30c508102a7cedc347ea45df044a046568949d31f'
LOGO = renderer.ROOT / 'source_file/display_render/evidence/nxp_pca9685_datasheet_logo/logo_mask.png'
LOGO_SHA = '2543edc79f1a869e264b1a25509b5123c5e11f60053f5381a313f5fc353135e9'
DARK_SOURCE = renderer.ROOT / 'kicad_agents/display_render_dark_index.py'
DARK_SHA = 'c4691a4f71e813ce3f3d2b47d5b29b8a87b70b7235a7d79cc05e25eaf42136c1'
MAT_TEXTURE_HOOK = True
original_textures = renderer.create_textures


def check_sources():
    for path, expected in ((PHOTO, PHOTO_SHA), (LOGO, LOGO_SHA), (DARK_SOURCE, DARK_SHA)):
        if renderer.digest(path) != expected:
            raise ValueError(f'Source changed: {path}')


def create_textures(marking, text, bounds_mm, folder):
    if text != 'PCA9685PW' or marking.get('rotation_degrees') != 270:
        raise ValueError('Unexpected marking or rotation')
    if any(abs(a-b) > .03 for a, b in zip(bounds_mm, (6.4, 9.7, 1.1))):
        raise ValueError('Unexpected TSSOP-28 envelope')
    check_sources()
    result = original_textures(marking, text, bounds_mm, folder)
    path = Path(folder) / 'marking.png'
    upright = Image.open(path).convert('L').transpose(Image.Transpose.ROTATE_90)
    box = upright.getbbox()
    if not box:
        raise ValueError('Code mask missing')
    logo = Image.open(LOGO).convert('L')
    # In the retained sample, the NXP mark sits immediately left of the fixed
    # code and approximately spans the height of its lettering.
    max_height = max(1, round((box[3] - box[1]) * .85))
    max_width = max(1, round((box[2] - box[0]) * .24))
    logo.thumbnail((max_width, max_height), Image.Resampling.LANCZOS)
    xy = (box[0] - logo.width - max(1, round(logo.height * .2)), box[1] + (box[3]-box[1]-logo.height)//2)
    if xy[0] < 0 or xy[1] < 0 or xy[0] + logo.width > upright.width or xy[1] + logo.height > upright.height:
        raise ValueError('Logo extends outside marking texture; adjust composition after review')
    layer = Image.new('L', upright.size, 0)
    layer.paste(logo, xy)
    combined = ImageChops.lighter(upright, layer)
    # Adding the logo left of an already centred code moves the combined
    # marking off-centre. Re-centre the complete group so it remains on the
    # moulded body instead of clipping against its end.
    combined_box = combined.getbbox()
    shift = (combined.width - (combined_box[2] - combined_box[0])) // 2 - combined_box[0]
    combined = ImageChops.offset(combined, shift, 0)
    combined.transpose(Image.Transpose.ROTATE_270).save(path)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('part', choices=[PART])
    parser.add_argument('--output', required=True)
    parser.add_argument('--pixels', type=int)
    parser.add_argument('--samples', type=int)
    args = parser.parse_args()
    if not Path(args.output).resolve().is_relative_to((renderer.ROOT / 'tmp/candidates').resolve()):
        raise ValueError('Prototype output must remain staged')
    check_sources()
    import mitsuba as mi
    adapter_hash = renderer.digest(__file__)
    original_scene, original_load = renderer.render_scene, mi.load_dict

    def render_scene(*pos, **kw):
        def load_scene(scene, *more, **extra):
            return original_load(darken_scene(scene), *more, **extra)
        with patch.object(mi, 'load_dict', load_scene):
            image, details = original_scene(*pos, **kw)
        details['materials']['pin_indicator'] = DARK_INDEX.copy()
        return image, details

    with patch.object(renderer, 'create_textures', create_textures), patch.object(renderer, 'render_scene', render_scene):
        renderer.generate(args.part, output=args.output, pixels=args.pixels, samples=args.samples, force=True)
    check_sources()
    if renderer.digest(__file__) != adapter_hash:
        raise RuntimeError('Adapter changed during render')
    path = Path(args.output) / 'manifest.json'
    manifest = json.loads(path.read_text(encoding='utf8'))
    manifest['model'].update({'adapter_sha256': adapter_hash, 'logo_sha256': LOGO_SHA,
                              'sample_photo_sha256': PHOTO_SHA, 'dark_index_source_sha256': DARK_SHA,
                              'material_note': 'Sample-guided NXP logo placement and flat dark index; layout and finish illustrative.'})
    manifest['input_fingerprint'] = hashlib.sha256((manifest['input_fingerprint'] + adapter_hash + LOGO_SHA + PHOTO_SHA + DARK_SHA).encode('ascii')).hexdigest()
    path.write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf8')


if __name__ == '__main__':
    main()
