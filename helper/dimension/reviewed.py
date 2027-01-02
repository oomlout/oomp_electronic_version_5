"""Explicit drawing opt-ins for older records that may contain generated defaults."""
from functools import lru_cache
from pathlib import Path

import yaml


SOURCE = "config/reviewed_drawing_dimensions.yaml"


@lru_cache(maxsize=1)
def _reviews():
    return yaml.safe_load((Path(__file__).resolve().parents[2] / SOURCE).read_bytes())


def has_review(part):
    return (part.get("id") or part.get("name")) in _reviews()


def reviewed_dimensions(part):
    if part.get("zcode_part_source") or part.get("diagram_geometry_unverified"):
        return None
    key = part.get("id") or part.get("name")
    review = _reviews().get(key)
    if review and review["order"] == part.get("part_number_manufacturer"):
        return review
    if review or not key:
        return None
    from . import profiles
    try:
        p = profiles.resolve(part)
    except ValueError:
        return None
    if p:
        return dict(order=part.get("part_number_manufacturer"), reference=p.reference, note=p.note,
                    dimensions_mm=part.get("dimensions_mm", {}), profile=True)
    return None


def summary_size(part):
    """Only quote a mechanically meaningful, qualified size on part pages."""
    from . import profiles
    from .profiles.model import positive, fmt

    if part.get("diagram_geometry_unverified"):
        return ""
    review = reviewed_dimensions(part)
    if review:
        part = dict(part, dimensions_mm=review["dimensions_mm"])
    elif has_review(part) or profiles.is_default(part):
        return ""
    try:
        p = profiles.resolve(part)
    except ValueError:
        return ""
    if p:
        # The two spans on a round plan refer to one diameter.
        l = p.labels.get("length", fmt(p.length))
        w = p.labels.get("width", fmt(p.width))
        return (l if l.startswith("Ø") and p.length == p.width else f"{l} × {w}") + " mm"
    d = part.get("dimensions_mm") or {}
    if positive(d.get("length"), d.get("width")) and (review or part.get("zcode_part_source")):
        return f"{d['length']} × {d['width']} mm"
    return ""
