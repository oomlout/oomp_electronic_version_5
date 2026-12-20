"""Project-specific routing facts shared by the build and the helper browser."""

from functools import lru_cache
import json
import re

import yaml

from component_taxonomy import package_token
from ._framework.discovery import ROOT


def header(part):
    return (
        part.get("taxonomy_2") == "connector"
        and package_token(part) == "header"
        and part.get("taxonomy_4") == "2_54_mm_pitch"
        and "through_hole" in str(part.get("taxonomy_5", ""))
        and part.get("taxonomy_7") != "socket"
    )


def drawing(part):
    # A single row header has priority over a generic package drawing.
    if header(part):
        return "header_2_54"
    if part.get("package_drawing"):
        return "populated"
    if part.get("taxonomy_2") == "resistor":
        return "axial" if package_token(part) == "quarter_watt_through_hole" else "chip"
    return "standard"


@lru_cache(maxsize=1)
def recipes():
    return json.loads(
        (ROOT / "source_file/display_render/recipes.json").read_text(encoding="utf-8")
    )


def record(part):
    recipe = recipes().get(part["id"], {})
    model = recipe.get("model", {})
    return dict(
        part,
        drawing=drawing(part),
        recipe=bool(model),
        studio_type=(
            (
                "radial"
                if recipe.get("family") == "radial_aluminum_capacitor"
                else "standard"
            )
            if model
            else ""
        ),
        model_source=model.get("relative_path", ""),
        model_type=model.get("relative_path", "").split(".")[-1],
    )


def lookup(part_id):
    if not re.fullmatch(r"electronic_[a-z0-9_]+", part_id):
        raise ValueError(f"Invalid part ID {part_id}")
    path = ROOT / "parts" / part_id / "working.yaml"
    part = yaml.load(
        path.read_bytes(), Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader)
    )
    if part.get("id") != part_id:
        raise ValueError(f"Part ID disagrees with {path}")
    return record(part)


def catalogue():
    # Project the flat taxonomy fields from generated records. Fall back to
    # the full reader for overrides, unusual scalars or nonstandard records.
    scalar = re.compile(rb"^(id|taxonomy_[0-9]+): (['\"]?)([a-z0-9_]*)\2\r?$", re.M)
    for path in sorted((ROOT / "parts").glob("electronic_*/working.yaml")):
        data = path.read_bytes()
        part = {
            name.decode(): value.decode() for name, _, value in scalar.findall(data)
        }
        if (
            part.get("id") != path.parent.name
            or part.get("taxonomy_1") != "electronic"
            or b"\nhelpers:" in data
            or data.startswith(b"helpers:")
            or len(part) != 1 + len(re.findall(rb"^taxonomy_[0-9]+:", data, re.M))
        ):
            yield lookup(path.parent.name)
            continue
        part["package_drawing"] = bool(
            re.search(rb"^package_drawing: *\r?$", data, re.M)
        )
        yield record(part)
