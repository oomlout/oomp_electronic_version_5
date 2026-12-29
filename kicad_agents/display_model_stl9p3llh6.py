"""ST DS10145 rev 3, figs. 15–16. Sources left, inverted bottom view accounted for."""
PART = "electronic_transistor_powerflat_3_3_mm_x_3_3_mm_8_mosfet_p_channel_enhancement_mode_30_volt_stmicroelectronics_stl9p3llh6"
PACKAGE = "stl9p3llh6"
PAGE = 1
BOUNDS = [3.3, 3.3, .8]
MARKING = dict(policy="verified_literal", text="9P3L", maximum_width_mm=1.72,
               maximum_height_mm=.49, physical_aspect=True, offset_y_mm=-.31)
INK = ("plastic", [.55, .51, .43], .49)
MATERIALS = {"coating": ("plastic", [.021, .020, .023], .43),
             "index": ("plastic", [.47, .43, .35], .53),
             "termination": ("metal", [.73, .70, .67], .29)}


def solids():
    import cadquery as cq

    def pad(x, y, w, d):
        return cq.Workplane("XY", origin=(x, y, 0)).box(w, d, .15, centered=(True, True, False))

    body = (cq.Workplane("XY", origin=(0, 0, .025)).rect(3., 3.15)
            .workplane(offset=.775).rect(2.73, 2.88).loft().edges(">Z").fillet(.09))
    dot = cq.Workplane("XY", origin=(-1.03, 1.08, .787)).circle(.125).extrude(.013)
    body = body.cut(dot)
    yield "index", dot.val()
    drain = pad(.4, 0, 1.7, 2.25).union(pad(0, 0, .2, 3.3))
    for y in (-.975, -.325, .325, .975):
        drain = drain.union(pad(1.44, y, .42, .30))
        lead = pad(-1.425, y, .45, .3)
        body = body.cut(lead)
        yield "termination", lead.val()
    yield "termination", drain.val()
    yield "coating", body.cut(drain).val()
