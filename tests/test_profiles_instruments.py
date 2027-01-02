"""Instrument profiles use explicit source measurements, independent of artwork."""
from copy import deepcopy

import pytest

from helper.dimension.profiles import instruments, resolve


def fixture(order):
    (key, (_, dimensions)), = [(k, v) for k, v in instruments._RULES.items() if k[2] == order]
    return dict(manufacturer=key[1], part_number_manufacturer=order, taxonomy_2=key[3],
                taxonomy_3=key[4], dimensions_mm=dimensions.copy())


@pytest.mark.parametrize("key", list(instruments._RULES))
def test_scope_against_missing_fields_and_changes(key):
    part = fixture(key[2])
    before = deepcopy(part)
    p = resolve(part)
    assert p.sources["family"] == key[0]
    assert p == resolve(part) and part == before
    assert p.reference and len(p.reference) <= 50 and len(p.note) <= 60
    assert len(p.title) <= 33 and 0 < len(p.rows) <= 5
    assert resolve(dict(part, diagram_geometry_unverified=True)) is None
    assert resolve(dict(part, manufacturer="other")) is None
    assert resolve(dict(part, part_number_manufacturer=key[2] + "-other")) is None
    assert resolve(dict(part, dimensions_mm={"length": 10, "width": 5})) is None
    fields = part["dimensions_mm"]
    field = next(iter(fields))
    fields[field] += .01
    with pytest.raises(ValueError, match=field):
        resolve(part)
    fields.pop(field)
    assert resolve(part) is None


def profile(order, **extra):
    part = fixture(order)
    part["dimensions_mm"].update(extra)
    return resolve(part)


def test_crystals_distinguish_pads_from_wires():
    smd = profile("CSTCE12M0G52-R0")
    assert "Underside" in smd.plan
    pads = [(x, y, w, h) for face, shape, style, x, y, w, h in smd.features
            if face == "plan" and style == "metal"]
    assert [x + w/2 for x, _, w, _ in pads] == pytest.approx([.4, 1.6, 2.8])
    can = profile("AB26T-32.768KHZ", length=2.80, width=9.93, height=4.2, formed_pitch=2.54)
    assert can.length == can.width == 2.10
    assert can.labels["height"] == "6.2 MAX + 6 MIN"
    assert can.span[2] == "0.80"


def test_control_actuators():
    d = profile("PEC11R-4215F-S0024", height=25.2)
    assert d.height == 21.5 and d.span[2] == "Ø6.00"
    assert ("side", "line", "body", 7.75, 0, 7.75, 7) in d.features
    w = profile("5001", height=9.5)
    assert w.height == 6
    assert [f[-1]*2 for f in w.features if f[1] == "circle"] == [34.4, 32, 22.9, 8.1]


def test_board_and_matrix():
    w = profile("SC0918", width=52.3, height=3.7)
    assert (w.length, w.width, w.height) == (21, 51, 1)
    assert [(f[3], f[4]) for f in w.features if f[1] == "circle" and f[5] == 1.05] == [
        (4.8, 2), (4.8, 49), (16.2, 2), (16.2, 49)]
    assert ("plan", "rect", "hidden", 3.5, 42, 14, 9) in w.features
    assert sum(f[1] == "circle" and f[5] == .5 for f in w.features) == 40
    display = profile("BL-M15B883UHR-11", drill=.8)
    assert sum(f[1] == "circle" and f[5] == 1.85 for f in display.features) == 64
    assert sum(f[0] == "side" and f[2] == "metal" for f in display.features) == 8


def test_fuse_and_shielded_choke():
    fuse = profile("RXEF025", height=20.3, lead_pitch=5.08)
    assert fuse.height == 12.7
    assert dict(fuse.rows)["Pitch C"] == "4.30–5.80" and fuse.span is None
    choke = profile("VLS5045EX-1R0N")
    assert choke.span == (1.30, 3.70, "2.40 REF")
    assert choke.labels["height"] == "4.50 MAX"


def test_buzzer_and_pilot():
    buzzer = profile("CEM-1203(42)")
    assert buzzer.height == 14 and ("plan", "circle", "body", 6, 6, 1.15) in buzzer.features
    boss = profile("9774015151R", hole_diameter=3.7, land_diameter=6)
    assert boss.length == 5.1 and boss.span[2] == "Ø3.50"
    assert dict(boss.rows)["Thread"] == "M2.5"
