"""Evidence lookup for end-metallised chips. All values in mm."""
from functools import lru_cache
from pathlib import Path
from math import isclose
import re
import yaml

from .model import Profile, fmt, positive

SOURCE = "config/drawing_chip_series.yaml"
MLCC = "config/drawing_mlcc_series.yaml"


@lru_cache(maxsize=1)
def rules():
    root = Path(__file__).resolve().parents[3]
    return [rule for name in (SOURCE, MLCC) for rule in yaml.safe_load((root/name).read_bytes())]


def series(part):
    order = part.get("part_number_manufacturer")
    matches = []
    if not order:
        return
    for rule in rules():
        makers = rule["manufacturer"]
        if isinstance(makers, str):
            makers = [makers]
        if (part.get("manufacturer") in makers and part.get("taxonomy_2") == rule["family"]
                and part.get("taxonomy_3") == rule["case"] and re.fullmatch(rule["order"], str(order))):
            if rule["order"] == order:
                matches.insert(0, rule)
            else:
                matches.append(rule)
    if matches:
        if len(matches) > 1 and (matches[0]["order"] != order or matches[1]["order"] == order):
            raise ValueError("Ambiguous chip series")
        return matches[0]


def limits(field):
    """A pair of limits does not imply a nominal midpoint."""
    lo, n, hi = (field.get(k) for k in ("min", "nom", "max"))
    if not positive(*(v for v in (lo, n, hi) if v is not None)) or not (n or hi):
        raise ValueError("Invalid dimension limits")
    if not (lo or 0) <= (n or hi) <= (hi or n):
        raise ValueError("Reversed dimension limits")
    if lo and hi:
        if n and isclose(hi-n, n-lo):
            return fmt(n) + " ±" + fmt(round(hi-n, 8))
        return fmt(lo) + "–" + fmt(hi)
    return fmt(n) if n else fmt(hi) + " MAX"


def build_chip(part, d, rule):
    m = {k: v if isinstance(v, dict) else {"nom": v} for k, v in rule["measurements"].items()}
    values = {k:limits(v) for k,v in m.items()}
    if "end_length" in m:
        for key in ("terminal_length", "termination_length"):
            if key in d:
                end = m["end_length"]
                if not end.get("min",end.get("nom",0)) <= d[key] <= end.get("max",end.get("nom",0)):
                    raise ValueError(f"Conflicting {key} in chip series")
    for k, v in m.items():
        for prefix, field in (("", "nom"), ("maximum_", "max"), ("minimum_", "min")):
            if field in v and prefix+k in d and not isclose(d[prefix+k], v[field]):
                raise ValueError(f"Conflicting {prefix+k} in chip series")
    resistor = part["taxonomy_2"] == "resistor"
    l, w = m["length"]["nom"], m["width"]["nom"]
    h = m.get("height", {})
    p = Profile("Chip resistor" if resistor else "Multilayer ceramic capacitor",
                l, w, h.get("nom") or h.get("max"), rule["reference"], rule.get("notes", ""))
    if p.height and "nom" not in h:
        p.labels["height"] = fmt(p.height) + " MAX"
    p.sources.update(series=rule)
    p.rows = [(name, values[key]) for key,name in (
        ("length","Length"), ("width","Width"), ("height","Thickness"),
        ("top_end","Top end"), ("bottom_end","Bottom end"), ("end_length","End band")) if key in m]
    top = m.get("top_end", m.get("end_length", {}))
    bottom = m.get("bottom_end", m.get("end_length", {}))
    p.rect(0, 0, l, w)
    for v in (top, bottom):
        if v and 2*v.get("nom", v.get("max",0)) >= l:
            raise ValueError("Terminations intersect")
    if "nom" in top:
        t = top["nom"]
        ends(p, t, resistor)
        p.span = 0, t, fmt(t)
    elif top.get("min") and top.get("max"):
        # Show the guaranteed metal, with the maximum extent dashed.
        ends(p, top["min"], False)
        for x in (top["max"], l-top["max"]):
            p.line(x,0,x,w,style="hidden")
        p.note = "Solid ends at minimum. Dashed lines at maximum."
    if p.height:
        p.rect(0,0,l,p.height,face="side")
        if "nom" in top and top == bottom:
            for x in (0,l-top["nom"]):
                p.rect(x,0,top["nom"],p.height,face="side",style="metal")
        for edge, y in ((top,0), (bottom,p.height)):
            if "nom" in edge:
                t = edge["nom"]
                for x in (0,l-t):
                    p.line(x,y,x+t,y,face="side",style="body")
    if rule.get("marking"):
        if rule["order"] != part["part_number_manufacturer"]:
            raise ValueError("Marking needs an exact order")
        p.plan = "Plan / mark for identification"
    return p


def ends(p, t, coated):
    if not 0 < 2*t < p.length:
        raise ValueError("Invalid end length")
    for x in (0,p.length-t):
        p.rect(x,0,t,p.width,style="metal")
    if coated:
        p.rect(t,0,p.length-2*t,p.width,style="coating")
