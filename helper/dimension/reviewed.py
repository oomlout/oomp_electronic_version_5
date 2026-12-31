"""Explicit drawing opt-ins for older records that may contain generated defaults."""
from functools import lru_cache
from pathlib import Path

import yaml


SOURCE = "config/reviewed_drawing_dimensions.yaml"


@lru_cache(maxsize=1)
def _reviews():
    return yaml.safe_load((Path(__file__).resolve().parents[2] / SOURCE).read_bytes())


def reviewed_dimensions(part):
    if part.get("zcode_part_source"):
        return None
    key = part.get("id") or part.get("name")
    review = _reviews().get(key)
    if review and review["order"] == part.get("part_number_manufacturer"):
        return review
    return None
