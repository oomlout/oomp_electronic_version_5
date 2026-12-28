"""Extract the larger marking-legend logo from the saved AP3012 datasheet.

This is a datasheet diagram, not a photograph of a particular production lot.
The script checks the source and embedded-image properties before writing.
"""
from hashlib import sha256
from io import BytesIO
from pathlib import Path

import pymupdf
from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parents[1]
PDF = ROOT / ('config/zcode_part_details/'
              'electronic_ic_power_management_boost_converter_adjustable_sot_23_5_'
              'diodes_incorporated_ap3012ktr_g1/datsheet.pdf')
PDF_SHA256 = 'f2fa083fb48cec67733d7d8495a734110c389b4ebb05d8e0b10327a35a4a52c2'
OUTPUT = ROOT / 'source_file/display_render/evidence/diodes_ap3012_legend_logo'


def main():
    if sha256(PDF.read_bytes()).hexdigest() != PDF_SHA256:
        raise ValueError('AP3012 datasheet has changed; inspect before extracting')
    document = pymupdf.open(PDF)
    page = document[6]
    candidates = [im for im in page.get_images() if im[0] == 86 and im[2:4] == (53, 48)]
    if len(candidates) != 1:
        raise ValueError('Expected page 7 logo image is missing or ambiguous')
    embedded = document.extract_image(candidates[0][0])
    logo = Image.open(BytesIO(embedded['image'])).convert('L')
    # Remove light JPEG background noise, while retaining anti-aliased edges.
    mask = ImageOps.invert(logo).point(lambda value: value if value >= 40 else 0)
    box = mask.getbbox()
    if box != (3, 6, 44, 43):
        raise ValueError(f'Unexpected logo bounds: {box}')
    OUTPUT.mkdir(parents=True, exist_ok=True)
    target = OUTPUT / 'logo_mask.png'
    if target.exists():
        raise FileExistsError(f'Refusing to replace existing evidence: {target}')
    mask.crop(box).save(target)
    print(f'{target}: {sha256(target.read_bytes()).hexdigest()}')


if __name__ == '__main__':
    main()
