"""TC33X-2, Bourns drawing p. 1. Map the top view to KiCad pad orientation."""
PART = "electronic_potentiometer_trimmer_surface_mount_200_kilo_ohm_bourns_tc33x_2_204e"
PACKAGE = "tc33x_204"
BOUNDS = [3.8, 3.0, 1.2]
PAGE = 1
MATERIALS = {"coating": ("plastic", [.84, .81, .74], .52),
             "pin_indicator": ("plastic", [.022, .021, .019], .58),
             "termination": ("metal", [.71, .69, .64], .28)}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY").box(w, d, h).translate((x, y, z))

    def ring(z, h, r, bore):
        return (cq.Workplane("XY", origin=(0, .10, z))
                .circle(r).circle(bore).extrude(h))

    def orient(item):
        return item.rotate((0, 0, 0), (0, 0, 1), -90).val()

    bore = cq.Workplane("XY").center(0, .10).circle(.20).extrude(2)
    base = box(0, 0, .32, 3, 3.56, .40).edges("|Z").fillet(.14)
    yield "coating", orient(base.cut(bore))
    # C5361820 shows the 2 at the wiper-side corner under the rotor plane.
    ink = (cq.Workplane("XY", origin=(-1.065, 1.385, .52))
           .moveTo(-.172, .093).threePointArc((0, .257), (.17, .117))
           .threePointArc((.145, .017), (.089, -.039))
           .lineTo(-.049, -.157).lineTo(.18, -.157).lineTo(.18, -.25)
           .lineTo(-.174, -.25).lineTo(-.174, -.16).lineTo(.038, .034)
           .threePointArc((.05, .141), (-.072, .093)).close().extrude(.008))
    yield "pin_indicator", orient(ink)
    for x in (-.86, .86):
        clip = (box(x, -1.45, .06, .92, .90, .12)
                .union(box(x, -1.84, .35, .65, .12, .56))
                .union(box(x, -1.60, .58, .65, .60, .12)))
        yield "termination", orient(clip.edges("|X").fillet(.035))
    foot = ring(0, .12, .75, .2).union(box(0, 1, .06, 1.5, 1.35, .12))
    foot = foot.union(box(0, 1.64, .06, .56, .28, .12))
    yield "termination", orient(foot)
    yield "termination", orient(box(0, 1.84, .57, .56, .12, 1.14).edges("|X").fillet(.04))
    track = ring(.52, .20, 1.29, .55).cut(box(0, -1.1, .65, .82, 1, .5))
    yield "pin_indicator", orient(track)
    yield "termination", orient(ring(.12, .72, .51, .20).edges(">Z").fillet(.07))
    cup = ring(.72, .35, 1, .76)
    yield "termination", orient(cup)
    rotor = (ring(1.07, .13, 1.50, .68)
             .intersect(box(0, .04, 1.13, 3.1, 2.68, .4))
             .union(box(0, -1.30, 1.135, 1.30, .42, .13)))
    for w, d in ((2.10, .50), (.50, 2.10)):
        rotor = rotor.cut(box(0, .10, 1.13, w, d, .60))
    yield "termination", orient(rotor.edges("|Z").fillet(.018))
