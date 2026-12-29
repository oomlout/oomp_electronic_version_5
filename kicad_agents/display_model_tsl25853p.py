"""ams TSL2585 DS001043 Figs. 3 and 95. Optical face upward, VDD at +X, +Y."""
PART = "electronic_ic_sensor_ambient_light_uva_flicker_olga_6_ams_tsl25853p"
PACKAGE = "tsl2585_olga6"
PAGE = 73
BOUNDS = [2., 1., .35]
MATERIALS = {
    "substrate": ("plastic", [.033, .031, .044], .36),
    "termination": ("metal", [.82, .57, .21], .29),
    "rim": ("lens", [.13, .13, .15], .11),
    "die": ("plastic", [.018, .019, .052], .14),
    "uva": ("metal", [.81, .27, .79], .25),
    "visible": ("metal", [.61, .79, .65], .20),
    "infrared": ("metal", [.70, .78, .94], .20),
    "bond": ("metal", [.98, .72, .31], .22),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    for x in (-.65, 0, .65):
        for y in (-.2625, .2625):
            pad = box(x, y, 0, .4, .275, .018)
            if x > 0 and y > 0:
                pad = pad.edges("|Z and <X and <Y").chamfer(.07)
            yield "termination", pad.val()
    yield "substrate", box(0, 0, .018, 2, 1, .072).val()
    rim = box(0, 0, .09, 2, 1, .26).edges("|Z").fillet(.014).edges(">Z").fillet(.009)
    yield "rim", rim.cut(box(0, 0, .08, 1.925, .91, .3)).val()
    yield "die", box(.083, 0, .09, 1.65, .794, .174).val()
    # Filter positions in the top-view diagram, from the VDD edge to SDA.
    for y, pair in zip((.222, 0, -.222), (("uva", "infrared"), ("uva", "visible"), ("visible", "infrared"))):
        for x, role in zip((.584, .757), pair):
            yield role, box(x, y, .264, .15, .20, .004).val()
    for i in range(6):
        y = (i - 2.5)*.15
        yield "bond", box(-.866, y, .09, .107, .08, .015).val()
        yield "bond", box(-.645, y*.82, .264, .081, .07, .007).val()
        wire = [(-.866, y, .105), (-.862, y, .262), (-.842, y, .297),
                (-.790, y*.95, .316), (-.726, y*.9, .313), (-.645, y*.82, .271)]
        for a, b in zip(wire, wire[1:]):
            direction = cq.Vector(*b) - cq.Vector(*a)
            yield "bond", cq.Solid.makeCylinder(.008, direction.Length, cq.Vector(*a), direction)
