"""Series tables, variant boundaries and conflicting source measurements."""
from pathlib import Path

import pytest
import yaml

from helper.dimension.profiles import resolve, chips

ROOT = Path(__file__).resolve().parents[1]
FH = "FH (Guangdong Fenghua Advanced Tech)"
SEM = "Samsung Electro-Mechanics"


def part(case, order, **data):
    return dict(taxonomy_2="capacitor", taxonomy_3=case, part_number_manufacturer=order,
                manufacturer=SEM if order.startswith("CL") else FH, dimensions_mm=data)


@pytest.mark.parametrize("case,order,height,tolerance,end", [
    ("0402", "0402CG101J500NT", .5, .05, .25),
    ("0603", "0603B334K250NT", .8, .10, .35),
    ("0805", "0805CG121J500NT", .8, .20, .5),
    ("1206", "1206B103K500NT", .8, .20, .6),
    ("1206", "1206B474K500NT", 1.25, .25, .6),
    ("1206", "1206B475K500NT", 1.6, .30, .6),
    ("1210", "1210B225K500NT", 1.6, .30, .6),
    ("0402", "CL05B103KB5NNNC", .50, .05, .25),
    ("0402", "CL05A106MQ5NUNC", .50, .20, .25),
    ("0603", "CL10B103KB8NNNC", .80, .10, .30),
    ("0603", "CL10A105KO8NNNC", .80, .10, .30),
    ("0805", "CL21B104KBCNNNC", .85, .10, .50),
    ("0805", "CL21B104KCFNNNE", 1.25, .10, .50),
    ("0805", "CL21A106KOQNNNE", 1.25, .15, .50),
    ("0805", "CL21A106KAYNNNE", 1.25, .20, .50),
    ("1206", "CL31B104KBCNNNC", .85, .15, .50),
    ("1206", "CL31B104KCFNNNE", 1.25, .15, .50),
    ("1206", "CL31A106KBHNNNE", 1.60, .20, .50),
    ("1210", "CL32A226KOJNNNE", 2.50, .20, .60),
])
def test_mechanical_table(case, order, height, tolerance, end):
    item = part(case, order)
    p = resolve(item)
    assert p == resolve(item)
    rule = p.sources["series"]
    assert not rule.get("marking")
    assert p.height == height
    assert dict(p.rows)["Thickness"] == f"{height:.2f} ±{tolerance:.2f}"
    assert p.span[1] == end
    assert sum(f[0] == "plan" and f[2] == "metal" for f in p.features) == 2
    assert (ROOT/rule["source"].split()[0]).is_file()
    assert resolve(dict(item, diagram_geometry_unverified=True)) is None
    for rejected in (dict(item, manufacturer="other"), dict(item, taxonomy_3="1812"),
                     dict(item, part_number_manufacturer=order+"X")):
        assert chips.series(rejected) is None
    with pytest.raises(ValueError, match="height"):
        resolve(part(case, order, height=height + .01))


@pytest.mark.parametrize("case,order", [
    ("0402", "0402CG0R8C500NT"),  # no 0.8 pF row
    ("0402", "0402CG9R1C500NT"),  # no 9.1 pF row
    ("0402", "0402B821K500NT"),
    ("0805", "0805CG2R0C500NT"),
    ("1206", "1206CG820J500NT"),
    ("0603", "0603F334M250NT"),   # unknown dielectric in this revision
    ("0603", "0603B334K500NT"),   # reviewed only at 25 V
    ("1206", "1206B102K102NT"),   # high voltage
    ("1206", "1206B225K500NT"),   # ambiguous FB*/FC
    ("0402", "CL05B104KO5NNNC"),  # conflicting source height
    ("0402", "CL05B104KB54PNC"),  # different terminations
    ("0603", "CL10A106MA8NRNC"),  # size-control code R
    ("0805", "CL21C101JBANNNC"),  # thickness A absent in standard table
])
def test_unauthorised_extensions(case, order):
    assert chips.series(part(case, order)) is None


def test_asymmetric_bw_and_cache_sources():
    p = resolve(part("0805", "CL21B104KBCNNNC"))
    assert dict(p.rows)["End band"] == "0.20–0.70"
    reviewed = yaml.safe_load((ROOT/chips.MLCC).read_bytes())
    assert all(rule in chips.rules() for rule in reviewed)
    assert all(rule["family"] == "capacitor" for rule in reviewed)
