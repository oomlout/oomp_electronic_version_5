"""Prepare an exact-order working.yaml and review drawing inputs before publication."""
import argparse
from decimal import Decimal
import json
from pathlib import Path
import re
from tempfile import TemporaryDirectory

import yaml

from component_taxonomy import validate_ic_taxonomy
from kicad_agents.evidence_registry import INDEX, ROOT, read_meta
from kicad_agents.marking_rules import suggestion
from zcode_part_details import build_oomp_id, read_definition

TEMPLATES = read_meta(Path(__file__).with_name("component_templates.yaml"))
METRIC = {"0402": "1005", "0603": "1608", "0805": "2012", "1206": "3216"}


def token(value):
    result = re.sub("[^a-z0-9]+", "_", value.lower()).strip("_")
    if not result:
        raise ValueError("Empty taxonomy token")
    return result


def passive(family, value):
    """Keep package strings and fractional ohms intact. Reject ambiguous units."""
    match = re.fullmatch(r"([0-9]+(?:\.[0-9]+)?)\s*([a-zA-ZΩµμ]*)", str(value).strip())
    if not match:
        raise ValueError("Use 4.7k, 0.012 ohm or 100 nF")
    amount, unit = match.groups()
    amount = Decimal(amount)
    if family == "resistor":
        prefix = re.sub(r"(?:[oO]hms?|Ω)$", "", unit)
        factors = {"": 1, "R": 1, "m": Decimal("0.001"), "k": 1000, "K": 1000, "M": 1000000}
        if prefix not in factors:
            raise ValueError("Use m for milli, k for kilo and M for mega")
        ohms = amount * factors[prefix]
        return token(f"{ohms.normalize():f}_ohm"), {"resistance_ohm": int(ohms) if ohms % 1 == 0 else float(ohms)}
    factors = {"pF": 1, "nF": 1000, "uF": 1000000}
    unit = unit.replace("µ", "u").replace("μ", "u")
    if unit not in factors or amount <= 0:
        raise ValueError("Use positive pF, nF or uF")
    pf = amount * factors[unit]
    scale, prefix = ((1000000, "micro") if pf >= 1000000 else
                     (1000, "nano") if pf >= 1000 else (1, "pico"))
    return token(f"{(pf / scale).normalize():f}_{prefix}_farad"), {"capacitance": value, "polarized": False}


def draft(template, manufacturer, mpn, package=None, value=None, function="", subtype="", pin_count=None):
    spec = TEMPLATES[template]
    family = spec["family"]
    packages = spec.get("packages", [])
    package = token(package or (packages[0] if len(packages) == 1 else ""))
    if packages and package not in packages:
        raise ValueError(f"Supported packages for {template} are {packages}")
    part = dict(taxonomy_1="electronic", taxonomy_2=family, taxonomy_3=package)
    cad = dict(symbol=spec.get("symbol", ""), machine_solder="")
    if family == "ic":
        part.update(taxonomy_3=token(function), taxonomy_4=token(subtype), taxonomy_5=package)
        validate_ic_taxonomy(part)
        if not pin_count or not 1 <= pin_count <= 4096:
            raise ValueError("Supply the verified IC pin count including any numbered exposed pad")
        pins = {f"pin_{i}": dict(number=str(i), name="") for i in range(1, pin_count + 1)}
    else:
        pins = {f"pin_{i}": dict(number=str(i), name=name, type="passive")
                for i, name in enumerate(spec["pins"], 1)}
        if template == "zener":
            part.update(taxonomy_3="zener", taxonomy_4=package)
        else:
            part["taxonomy_4"], part["electrical"] = passive(family, value)
            if package in METRIC:
                prefix = "Resistor_SMD:R" if family == "resistor" else "Capacitor_SMD:C"
                cad["machine_solder"] = f"{prefix}_{package}_{METRIC[package]}Metric"
    maker = "ck" if manufacturer.upper() == "C&K" else token(manufacturer)
    part.update(taxonomy_14=maker, taxonomy_15=token(mpn), manufacturer=manufacturer.strip(),
                part_number_manufacturer=mpn.strip(), dimensions_mm={}, pins=pins, kicad=cad,
                drawing_handoff=dict(board_evidence="", assembly="", marking=""))
    return part


def drawing_gaps(part):
    gaps = []
    dims = part.get("dimensions_mm") or {}
    pins = part.get("pins") or {}
    cad = part.get("kicad") or {}
    def has(*names):
        return any(type(dims.get(k)) in (int, float) and dims[k] > 0 for k in names)
    for field in ("length", "width"):
        if not has(field):
            gaps.append("dimensions_mm." + field)
    if part.get("diagram_geometry_unverified"):
        gaps.append("dimensions_mm geometry hold")
    if not has("height", "maximum_height", "body_height", "diameter"):
        gaps.append("profile height or documented maximum")
    board = part.get("pcb_mountable") is not False
    footprint = cad.get("machine_solder") or cad.get("hand_solder") or ""
    if board and not cad.get("symbol"):
        gaps.append("kicad.symbol")
    if board and not footprint:
        gaps.append("kicad.machine_solder")
    if board and not pins:
        gaps.append("numbered pins")
    numbers = set()
    for key, pin in pins.items():
        number = "" if pin.get("number") is None else str(pin["number"]).strip()
        if not str(pin.get("name") or "").strip() or not number or number in numbers:
            gaps.append(key + " number/name")
        numbers.add(number)
    package = part.get("taxonomy_5", "") if part.get("taxonomy_2") == "ic" else part.get("taxonomy_3", "")
    if part.get("taxonomy_2") == "ic":
        count = re.fullmatch(r"(?:soic|sop|tssop|msop|ssop|dip|pdip|lqfp|tqfp)_(\d+)", package)
        if count and (int(count[1]) != len(pins) or numbers != {str(i) for i in range(1, len(pins) + 1)}):
            gaps.append("pin set for " + package)
        if not has("lead_pitch", "pitch", "pin_pitch", "ball_pitch", "terminal_pitch", "contact_pitch"):
            gaps.append("IC contact pitch")
    if board and part.get("taxonomy_2") in ("resistor", "capacitor") and numbers != {"1", "2"}:
        gaps.append("check two-terminal pin set")
    through = any("through_hole" in part.get(f"taxonomy_{i}", "") for i in range(3, 14))
    if board and (through or "_THT:" in footprint or footprint.startswith("Package_DIP:")):
        if len(pins) > 1 and not has("pitch", "pin_pitch", "lead_pitch", "terminal_pitch", "contact_pitch", "lead_circle"):
            gaps.append("mounting pitch")
        if not has("lead_diameter", "pin_diameter", "drill", "hole_diameter", "lead_width", "pin_width",
                   "contact_width", "terminal_width", "post_width", "tail_width", "drill_diameter"):
            gaps.append("lead section or mounting drill")
    return gaps


