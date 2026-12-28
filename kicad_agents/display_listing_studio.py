"""Display-only models backed by online evidence without a local PDF."""
from pathlib import Path
from unittest.mock import patch

import yaml

from kicad_agents import display_drawing_studio as drawing
from kicad_agents import display_render as studio


def recipe(model):
    record = Path("config/zcode_part_details") / model.PART / "working.yaml"
    part = yaml.safe_load((studio.ROOT / record).read_bytes())
    handoff = part["drawing_handoff"]
    dims = part["dimensions_mm"]
    url = part["product_url"]
    # A listing alone cannot justify a land pattern. An online package drawing
    # must be explicitly reviewed for the exact library selector and cited.
    footprint = getattr(model, "REVIEWED_FOOTPRINT", "")
    if footprint:
        drawing_url = getattr(model, "ONLINE_DRAWING", "")
        if (not drawing_url.startswith("https://") or drawing_url not in part["datasheet_note"]
                or footprint not in handoff["land_pattern"]):
            raise ValueError("Recheck the online drawing and reviewed footprint")
    if (part.get("datasheet_url") or part["kicad"]["machine_solder"] != footprint
            or [dims[k] for k in ("length", "width", "height")] != model.BOUNDS
            or not url.startswith("https://") or model.MPN != part["part_number_manufacturer"]
            or getattr(model, "MARKING", None)):
        raise ValueError("Recheck listing, drawing availability and dimensions")
    return {
        "schema_version": 1, "family": part["taxonomy_2"], "package": model.PACKAGE,
        "represented_manufacturer": part["manufacturer"], "represented_mpn": model.MPN,
        "model": {"relative_path": Path(model.__file__).resolve().relative_to(studio.ROOT).as_posix(),
                  "sha256": studio.digest(model.__file__), "source_url": url,
                  "copyright": "OOMP listing-based illustration", "license": "Project source, display only",
                  "expected_bounds_mm": model.BOUNDS, "dimension_tolerance_mm": .001,
                  "required_roles": list(model.MATERIALS), "studio_bridge_sha256": studio.digest(drawing.__file__),
                  "listing_bridge_sha256": studio.digest(__file__)},
        "marking": {"policy": "unmarked_illustration", "text": "", "font_file": "arialbd.ttf",
                    "evidence": {"file": record.as_posix(), "sha256": studio.digest(studio.ROOT / record),
                                 "document": part["datasheet_note"], "page": None, "url": url,
                                 "source_record": record.as_posix(), "rule": handoff["marking"]},
                    "appearance_status": handoff["marking"]},
        "appearance_status": handoff["model_reference"], "disable_bump_for": list(model.MATERIALS),
        "output": {"pixels": 1400, "samples": 256, "thumbnail_pixels": 480}}


def run(model, adapter, output=None):
    with patch.object(drawing, "recipe", recipe):
        drawing.run(model, adapter, output)


def main(model, adapter):
    with patch.object(drawing, "recipe", recipe):
        drawing.main(model, adapter)
