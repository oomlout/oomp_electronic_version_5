"""SAM-M10Q top view per UBX-22013293 Figs. 2 and 4. Illustrative layer heights."""
PART = "electronic_module_gnss_u_blox_sam_m10q_00b"
PACKAGE = "ublox_sam_m10q"
PAGE = 9
BOUNDS = [15.5, 15.5, 6.3]
MARKING = dict(policy="verified_literal", text="SAM-M10Q", maximum_width_mm=10.8,
               maximum_height_mm=1.68, offset_y_mm=-4.32, physical_aspect=True)
INK = ("plastic", [.012, .012, .015], .56)
MATERIALS = {"coating": ("plastic", [.91, .90, .875], .50),
             "ceramic": ("plastic", [.53, .338, .198], .47),
             "pcb": ("plastic", [.019, .093, .047], .39),
             "chip": ("plastic", [.034, .033, .037], .53),
             "termination": ("metal", [.89, .61, .23], .32)}


def solids():
    import cadquery as cq

    def slab(side, bottom, height, radius):
        return (cq.Workplane("XY").box(side, side, height).edges("|Z")
                .fillet(radius).translate((0, 0, bottom + height/2)))

    yield "coating", slab(13.88, 6.25, .05, 1.12).val()
    yield "ceramic", slab(15.3, 1.62, 4.63, 1.).edges(">Z").fillet(.16).val()
    yield "pcb", slab(15.5, 1.02, .60, .13).val()
    rim = slab(15.5, .04, .98, .13).cut(slab(11.1, 0, 1.1, 1.))
    yield "pcb", rim.val()
    for x, y, w, d in [(-1.6, 1.3, 4., 4.), (2.6, -1., 2., 2.), (-2., -3., 2., 1.5)]:
        yield "chip", cq.Workplane("XY").box(w, d, .65).translate((x, y, .695)).val()
    for along in (-3.8, -1.9, 0., 1.9, 3.8):
        for edge in (-6.6, 6.6):
            for x, y, w, d in [(edge, along, 1.7, 1.5), (along, edge, 1.5, 1.7)]:
                yield "termination", cq.Workplane("XY").box(w, d, .04).translate((x, y, .02)).val()
