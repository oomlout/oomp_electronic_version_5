"""Linear Technology 05-08-1699 Rev C. Top view with pin 1 upper left."""
PART = "electronic_ic_interface_i2c_address_translator_dfn_10_analog_devices_ltc4316idd_pbf"
PACKAGE = "ltc4316idd"
PAGE = 2
BOUNDS = [3., 3., .75]
MARKING = dict(policy="verified_literal", text="LGSW", physical_aspect=True,
               maximum_width_mm=1.66, maximum_height_mm=.46, offset_y_mm=.35)
INK = ("plastic", [.145, .134, .116], .50)
MATERIALS = {
    "coating": ("plastic", [.018, .016, .019], .49),
    "termination": ("metal", [.74, .72, .68], .31),
}


def solids():
    import cadquery as cq

    body = cq.Workplane("XY", origin=(0, 0, .025)).rect(3, 3).extrude(.725).edges(">Z").fillet(.027)
    dot = cq.Workplane("XY", origin=(-1.06, 1.06, .71)).circle(.14).extrude(.06)
    body = body.cut(dot)
    slug = (cq.Workplane("XY").polyline([(-.825, -1.19), (.825, -1.19), (.825, 1.19),
                                         (-.475, 1.19), (-.825, .84)]).close().extrude(.20))
    body = body.cut(slug)
    yield "termination", slug.val()
    for sign in (-1, 1):
        for pin in range(-2, 3):
            foot = cq.Workplane("XY").center(1.30 * sign, pin * .5).rect(.4, .25).extrude(.2)
            foot = foot.edges("|Z").edges("<X" if sign > 0 else ">X").fillet(.124)
            body = body.cut(foot)
            yield "termination", foot.val()
    yield "coating", body.val()
