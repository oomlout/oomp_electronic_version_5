"""Small website diagrams. Mechanical and electrical evidence are independent."""
from helper.dimension import classic, profiles, reviewed
from helper.dimension.profiles.model import positive
from . import art, dimensions, pins, schematic


def geometry(part):
    route, reason = classic.select(part)
    if route == classic.HELD or (part.get("part_page") or {}).get("dimension_route") == "withheld":
        return None, reason or "Dimensions withheld"
    if route == "reviewed":
        part = dict(part, dimensions_mm=reviewed.reviewed_dimensions(part)["dimensions_mm"])
    try:
        profile = profiles.resolve(part)
        if profile:
            return profile, ""
        d = part.get("dimensions_mm") or {}
        if (not positive(d.get("length"), d.get("width")) or profiles.is_default(part)
                or (d["length"], d["width"]) == (10, 5)):
            return None, "No supported package dimensions"
        return classic.envelope(part), ""
    except ValueError as exc:
        return None, str(exc)


def prepare(part, data, assets, units, land, placement_gap="", status="missing"):
    names, edges = schematic.symbol_data(assets.get("symbol"))
    pitch = pins.dual_rows(land)
    profile, reason = geometry(part)
    views, gaps = {}, {}
    if profile:
        body = pins.ic_dimensions(part, land, pitch) or dimensions.sot23(part, land)
        views["dimensions"] = (dimensions.gull_wing(body, len(land.pads))
                               if body else dimensions.dimensions(profile, part, land, pitch))
    else:
        gaps["dimensions"] = reason
    if part.get("pcb_mountable") is not False and not part.get("diagram_geometry_unverified"):
        schedule = part.get("pins") or {}
        numbers = {str(p.get("number")) for p in schedule.values() if isinstance(p, dict)} if isinstance(schedule, dict) else set()
        # A partial CAD approval does not establish an electrical pin mapping.
        paired = status == "complete" and land and land.numbers == numbers
        drawing = pins.layout(part, land, profile, names if paired else {}, pitch)
        if not drawing and not land and numbers and profile and status in ("partial_approved", "missing"):
            legacy = data/"working_svg_assembly_pins.svg"
            if legacy.is_file():
                drawing = schematic.embedded(legacy, required_pins=numbers)
        if drawing:
            views["pins"] = drawing
    if "pins" not in views:
        gaps["pins"] = placement_gap or "No numbered pad layout"
    symbol = schematic.schematic(part, names, edges, units, data)
    if symbol:
        views["schematic"] = symbol
    else:
        gaps["schematic"] = "No supported symbol or local vector artwork"
    return {k: art.square(part, k, v) for k, v in views.items()}, gaps
