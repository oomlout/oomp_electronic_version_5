"""Bridge the classic component diagram slots to the engineering sheet publisher."""
from . import profiles, reviewed
from .profiles.model import Profile, fmt, positive


# Relative to data/. The compatibility copies are generated from these views.
VIEWS = {"dimensioned": "dimensions", "dimensioned_titles": "a4"}
SUFFIXES = (".svg", ".png", "_300.png")
REFERENCE = "catalogue_reference"
HELD = "withheld"


def enabled(part):
    """Only opt in newly planned jobs. Old action lists still resize classic PNGs."""
    return bool((part.get("part_page") or {}).get("dimension_route"))


def applies(part):
    if part.get("taxonomy_1") != "electronic":
        return False
    if part.get("zcode_part_source") and not part.get("diagram_evidence"):
        return False
    details = part.get("svg_details") or []
    if isinstance(details, dict):
        details = [details]
    return bool(part.get("diagram_geometry_unverified") or any(
        isinstance(detail, dict) and detail.get("filename_extra") in VIEWS for detail in details))


def select(part):
    """Re-evaluate at publish time. The saved route never grants approval."""
    if part.get("diagram_geometry_unverified"):
        return HELD, "Explicit geometry hold"
    if part.get("zcode_part_source"):
        return "intake", ""
    if reviewed.reviewed_dimensions(part):
        return "reviewed", ""
    if reviewed.has_review(part):
        return HELD, "Order code differs from the reviewed component"
    try:
        profiles.resolve(part)
    except ValueError as exc:
        return HELD, str(exc)
    d = part.get("dimensions_mm") or {}
    if not isinstance(d, dict) or not positive(d.get("length"), d.get("width")):
        return HELD, "Missing positive length or width in dimensions_mm"
    if profiles.is_default(part) or (d["length"], d["width"]) == (10, 5):
        return HELD, "Unverified legacy default"
    if (part.get("taxonomy_2") == "connector" and part.get("taxonomy_3") == "header"
            and d["width"] == 2.48 and (
                part.get("taxonomy_4") != "2_54_mm_pitch"
                or "row" in str(part.get("taxonomy_6"))
                or part.get("taxonomy_5") in ("crimp", "housing"))):
        # get_dimensions_mm assumes one row on 2.54 mm centres even for other pitches.
        return HELD, "Header size needs a matching pitch and row drawing"
    return REFERENCE, ""


def envelope(part):
    """Show only the nominal spans. No implied terminals, tolerances or PCB geometry."""
    d = part["dimensions_mm"]
    axes = ["length", "width"]
    if positive(d.get("height")):
        axes.append("height")
    labels = {k: fmt(d[k]) + " REF" for k in axes}
    return Profile(
        "Catalogue envelope", d["length"], d["width"], d.get("height"),
        reference="OOMP catalogue / dimensions_mm",
        note="Nominal reference only. Verify the package and limits before use.",
        labels=labels, rows=[(k.title(), labels[k]) for k in axes],
        plan="Plan envelope", side="Side envelope",
        sources={"qualification": REFERENCE, "dimensions_mm": {k: d[k] for k in axes}},
    ).validate()
