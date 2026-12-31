"""Conservative marking suggestions. Never infer a production code."""
import json

from kicad_agents.evidence_registry import checksum, read_meta


def cfr25_bands(part):
    """Yageo CFR-25JB-52, V.3 pp. 2–3, 14. Whole ohms from 10 to 10M."""
    value = part["electrical"]["resistance_ohm"]
    if type(value) is not int or not 10 <= value <= 10_000_000:
        raise ValueError("Check CFR-25 resistance")
    exponent = len(str(value)) - 2
    digits, rest = divmod(value, 10**exponent)
    unit, suffix = ((1_000_000, "M") if value >= 1_000_000 else
                    (1000, "K") if value >= 1000 else (1, "R"))
    order = f"CFR-25JB-52-{value // unit}{suffix}"
    if (rest or value % unit or part["manufacturer"] != "YAGEO"
            or part["part_number_manufacturer"] != order
            or part["taxonomy_4"] != f"{value}_ohm"
            or part["electrical"]["tolerance_percent"] != 5
            or part["electrical"]["rated_power_w"] != .25):
        raise ValueError("Check CFR-25 order, power, resistance and tolerance")
    colours = "black brown red orange yellow green blue violet grey white".split()
    return [colours[digits // 10], colours[digits % 10], colours[exponent], "gold"]


CFR25_SHA = "76319a6451937e7734a6833f620890256273d6d5bc18237e5425bb0e07a2a143"
MM3Z_SHA = "1abbbb59811660a6770ce60e2a3c2a791b682cf7b493ce609e2c3f149655c693"


def mm3z_code(part, digest):
    """Exact rows only. The lower dot is separate from the two-character code."""
    if (digest == MM3Z_SHA and part.get("manufacturer") == "onsemi"
            and part.get("taxonomy_2") == "diode" and part.get("taxonomy_3") == "zener"
            and part.get("taxonomy_4") == "sod_323"):
        return {"MM3Z12VT1G": "0N", "MM3Z5V6T1G": "0C", "MM3Z3V3T1G": "05"}.get(
            part.get("part_number_manufacturer"))


def suggestion(part, pdf, root=None, key=None):
    if pdf is None:
        return None
    digest = checksum(pdf)
    code = mm3z_code(part, digest)
    if code:
        return dict(text=code + "\n.", source="onsemi MM3Z2V4T1/D Rev. 15 p. 3", sha256=digest)
    if (digest == CFR25_SHA and part.get("taxonomy_2") == "resistor"
            and part.get("taxonomy_3") == "quarter_watt_through_hole"):
        try:
            bands = cfr25_bands(part)
        except (KeyError, TypeError, ValueError):
            return None
        return dict(text=" / ".join(bands), source="YAGEO CFR-25JB-52 V.3 pp. 2–3, 14", sha256=digest)
    if root is not None and key and (root / "source_file/display_render/recipes.json").is_file():
        # Only repeat literal print from the same order and canonical source.
        recipe = json.loads((root / "source_file/display_render/recipes.json").read_bytes()).get(key, {})
        marking = recipe.get("marking", {})
        evidence = marking.get("evidence", {})
        record = root / "config/zcode_part_details" / key / "working.yaml"
        if (recipe.get("represented_mpn") == part.get("part_number_manufacturer")
                and marking.get("policy") == "verified_literal" and marking.get("text")
                and evidence.get("sha256") == digest and evidence.get("page")
                and evidence.get("source_record") == record.relative_to(root).as_posix()
                and record.is_file() and part.get("manufacturer")
                and read_meta(record).get("manufacturer") == part["manufacturer"]):
            return dict(text=marking["text"], source=evidence["source_record"], page=evidence["page"],
                        rule=evidence.get("rule"), sha256=digest)
    return None
