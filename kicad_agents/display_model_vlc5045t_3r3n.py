"""TDK VLC5045 p. 1 shows the exact 3R3 legend and a light circular segment."""
from kicad_agents import display_model_vlc5045t_6r8m as family

PART = "electronic_inductor_5_mm_x_5_mm_3_3_micro_henry_tdk_vlc5045t_3r3n"
PACKAGE = "vlc5045t_3r3n"
BOUNDS = family.BOUNDS
PAGE = 1
MARKING = dict(policy="verified_literal", text="3R3", physical_aspect=True,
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
