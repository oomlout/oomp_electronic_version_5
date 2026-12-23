"""Conservative normalization of passive values. Unknown units never match a filter."""

import re
from decimal import Decimal

UNITS = {"resistance": "ohm", "capacitance": "F", "voltage": "V", "tolerance": "%"}
SCALE = {"p": -12, "n": -9, "u": -6, "m": -3, "": 0, "R": 0,
         "k": 3, "K": 3, "M": 6, "G": 9}
RATING_KEYS = {
    "resistance": ("resistance", "resistance_ohm"),
    "capacitance": ("capacitance", "capacitance_f"),
    "voltage": ("rated_voltage", "voltage_rating", "voltage_-_rated", "voltage-rated",
                "voltage-supply(max)", "voltage", "voltage_v"),
    "tolerance": ("tolerance", "tolerance_percent"),
}


def value(text, kind):
    """Plain numbers use the base unit. SI prefixes are case sensitive."""
    s = str(text).strip().replace("μ", "u").replace("µ", "u").replace("Ω", "Ω")
    if kind == "tolerance":
        s = re.sub(r"^(?:±|\+/-)\s*", "", s)
    if kind == "resistance":
        s = re.sub(r"(?i)(?:ohms?|Ω)$", "", s).strip()
        embedded = re.fullmatch(r"(\d*)([RkKMm])(\d+)", s)
        if embedded:
            a, prefix, b = embedded.groups()
            s = f"{a or '0'}.{b}{prefix}"
    else:
        unit = UNITS[kind]
        if s.lower().endswith(unit.lower()):
            s = s[:-1].strip()
        elif not re.fullmatch(r"(?:\d+(?:\.\d+)?|\.\d+)(?:[eE][+-]?\d{1,2})?", s):
            raise ValueError(f"Expected {kind} in {unit}")
    match = re.fullmatch(r"((?:\d+(?:\.\d+)?|\.\d+)(?:[eE][+-]?\d{1,2})?)\s*([pnumRkKMG]?)", s)
    if not match or (kind == "tolerance" and match[2]) or (match[2] == "R" and kind != "resistance"):
        raise ValueError(f"Invalid {kind} value")
    amount = Decimal(match[1]).scaleb(SCALE[match[2]])
    if amount > Decimal("1e30") or (amount and amount < Decimal("1e-30")):
        raise ValueError(f"Out of range for {kind}")
    return amount


def bounds(text, kind):
    parts = text.split("..")
    if len(parts) == 1:
        low = high = value(text, kind)
    elif len(parts) == 2 and any(p.strip() for p in parts):
        low = value(parts[0], kind) if parts[0].strip() else Decimal(0)
        high = value(parts[1], kind) if parts[1].strip() else Decimal("Infinity")
    else:
        raise ValueError(f"Invalid {kind} range")
    if low > high:
        raise ValueError(f"Reversed {kind} range")
    return low, high


def package_key(text):
    return re.sub(r"[\s_-]+", "", str(text)).casefold()


def parameters(raw, taxonomy):
    selection = raw.get("jlcpcb_selection")
    ratings = selection.get("ratings") if isinstance(selection, dict) else None
    fields = {str(k).lower().replace(" ", "_"): v for k, v in ratings.items()} if isinstance(ratings, dict) else {}
    result = {}

    def record(kind, text):
        try:
            amount = float(value(text, kind))
        except ValueError:
            return
        # Any disagreement between parseable sources makes this field unknown.
        result[kind] = amount if result.get(kind, amount) == amount else None

    for kind, keys in RATING_KEYS.items():
        for source in (raw, fields):
            for key in keys:
                if key in source:
                    record(kind, source[key])
    # Generated taxonomy encodes the decimal point as an underscore.
    units = {"ohm": ("resistance", ""), "volt": ("voltage", ""), "percent": ("tolerance", ""),
             "micro_farad": ("capacitance", "uF"), "nano_farad": ("capacitance", "nF"),
             "pico_farad": ("capacitance", "pF"), "milli_farad": ("capacitance", "mF")}
    for token in taxonomy:
        m = re.fullmatch(r"(\d+(?:_\d+)?)_(.+)", str(token))
        if m and m[2] in units:
            kind, suffix = units[m[2]]
            record(kind, m[1].replace("_", ".") + suffix)
    package = raw.get("package") or raw.get("package_name_manufacturer")
    if package:
        result["package"] = str(package)
    if len(taxonomy) >= 3 and taxonomy[1] in ("resistor", "resistor_array", "capacitor", "led", "inductor"):
        result["package"] = str(taxonomy[2])
    elif len(taxonomy) >= 5 and taxonomy[1] == "ic":
        result.setdefault("package", str(taxonomy[4]))
    return result
