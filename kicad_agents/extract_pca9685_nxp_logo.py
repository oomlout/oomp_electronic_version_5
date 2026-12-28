"""Extract the NXP logo from the retained PCA9685 datasheet for a display draft.

The output is a single-channel coverage mask. This does not validate the
position or dimensions of a package marking: compare those with a real sample.
"""
from hashlib import sha256
import json
from pathlib import Path

import fitz
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'config/zcode_part_details/electronic_ic_driver_led_pwm_16_channel_tssop_28_nxp_pca9685pw_118/datsheet.pdf'
OUT = ROOT / 'source_file/display_render/evidence/nxp_pca9685_datasheet_logo'
EXPECTED = '237d47f339cac4c3a0d56a5f0b4d3c93df71e3eb43f36ac57ea4ff38e6b2e585'
# Page 1 logo is vector artwork. Coordinates are PDF points (top-left origin).
CLIP = (431, 747, 548, 792)


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def main():
    if digest(SOURCE) != EXPECTED:
        raise ValueError('Datasheet changed; inspect the logo and update its pinned source first.')
    doc = fitz.open(SOURCE)
    pix = doc[0].get_pixmap(matrix=fitz.Matrix(4, 4), clip=fitz.Rect(*CLIP), alpha=False)
    image = Image.frombytes('RGB', (pix.width, pix.height), pix.samples)
    # Darkest channel isolates the coloured logo from the white page while
    # retaining antialiasing; white becomes transparent in the marking mask.
    mask = image.convert('RGB').split()
    import PIL.ImageChops
    mask = PIL.ImageChops.invert(PIL.ImageChops.darker(PIL.ImageChops.darker(mask[0], mask[1]), mask[2]))
    # The printed package logo is monochrome: turn the PDF's coloured fills
    # into solid coverage while preserving a narrow antialiased outer edge.
    mask = mask.point(lambda value: min(255, value * 8))
    bounds = mask.getbbox()
    if not bounds:
        raise ValueError('No logo artwork found in expected page region')
    mask = mask.crop(bounds)
    OUT.mkdir(parents=True, exist_ok=True)
    target = OUT / 'logo_mask.png'
    mask.save(target)
    info = {'source_file': SOURCE.relative_to(ROOT).as_posix(), 'source_sha256': EXPECTED,
            'page': 1, 'clip_points': CLIP, 'scale': 4, 'mask_sha256': digest(target),
            'limitation': 'Datasheet logo artwork only. Confirm package placement against exact-order sample; lettering and finish are illustrative.'}
    (OUT / 'provenance.json').write_text(json.dumps(info, indent=2) + '\n', encoding='utf8')
    print(f'Extracted {target.relative_to(ROOT)} ({mask.width}x{mask.height})')


if __name__ == '__main__':
    main()
