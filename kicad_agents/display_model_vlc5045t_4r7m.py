"""LCSC C307826 front photo shows the exact 4R7 legend and a light circular segment."""
from kicad_agents import display_model_vlc5045t_6r8m as family

PART = "electronic_inductor_5_mm_x_5_mm_4_7_micro_henry_tdk_vlc5045t_4r7m"
PACKAGE = "vlc5045t_4r7m"
BOUNDS = family.BOUNDS
PAGE = 1
MARKING = dict(policy="verified_literal", text="4R7", physical_aspect=True,
               maximum_width_mm=2.75, maximum_height_mm=.98, offset_y_mm=-.27)
INK = ("plastic", [.87, .86, .81], .51)
MATERIALS = dict(family.MATERIALS, stripe=INK)


def solids():
    import cadquery as cq

    # Inlay the light sector flush with the ferrite surface.
    sector = (cq.Workplane("XY", origin=(0, 0, 4.49)).circle(2.05).extrude(.01)
              .intersect(cq.Workplane("XY", origin=(0, 1.65, 4.49)).box(4.2, 2, .04)))
    for role, shape in family.solids():
        if role == "coating" and shape.BoundingBox().zmax > 4.4:
            shape = shape.cut(sector.val())
        yield role, shape
    yield "stripe", sector.val()
