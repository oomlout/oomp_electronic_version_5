"""Generate only the approved generic hole masters with python -m kicad_agents.mounting_holes."""

from pathlib import Path

from oomp_populate_helper import build_oomp_id
from working_oomp_populate_kicad_decisions import HOLE_LIBRARY, apply_decision, decisions, hole_name
import working_oomp_populate_mounting_hole

LIBRARY = Path(__file__).resolve().parents[1] / 'source_file/kicad_library' / (HOLE_LIBRARY + '.pretty')
ANNULUS = 0.5
COURTYARD = 0.25


def master(key, part):
    apply_decision(dict(part, kicad={}))
    x, y = (part['hole_size_mm'][axis] for axis in ('x', 'y'))
    plated = part['hole_plating'] == 'plated'
    slot = part['hole_style'] == 'slot'
    drill = f'oval {x:g} {y:g}' if slot else f'{x:g}'
    pad = '"1" thru_hole' if plated else '"" np_thru_hole'
    shape = 'oval' if slot else 'circle'
    ring = ANNULUS if plated else 0
    w, h = x + 2 * ring, y + 2 * ring
    cx, cy = w / 2 + COURTYARD, h / 2 + COURTYARD
    name = hole_name(key)
    return f"""(footprint "{name}"
  (version 20240108)
  (generator "oomp")
  (layer "F.Cu")
  (descr "OOMP {part['hole_plating']} {part['hole_style']}, finished X {x:g} mm Y {y:g} mm")
  (property "Reference" "H**" (at 0 {-cy-1:g}) (layer "F.SilkS")
    (effects (font (size 1 1) (thickness 0.15))))
  (property "Value" "{name}" (at 0 {cy+1:g}) (layer "F.Fab")
    (effects (font (size 1 1) (thickness 0.15))))
  (attr exclude_from_pos_files exclude_from_bom)
  (fp_rect (start {-cx:g} {-cy:g}) (end {cx:g} {cy:g})
    (stroke (width 0.05) (type solid)) (fill none) (layer "F.CrtYd"))
  (pad {pad} {shape} (at 0 0) (size {w:g} {h:g}) (drill {drill}) (layers "*.Cu" "*.Mask"))
)
"""


def masters():
    options = []
    working_oomp_populate_mounting_hole.main(options=options)
    parts = {build_oomp_id(part): part for part in options}
    for key, row in decisions().items():
        if row['decision'] == 'mounting_hole':
            yield LIBRARY / (hole_name(key) + '.kicad_mod'), master(key, parts[key])


if __name__ == '__main__':
    LIBRARY.mkdir(exist_ok=True)
    for path, content in masters():
        path.write_bytes(content.encode())
