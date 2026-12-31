"""G5LE-1 standard SPDT. Omron bottom-view coordinates mapped to physical XY."""
PART = "electronic_relay_power_spdt_non_latching_3_volt_through_hole_omron_g5le_1_dc3"
PACKAGE = "g5le_1_dc3"
PAGE = 1
BOUNDS = [22.5, 16.5, 22.5]
MATERIALS = {"coating": ("plastic", [.038, .04, .044], .41),
             "base": ("plastic", [.017, .018, .021], .53),
             "termination": ("metal", [.72, .69, .62], .27)}
MARKING = dict(policy="verified_literal", text="3 VDC", physical_aspect=True,
               maximum_width_mm=6.8, maximum_height_mm=1.65)
INK = ("plastic", [.66, .65, .59], .43)


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    cover = box(0, 0, 4.5, 22.5, 16.5, 18.)
    yield "coating", cover.edges("|Z").fillet(.50).edges(">Z").fillet(.31).val()
    base = box(0, 0, 4., 22.32, 16.32, .50).edges("|Z").fillet(.4)
    for x in (-10.6, 10.6):
        for y in (-7.6, 7.6):
            base = base.union(box(x, y, 3.5, .88, .85, .5))
    yield "base", base.val()
    for x, y, w, d in [(-8.7, 0, .2, 1.2), (-6.7, -6, .48, .4),
                       (5.5, -6, 1., .4), (5.5, 6, 1., .4), (-6.7, 6, .48, .4)]:
        yield "termination", box(x, y, 0, w, d, 4).edges("|Z").fillet(.035).val()
