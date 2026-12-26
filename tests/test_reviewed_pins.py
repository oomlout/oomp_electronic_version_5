"""Compare the published pins with both KiCad solder variants."""
import json
from pathlib import Path

import pytest
import yaml

from kicad_agents.kicad_sexpr import child, children, parse, value
from working_oomp_populate_reviewed import HEADER_COUNTS, LED_IDS, apply_reviews

ROOT = Path(__file__).resolve().parents[1]


def definition(directory, key):
    return yaml.load((ROOT / directory / key / "working.yaml").read_bytes(),
                     Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader))


def test_scope():
    assert len(HEADER_COUNTS) == 40
    assert len(LED_IDS) == 144
    others = {"electronic_led_0603_rgb": {}, "electronic_led_1206_uv": {},
              "electronic_connector_header_2_54_mm_pitch_through_hole_6_pin_right_angle": {}}
    apply_reviews(others)
    assert not any(others.values())


@pytest.mark.parametrize("key", sorted(set(HEADER_COUNTS) | LED_IDS))
def test_reviewed_pins(key):
    parts = {key: {}}
    apply_reviews(parts)
    pins = parts[key]["pins"]
    expected = list(pins.values())
    assert definition("parts_source", key)["pins"] == pins
    published = definition("parts", key)
    assert published["pins"] == pins
    assert published["part_page"]["pins"] == expected
    root = ROOT / "parts" / key
    readme = (root / "README.md").read_text(encoding="utf-8")
    assert parts[key]["pin_note"] in readme
    directory = root / "data/kicad"
    symbol = child(parse((directory / f"{key}.kicad_sym").read_text(encoding="utf-8")), "symbol")
    actual = [(value(pin, "number"), value(pin, "name"), str(pin[1]))
              for unit in children(symbol, "symbol") for pin in children(unit, "pin")]
    assert sorted(actual) == sorted((pin["number"], pin["name"], pin["type"]) for pin in expected)
    for number, pin in enumerate(expected, 1):
        name = ("K", "A")[number - 1] if key in LED_IDS else f"Pin_{number}"
        assert pin == {"number": str(number), "name": name, "type": "passive"}
        assert f"| {number} | {name} | passive |" in readme
    variants = {"machine_solder", "hand_solder"}
    assets = json.loads((directory / "manifest.json").read_bytes())["assets"]
    assert variants <= {asset["kind"] for asset in assets}
    for asset in assets:
        if asset["kind"] not in variants:
            continue
        footprint = parse((directory / asset["file"]).read_text(encoding="utf-8"))
        pads = []
        for pad in children(footprint, "pad"):
            if not pad[1]:
                # The 0201 hand-solder footprint has separate stencil apertures.
                assert list(child(pad, "layers")[1:]) == ["F.Paste"]
            else:
                pads.append(pad)
        assert sorted(int(pad[1]) for pad in pads) == list(range(1, len(pins) + 1))
        for pad in pads:
            number = int(pad[1])
            x, y = map(float, child(pad, "at")[1:3])
            if key in LED_IDS and "_mm" in key:
                assert (x, y) == pytest.approx(((number - 1) * 2.54, 0))
                assert pad[3] == ("rect" if number == 1 else "circle")
            elif key in LED_IDS:
                assert y == 0
                assert x < 0 if number == 1 else x > 0
            else:
                assert (x, y) == pytest.approx((0, (number - 1) * 2.54))
                assert pad[3] == ("rect" if number == 1 else "circle")
