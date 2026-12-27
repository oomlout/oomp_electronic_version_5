"""Extract the fixed package symbol from the retained exact-order sample.

Perspective and threshold settings were visually checked against the saved
photo. The resulting mask is illustrative, not manufacturer artwork; it is
kept separate from the variable sample production codes.
"""
import hashlib
from pathlib import Path

import cv2
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
PART = 'electronic_ic_logic_hex_buffer_level_shifter_soic_16_nexperia_74hc4050d_653'
EVIDENCE = ROOT / 'source_file/display_render/evidence' / PART
PHOTO = EVIDENCE / 'jlcpcb_sample_photo.jpg'
OUTPUT = EVIDENCE / 'jlcpcb_sample_symbol_mask.png'


def main():
    photo = cv2.imread(str(PHOTO), cv2.IMREAD_COLOR)
    if photo is None or photo.shape[:2] != (900, 900):
        raise ValueError('Unexpected or missing retained sample photograph')
    source = np.float32([[339, 315], [588, 180], [682, 266], [433, 407]])
    target = np.float32([[0, 0], [800, 0], [800, 320], [0, 320]])
    flat = cv2.warpPerspective(photo, cv2.getPerspectiveTransform(source, target), (800, 320))
    grey = cv2.cvtColor(flat, cv2.COLOR_BGR2GRAY)
    symbol = cv2.threshold(grey[180:302, 105:222], 145, 255, cv2.THRESH_BINARY)[1]
    if not cv2.imwrite(str(OUTPUT), symbol):
        raise OSError('Could not save the source-derived mask')
    print('photo sha256', hashlib.sha256(PHOTO.read_bytes()).hexdigest())
    print('mask sha256 ', hashlib.sha256(OUTPUT.read_bytes()).hexdigest())
    print('Source-derived symbol includes no sample production text; appearance is illustrative.')


if __name__ == '__main__':
    main()
