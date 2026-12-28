"""GlobalTop V0A cover and pp. 10–11. Display rotated 90° CCW from the top view."""
PART = "electronic_module_gps_globaltop_fgpmmopa6h"
PACKAGE = "fgpmmopa6h"
BOUNDS = [16., 16., 5.20]
PAGE = 1
MARKING = dict(policy="verified_literal", text="GTPA013", maximum_width_mm=6.25,
               maximum_height_mm=1.10, rotation_degrees=90, offset_x_mm=2.75)
INK = ("plastic", [.022, .020, .018], .38)
MATERIALS = {
    "ceramic": ("plastic", [.51, .31, .113], .32),
    "lens": ("plastic", [.018, .122, .039], .34),
    "termination": ("metal", [.91, .60, .21], .24),
    "pin_indicator": ("metal", [.55, .54, .50], .31),
    "coating": ("metal", [.84, .82, .78], .4),
}


def lands():
    for n in range(1, 11):
        y = -6.75 + (n - 1) * 1.5
        yield [n, -8., y, 2., 1.]
        yield [n + 10, 8., -y, 2., 1.]


def solids():
    import cadquery as cq

    def box(z, x, y, h):
        return cq.Workplane("XY", origin=(0, 0, z)).box(x, y, h, centered=(True, True, False))

    def cylinder(z, r, h):
        # Feed at (0.2, -0.8) in KiCad before rotating the display.
        return cq.Workplane("XY", origin=(-.8, .2, z)).circle(r).extrude(h)

    cuts = [(y, x) for _, x, y, _, _ in lands()]
    rim = box(0, 16, 16, .60)
    centres = [(x, y - (.62 if y > 0 else -.62)) for x, y in cuts]
    rim = rim.faces(">Z").workplane().pushPoints(centres).rect(.80, 1.24).cutThruAll()
    yield "lens", rim.val()
    for x, y in cuts:
        pad = box(0, .80, 1.24, .60).translate((x, y - (.62 if y > 0 else -.62), 0))
        bore = cq.Workplane("XY", origin=(x, y, -.05)).circle(.25).extrude(.8)
        # Leave the castellations open and keep contacts inside the envelope.
        pad = pad.cut(bore)
        yield "termination", pad.val()
    yield "pin_indicator", box(.60, 15.7, 15.7, .90).edges("|Z").fillet(.15).val()
    yield "lens", box(1.50, 16, 16, .50).val()
    yield "ceramic", box(2., 14., 14., .20).val()
    yield "ceramic", box(2.20, 15., 15., 2.47).edges("|Z").fillet(.64).edges(">Z").fillet(.25).val()
    plate = box(4.67, 11.3, 11.3, .03).edges("|Z").fillet(.28).cut(cylinder(4.66, 2.1, .10))
    # Three tuning cuts visible on the cover sample.
    for x, y in ((5.15, 5.6), (0., 5.6), (5.6, -.6)):
        plate = plate.cut(box(4.65, .86, .42, .10).rotate((0,0,0), (0,0,1), 25).translate((x,y,0)))
    yield "coating", plate.val()
    yield "pin_indicator", cylinder(4.67, 1.69, .10).val()
    yield "pin_indicator", cylinder(4.77, .94, .43).edges(">Z").fillet(.35).val()
