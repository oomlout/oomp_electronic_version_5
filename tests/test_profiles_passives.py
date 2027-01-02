"""Bounded checks against approved source records, with negative fixtures."""
from copy import deepcopy
import pytest

from helper.dimension import profiles
from helper.dimension.profiles import chips
from tools.review_dimension_samples import allowlist, inspect


def sample(tag):
    return inspect(tag, allowlist()[tag])[:2]


@pytest.mark.parametrize("tag,mark,w,h,top,bottom", [
    ("01a", "01C", .80, .45, .30, .30),
    ("01b", "0", .80, .45, .30, .30),
    ("01c", "012", .80, .45, .25, .35),
    ("01d", "50", .76, .35, None, .38),
    ("01e", None, .8128, .8382, .3048, .381),
    ("02a", None, .80, .80, None, None),
])
def test_pilot_limits_and_surfaces(tag, mark, w, h, top, bottom):
    part, p = sample(tag)
    rule = p.sources["series"]
    assert rule.get("marking") == mark
    assert bool(rule.get("overbar")) == (tag == "01d")
    assert (p.width, p.height) == (w, h)
    assert (p.span[1] if p.span else None) == top
    assert rule["measurements"].get("bottom_end", {}).get("nom") == bottom
    if tag == "01e":
        assert p.labels["height"] == "0.8382 MAX"
        assert "0.064" in p.note and "0.032" in p.note
    if tag == "02a":
        assert not any(item[2] == "coating" for item in p.features)
        assert any(item[2] == "hidden" for item in p.features)
    assert profiles.resolve(part) == p


@pytest.mark.parametrize("tag", "02b 03a 03b 04a 04b 05a 05b 10a 10b 14a 14b 15a 15b".split())
def test_verified_handoff_gate(tag):
    part, p = sample(tag)
    assert p.reference and p.validate()
    assert profiles.resolve(dict(part, manufacturer="unreviewed")) is None
    assert profiles.resolve(dict(part, part_number_manufacturer=part["part_number_manufacturer"]+"X")) is None
    if "series" not in p.sources:
        assert not profiles.resolve(dict(part, drawing_handoff=None))
        with pytest.raises(ValueError):
            profiles.resolve(dict(part, dimensions_mm={"width": 0.01}))


def test_unknowns_remain_unknown():
    part, p = sample("01a")
    rule = deepcopy(p.sources["series"])
    for name in ("height", "top_end", "bottom_end"):
        del rule["measurements"][name]
    rule.pop("marking")
    result = chips.build_chip(part, {}, rule).validate()
    assert not result.height and not result.span
    assert not any(f[0] == "side" or f[2] == "metal" for f in result.features)
    assert len(result.rows) == 2


def test_order_exclusions_and_precedence(monkeypatch):
    part, p = sample("01b")
    for key, value in [("manufacturer", "YAGEO"), ("taxonomy_3", "0805"),
                       ("part_number_manufacturer", "0603WAF0000T5E-ALT")]:
        assert chips.series(dict(part, **{key:value})) is None
    exact = p.sources["series"]
    broad = dict(exact, order="0603WAF.*")
    monkeypatch.setattr(chips, "rules", lambda: [broad, exact])
    assert chips.series(part) == exact
    with pytest.raises(ValueError, match="exact order"):
        chips.build_chip(part, {}, broad)
    for duplicate in (broad, exact):
        monkeypatch.setattr(chips, "rules", lambda: [duplicate, duplicate])
        with pytest.raises(ValueError, match="Ambiguous"):
            profiles.resolve(part)


@pytest.mark.parametrize("bad", [{"min": 1, "max": .1}, {"nom": .2, "max": .1},
                                 {"nom": float("inf")}, {"nom": True}, {}, {"max": 0}])
def test_bad_limits(bad):
    with pytest.raises(ValueError):
        chips.limits(bad)


def test_conflicting_evidence():
    part, p = sample("02a")
    for key, value in [("length", 16), ("terminal_length", .7), ("maximum_height", 8)]:
        with pytest.raises(ValueError, match="Conflicting"):
            profiles.resolve(dict(part, dimensions_mm={key:value}))
    rule = deepcopy(p.sources["series"])
    rule["measurements"]["end_length"] = {"nom": .81}
    with pytest.raises(ValueError, match="intersect"):
        chips.build_chip(part, {}, rule)