def review(root, part, path=None):
    # The shared ID builder fills absent levels with empty strings in place.
    part = {"taxonomy_1": "electronic", **part}
    key = build_oomp_id(part.copy())
    errors = []
    if not re.fullmatch(r"electronic_[a-z0-9_]+", key):
        raise ValueError("Invalid electronic taxonomy")
    if path and path.name == "working.yaml" and path.parent.name.startswith("electronic_") and path.parent.name != key:
        errors.append("Expected folder " + key)
    with TemporaryDirectory() as temp:
        target = Path(temp) / key / "working.yaml"
        target.parent.mkdir()
        target.write_text(yaml.safe_dump(part), encoding="utf8")
        try:
            read_definition(path if path and path.parent.name == key else target)
        except ValueError as exc:
            errors.append(str(exc))
    maker = part.get("manufacturer", "")
    order = part.get("part_number_manufacturer", "")
    if not maker or not order:
        errors.append("Supply manufacturer and exact MPN for ranked orders")
    elif part.get("taxonomy_14") or part.get("taxonomy_15"):
        for field, expected in (("taxonomy_14", "ck" if maker.upper() == "C&K" else token(maker)),
                                ("taxonomy_15", token(order))):
            if part.get(field) != expected:
                errors.append(f"Check {field} against suggested {expected}")
    electrical = part.get("electrical", {})
    family = part["taxonomy_2"]
    if family in ("resistor", "capacitor"):
        value = (electrical.get("resistance_ohm", electrical.get("resistance")) if family == "resistor"
                 else electrical.get("capacitance"))
        if value is not None:
            try:
                expected, _ = passive(family, value)
                if expected != part.get("taxonomy_4"):
                    errors.append("Check taxonomy_4 against suggested " + expected)
            except ValueError:
                errors.append("Check value units manually")
    pdf = next((path.with_name(name) for name in ("datsheet.pdf", "datasheet.pdf")
                if path and path.with_name(name).is_file()), None)
    cache = root / INDEX
    known = json.loads(cache.read_bytes())["catalogue"] if cache.exists() else {}
    matches = [k for k, item in known.items() if order and item["part_number_manufacturer"].casefold() == order.casefold()]
    generic = build_oomp_id({k: v for k, v in part.items() if k not in ("taxonomy_14", "taxonomy_15")})
    existing = [k for k in dict.fromkeys([key, generic]) if any(
        (root / base / k).is_dir() for base in ("config/zcode_part_details", "parts_source", "parts"))]
    return dict(suggested_id=key, existing_ids=existing, same_order=matches, registry_available=cache.exists(),
                definition_review=errors, drawing_gaps=drawing_gaps(part),
                local_pdf=str(pdf) if pdf else None,
                marking_for_review=suggestion(part, pdf, root, key) if not errors else None)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    commands.add_parser("templates")
    check = commands.add_parser("check")
    check.add_argument("path", type=Path)
    create = commands.add_parser("draft")
    create.add_argument("template", choices=TEMPLATES)
    for name in ("manufacturer", "mpn", "package", "function", "subtype", "value"):
        create.add_argument("--" + name, required=name in ("manufacturer", "mpn"), default="")
    create.add_argument("--pin-count", type=int)
    create.add_argument("--out", type=Path)
    args = vars(parser.parse_args())
    action = args.pop("action")
    try:
        if action == "templates":
            result = TEMPLATES
        elif action == "check":
            result = review(ROOT, read_meta(args["path"]), args["path"])
        else:
            out = args.pop("out")
            part = draft(**args)
            result = review(ROOT, part)
            result["template"] = TEMPLATES[args["template"]]
            content = yaml.safe_dump(part, sort_keys=False, allow_unicode=True)
            if out:
                if not out.resolve().is_relative_to((ROOT / "tmp").resolve()):
                    raise ValueError("Write review drafts under tmp/ only")
                out.parent.mkdir(parents=True, exist_ok=True)
                with out.open("x", encoding="utf8") as stream:
                    stream.write(content)
                result["draft_file"] = str(out)
            else:
                result["draft"] = part
        print(json.dumps(result, indent=2, ensure_ascii=False))
        if action == "check" and (result["definition_review"] or result["drawing_gaps"]):
            raise SystemExit(1)
    except (OSError, ValueError, KeyError, AttributeError, TypeError, yaml.YAMLError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
