from pathlib import Path

import pytest

from kicad_agents import kicad_sexpr as sx
import working_oomp_populate_kicad_reviewed as reviewed


KEY = 'electronic_ic_power_management_buck_converter_wson_8_ep_2x2_texas_instruments_tps62067dsgr'
ROOT = Path(__file__).resolve().parents[2]


def test_dsg_land_and_stencil_geometry():
    path = ROOT / 'parts' / KEY / 'data/kicad/machine_solder' / f'{KEY}.kicad_mod'
    pads = sx.children(sx.parse(path.read_text(encoding='utf8')), 'pad')
    copper = [p for p in pads if p[1] == '9']
    assert len(copper) == 1
    assert tuple(float(v) for v in sx.child(copper[0], 'size')[1:3]) == (0.9, 1.6)
    paste = [p for p in pads if p[1] == '' and set(sx.child(p, 'layers')[1:]) == {'F.Paste'}]
    assert len(paste) == 2
    assert sorted(tuple(float(v) for v in sx.child(p, 'at')[1:3]) for p in paste) == [(0, -0.45), (0, 0.45)]
    assert all(tuple(float(v) for v in sx.child(p, 'size')[1:3]) == (0.9, 0.7) for p in paste)
    assert not any(sx.child(p, 'drill') for p in pads)


def test_tps62067_guard_and_near_miss(monkeypatch):
    row = dict(reviewed.reviewed_masters()[KEY])
    monkeypatch.setattr(reviewed, 'reviewed_masters', lambda: {KEY: row})
    part = {'part_number_manufacturer': 'TPS62067DSGR', 'part_number_lcsc': 'C7098'}
    reviewed.apply_reviewed_masters({KEY: part})
    assert part['kicad_ti_power_review_verified'] and part['kicad']['allow_project_fallback'] is False
    assert 'ground' in part['kicad_assembly_note']
    row['machine_solder'] = 'Wrong:Master'
    with pytest.raises(ValueError):
        reviewed.apply_reviewed_masters({KEY: {'part_number_manufacturer': 'TPS62067DSGR', 'part_number_lcsc': 'C7098'}})
    row['machine_solder'] = 'OOMP_Custom:' + KEY
    with pytest.raises(ValueError):
        reviewed.apply_reviewed_masters({KEY: {'part_number_manufacturer': 'TPS62065DSGR', 'part_number_lcsc': 'C7098'}})
