"""Verify drawing view, contact geometry and isolated native KiCad export."""
import shutil

import pytest

from kicad_agents import cad_custom as custom, kicad_sexpr as sx
from kicad_agents.kicad_cli import find_kicad_cli


@pytest.fixture
def draft():
    return custom.recipe('draft_example', custom.ROOT / 'kicad_agents/examples/cad_draft.yaml')


def test_oval_anchor_and_dot_transform_once(draft):
    fp = sx.parse(sx.document(custom.footprint(draft)))
    pads = sx.children(fp, 'pad')
    assert [p[1] for p in pads] == ['1', '2', '3', '4', '', '']
    assert all(p[3] == 'oval' for p in pads[:4])
    assert list(map(float, sx.child(pads[0], 'at')[1:])) == [-2.25, -1]
    assert all(sx.child(p, 'layers')[1:] == ['F.Cu', 'F.Mask', 'F.Paste'] for p in pads)
    dot = sx.child(fp, 'fp_circle')
    assert list(map(float, sx.child(dot, 'center')[1:])) == [-3.3, -2.2]
    assert sx.value(dot, 'layer') == 'F.SilkS'
    court = sx.children(fp, 'fp_rect')[-1]
    assert list(map(float, sx.child(court, 'start')[1:])) == [-3.775, -3.65]
    assert list(map(float, sx.child(court, 'end')[1:])) == [3.75, 3.65]


def test_sixteen_contacts_plus_two_mechanical_lands(draft):
    # Exercise the BM16B pad count and JST SH top-entry layout separately from approval.
    data = draft['footprint']
    data.update(view='top', body=[0, 1.65, 18, 2.9],
                pads=[[i + 1, i - 7.5, 3.425, .6, 1.55] for i in range(16)],
                anchors=[[-8.8, .9, 1.2, 1.8], [8.8, .9, 1.2, 1.8]],
                pin_one={'layer': 'F.Fab', 'dot': [-7.5, 2, .4]})
    fp = custom.footprint(draft)
    pads = sx.children(fp, 'pad')
    assert [p[1] for p in pads] == [str(i) for i in range(1, 17)] + ['', '']
    assert all(p[2:4] == ['smd', 'rect'] for p in pads[-2:])
    assert sx.value(sx.child(fp, 'fp_circle'), 'layer') == 'F.Fab'
    data.update(view='bottom')
    assert sx.value(sx.children(custom.footprint(draft), 'pad')[-1], 'at') == '-8.8'


def test_roundrect_and_mask_margin(draft):
    data = draft['footprint']
    data.update(pads=[[1, 2.25, -1, 2.5, 1], [2, 2.25, 1, 2.5, 1],
                      [3, -2.25, 1, 2.5, 1], [4, -2.25, -1, 2.5, 1]],
                smd_corner_radius=.05, smd_mask_margin=.05)
    pads = sx.children(custom.footprint(draft), 'pad')[:4]
    assert all(p[3] == 'roundrect' and float(sx.value(p, 'roundrect_rratio')) == .05
               and float(sx.value(p, 'solder_mask_margin')) == .05 for p in pads)
    data['smd_corner_radius'] = .6
    with pytest.raises(ValueError, match='Corner radius'):
        custom.footprint(draft)
    data['smd_corner_radius'] = .05
    data['smd_mask_margin'] = -.01
    with pytest.raises(ValueError, match='Mask margin'):
        custom.footprint(draft)


@pytest.mark.parametrize('layer, dot', [
    ('F.Cu', [2, -1, .4]), ('F.Fab', [4, -1, .4]), ('F.Fab', [-2, -1, .4]),
    ('F.SilkS', [3.3, -1.65, .4]), ('F.SilkS', [3.3, 0, .4]),
    ('F.SilkS', [2.25, -1, .5]), ('F.Fab', [2, -1, 0])])
def test_mark_rejects_wrong_pin_or_geometry(draft, layer, dot):
    draft['footprint']['pin_one'] = dict(layer=layer, dot=dot)
    with pytest.raises(ValueError):
        custom.footprint(draft)


@pytest.mark.parametrize('row', [['', 2, -1, 2, 1], [1, 2, -1, 1, 1, 'oval'],
                                [1, 2, -1, 2, 1, 'round'], [1, 2, -1, 2, 1, .5]])
def test_strict_electrical_rows(draft, row):
    draft['footprint']['pads'][0] = row
    with pytest.raises(ValueError):
        custom.footprint(draft)


@pytest.mark.parametrize('anchor', [[0, 2.5, 1.2, 1.8], [2.25, -1, 1, 1], [1, 2, 3], [0, 0, 0, 1]])
def test_anchor_bounds_and_overlap(draft, anchor):
    draft['footprint']['anchors'][0] = anchor
    with pytest.raises(ValueError):
        custom.footprint(draft)


def test_preview_validates_pin_set(draft, monkeypatch, tmp_path):
    monkeypatch.setattr(custom, 'ROOT', tmp_path)
    draft['symbol']['left'].pop()
    with pytest.raises(ValueError, match='Unmatched numbers'):
        custom.preview(draft)
    assert not list(tmp_path.iterdir())


@pytest.mark.skipif(not shutil.which(find_kicad_cli()), reason='Native KiCad unavailable')
def test_isolated_preview(draft, monkeypatch, tmp_path):
    monkeypatch.setattr(custom, 'ROOT', tmp_path)
    path = custom.preview(draft)
    assert path.is_relative_to(tmp_path / 'tmp')
    svg = path.read_bytes()
    assert b'<svg' in svg
    assert custom.preview(draft).read_bytes() == svg
    assert not (tmp_path / 'source_file').exists()
