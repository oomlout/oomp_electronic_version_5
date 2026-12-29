"""Septentrio mosaic-T mechanical view, hardware manual pp. 11, 14."""
PART = "electronic_module_gnss_timing_septentrio_mosaic_t"
PACKAGE = "mosaic_t"
PAGE = 11
BOUNDS = [31., 31., 4.17]
MARKING = dict(policy="verified_literal", text="mosaic-T", physical_aspect=True,
               maximum_width_mm=14.3, maximum_height_mm=2.25,
               offset_x_mm=-1., offset_y_mm=-8.4)
INK = ("plastic", [.014, .013, .016], .5)
MATERIALS = {
    "pcb": ("plastic", [.012, .135, .067], .43),
    "termination": ("metal", [.93, .63, .24], .32),
    "can": ("metal", [.63, .62, .60], .29),
    "coating": ("plastic", [.91, .90, .87], .54),
}


def solids():
    import cadquery as cq

    def square(z, w, h, radius):
        return (cq.Workplane("XY", origin=(0, 0, z)).box(w, w, h, centered=(True, True, False))
                .edges("|Z").fillet(radius))

    yield "pcb", square(.032, 31, .928, .12).val()
    for i in range(-11, 12):
        for j in range(-11, 12):
            if max(abs(i), abs(j)) >= 9 and (i, j) != (11, 11):
                pos = (1.27*i, 1.27*j, 0)
                yield "termination", cq.Workplane("XY", origin=pos).circle(.30).extrude(.032).val()
    can = square(.96, 30.4, 3.16, .38).edges(">Z").fillet(.23)
    vent = cq.Workplane("XY", origin=(13.87, 13.87, .94)).circle(.51).extrude(3.3)
    yield "can", can.cut(vent).val()
    label = cq.Workplane("XY", origin=(0, 0, 4.12)).box(22.3, 21.8, .05, centered=(True, True, False))
    yield "coating", label.edges("|Z").fillet(.76).val()
