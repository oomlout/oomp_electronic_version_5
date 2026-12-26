"""Reviewed references for generic parts with a shared family PDF."""
from functools import lru_cache
import hashlib
import json
from pathlib import Path
import re

import yaml


ROOT = Path(__file__).resolve().parent


@lru_cache(maxsize=4)
def _reviews(path, modified):
    return json.loads(path.read_bytes())


@lru_cache(maxsize=16)
def _digest(path, modified):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def reviewed_sheet(key, part, root=ROOT):
    """Return a confirmed link and page, or an explanation for a held variant."""
    published = part.get("published_datasheet_owner")
    if published and part.get("oomp_datasheet_common_with"):
        return {}
    owner = published or part.get("oomp_datasheet_common_with")
    if owner == key:
        return {}
    if not owner:
        owner = key  # The owner itself may have a reviewed source-only PDF.
    if not isinstance(owner, str) or not re.fullmatch(r"electronic_[a-z0-9_]+", owner):
        return {}
    config = root / "config/shared_datasheets.json"
    if not config.is_file():
        return {}
    review = _reviews(config, config.stat().st_mtime_ns).get(owner)
    if not review:
        return {}
    variant = review["variants"].get(key)
    if (not variant or variant["mpn"] != part.get("part_number_manufacturer")
            or variant.get("manufacturer", review["manufacturer"]) != part.get("manufacturer")):
        return {}
    directory = root / "parts_source" / owner
    pdf = directory / "datasheet.pdf"
    if published:
        # Intake records may publish a family sheet without a source-folder PDF.
        # Keep these references separate from the deduplication pointer graph.
        pdf = root / "parts" / owner / "data/datasheet.pdf"
        try:
            if (review.get("published") is not True
                    or pdf.resolve() != (root / "parts").resolve() / owner / "data/datasheet.pdf"
                    or _digest(pdf, pdf.stat().st_mtime_ns) != review["sha256"]):
                return {}
        except OSError:
            return {}
        return {"path": f"../../parts/{owner}/data/datasheet.pdf", "page": variant["page"]}
    try:
        if pdf.resolve().parent != (root / "parts_source").resolve() / owner:
            return {}
        record = yaml.load((directory / "working.yaml").read_bytes(),
                           Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader))
        if not isinstance(record, dict) or not record or record.get("oomp_datasheet_common_with"):
            return {}
        if _digest(pdf, pdf.stat().st_mtime_ns) != review["sha256"]:
            return {}
    except (OSError, yaml.YAMLError):
        return {}
    if "hold" in variant:
        return {"hold": variant["hold"]}
    return {"path": f"../../parts_source/{owner}/datasheet.pdf", "page": variant["page"]}
