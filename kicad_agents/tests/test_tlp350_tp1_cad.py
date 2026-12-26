from pathlib import Path

import pytest

from kicad_agents import kicad_sexpr as sx
import working_oomp_populate_kicad_reviewed as reviewed


KEY = 'electronic_ic_optocoupler_gate_driver_optocoupler_sop_8_toshiba_tlp350_tp1_f'
ROOT = Path(__file__).resolve().parents[2]


def test_toshiba_reference_lands_and_pin_one():
    path = ROOT / 'parts' / KEY / 'data/kicad/machine_solder' / f'{KEY}.kicad_mod'
    pads = {int(p[1]): p for p in sx.children(sx.parse(path.read_text(encoding='utf8')), 'pad')}
    assert set(pads) == set(range(1, 9))
    assert tuple(float(v) for v in sx.child(pads[1], 'at')[1:3]) == (-4.35, -3.81)
    assert tuple(float(v) for v in sx.child(pads[8], 'at')[1:3]) == (4.35, -3.81)
    assert all(tuple(float(v) for v in sx.child(p, 'size')[1:3]) == (1.6, 1.5) for p in pads.values())


def test_exact_order_guard_rejects_wrong_master_and_order(monkeypatch):
    row = dict(reviewed.reviewed_masters()[KEY])
    monkeypatch.setattr(reviewed, 'reviewed_masters', lambda: {KEY: row})
    part = {'part_number_manufacturer': 'TLP350(TP1,F)', 'part_number_lcsc': 'C5003'}
    reviewed.apply_reviewed_masters({KEY: part})
    assert part['kicad']['allow_project_fallback'] is False
    assert 'isolation' in part['kicad_assembly_note']
    row['machine_solder'] = 'Wrong:Master'
    with pytest.raises(ValueError):
        reviewed.apply_reviewed_masters({KEY: {'part_number_manufacturer': 'TLP350(TP1,F)', 'part_number_lcsc': 'C5003'}})
    row['machine_solder'] = 'OOMP_Custom:' + KEY
    with pytest.raises(ValueError):
        reviewed.apply_reviewed_masters({KEY: {'part_number_manufacturer': 'TLP350F', 'part_number_lcsc': 'C5003'}})
    near = {KEY + '_other': {}}
    reviewed.apply_reviewed_masters(near)
    assert 'kicad' not in near[KEY + '_other']
