"""Route by catalogue taxonomy, then require profile-specific evidence."""
from importlib import import_module
from .model import positive


def family(part):
    f, s, t, u = (str(part.get(f"taxonomy_{i}") or "") for i in range(2, 6))
    if f == "resistor":
        return 1 if s.isdigit() else 5
    if f == "capacitor":
        if s.isdigit():
            return 2
        return 10 if "_avx_" in s or "_kemet_" in s else 15
    if f == "ferrite_bead" or (f == "inductor" and s in {"0402","0603","0805","1008","1206","1210"}):
        return 3
    if f in ("capacitor_array", "resistor_array"):
        return 4
    if f == "connector":
        if u in ("housing", "crimp"):
            return 19
        if s in ("header", "header_long", "header_oobb"):
            return 6
        if s.startswith("jst_"):
            return 8
        return 9 if s == "terminal_block" else 21
    if f in ("transistor", "ic", "diode"):
        package = u if f == "ic" or t == "dual_common_cathode" else t if f == "diode" else s
        pre = package.split("_")[0]
        if pre in "soic tssop so sop ssop msop vssop htssop hvssop tsop esop hsop fsop powerso tmsop".split():
            return 7
        if pre in ("sot", "tsot", "sc", "smini"):
            return 11
        if pre in ("dip", "pdip", "smdip", "hvmdip"):
            return 13
        if pre == "to":
            return 16
        if "qfp" in pre and not pre.endswith("n"):
            return 17
        if any(k in pre for k in ("qfn", "dfn", "lga", "bga", "son", "csp", "lfcsp", "qfpn")):
            return 18
        return 12 if f == "diode" else 24
    if f == "led":
        return 14
    if f in ("crystal", "oscillator"):
        return 20
    if f in ("switch", "potentiometer", "relay"):
        return 22
    if f in ("display", "sensor", "camera", "module", "antenna"):
        return 23
    if f in ("inductor", "transformer", "fuse", "ntc_thermistor"):
        return 25
    return 26


def module_name(group):
    if group in (1, 2, 3, 4, 5, 10, 14, 15):
        return "passives"
    if group in (7, 11, 12, 13, 16, 17, 18, 24):
        return "semis"
    if group in (6, 8, 9, 19, 21):
        return "connectors"
    return "instruments"


def is_default(part):
    d = part.get("dimensions_mm")
    return d == {"length": 10, "width": 5} or (
        part.get("taxonomy_2") == "display" and d == {"length": 80, "width": 36})


def match(part):
    """Return a supported profile, with no implicit envelope fallback."""
    if part.get("diagram_geometry_unverified") or not part.get("taxonomy_2"):
        return None
    group = family(part)
    module = import_module("." + module_name(group), __name__)
    raw = part.get("dimensions_mm") or {}
    if not isinstance(raw, dict):
        raise ValueError("Expected a dimensions_mm mapping")
    for key in ("length", "width", "height", "terminal_length", "termination_length"):
        if key in raw and raw[key] is not None and not positive(raw[key]):
            raise ValueError(f"Invalid dimension {key}")
    d = {} if is_default(part) else {k:v for k,v in raw.items() if positive(v)}
    profile = module.build(group, part, d)
    if not profile and not {"length", "width"} <= d.keys():
        from . import alternates
        profile = alternates.build(group, part, d)
    if profile:
        profile.sources.setdefault("family", group)
        if not profile.reference:
            raise ValueError("Missing dimension reference")
        return profile.validate()


# Observed contradictions, including excluded orders outside the approved tables.
# Do not let ordinary envelope generation bypass these unresolved checks.
CONFLICTS = {
    ("Nexperia", "74VHCT125PW,118"): ("maximum_height", 1.1, "PW sheet gives 1.20 MAX"),
    ("Texas Instruments", "TLVH431AQDBZR"): ("height", 1.2, "DBZ0003A gives 1.12 MAX"),
    ("Samsung Electro-Mechanics", "CL05B104KO5NNNC"): ("height", .55, "Check nominal 0.50 vs upper limit"),
    ("JST", "SM06B-GHS-TB(LF)(SN)"): ("width", 4.95, "GH p. 2 gives 4.05 + 0.80"),
}


def resolve(part):
    """Distinguish an unsupported type from a known order failing its checks."""
    p = match(part)
    if p or part.get("diagram_geometry_unverified") or is_default(part) or not part.get("taxonomy_2"):
        return p
    maker, order = part.get("manufacturer"), part.get("part_number_manufacturer")
    d = part.get("dimensions_mm") or {}
    if (maker, order) in CONFLICTS:
        key, value, detail = CONFLICTS[maker, order]
        if d.get(key) == value:
            raise ValueError(f"{order} conflicting {key}. {detail}")
    if maker == "JST" and order in ("BM04B-SRSS-TB", "SM04B-SRSS-TB") and part.get("taxonomy_7") == "black":
        raise ValueError("JST SH p. 3 covers natural ivory. Confirm black variant")
    if not d:
        return
    group = family(part)
    if module_name(group) == "semis":
        from .semis import ORDERS
        spec = ORDERS.get(order)
        if spec and maker == spec.maker:
            raise ValueError(f"{order} disagrees with reviewed package, pin count or mechanical data")
    if (maker, order) in (("Same Sky", "PJ-102A"), ("Molex", "200528-0150")):
        raise ValueError(f"{order} incompatible mounting variant or body measurements")
