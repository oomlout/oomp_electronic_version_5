"""Copernicus II receiver. Approximate shield and contact relief per Fig. 7.1."""
PART = "electronic_module_gps_trimble_63530_00"
PACKAGE = "trimble_63530"
PAGE = 88
BOUNDS = [19., 19., 2.54]
MATERIALS = {"shield": ("metal", [.54, .54, .53], .36),
             "substrate": ("plastic", [.032, .13, .073], .51),
             "pin_indicator": ("plastic", [.013, .013, .011], .45),
             "termination": ("metal", [.82, .48, .12], .33)}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    shell = box(0, 0, .64, 17.85, 19., 1.90).edges("|Z").fillet(.22).edges(">Z").fillet(.16)
    for s in (-1, 1):
        shell = shell.cut(box(-.50, s*9.5, .61, 5., .7, 2.))
    dot = cq.Workplane("XY", origin=(-7.75, 7.75, 2.51)).circle(.28).extrude(.03)
    yield "pin_indicator", dot.val()
    yield "shield", shell.cut(dot).val()
    holes = [(s * 9.5, (n - 6.5) * 1.27) for s in (-1, 1) for n in range(14)]
    drill = cq.Workplane("XY").pushPoints(holes).circle(.29).extrude(.66)
    substrate = box(0, 0, .04, 19., 19., .56)
    yield "substrate", substrate.cut(drill).val()
    for x, y in holes:
        sign = 1 if x > 0 else -1
        wall = cq.Workplane("XY", origin=(x, y, 0)).circle(.29).extrude(.64)
        wall = wall.intersect(box(x-sign*.50, y, 0, 1., 1., .64))
        contact = box(x-sign*.57, y, 0, 1.14, .76, .04).union(wall)
        contact = contact.union(box(x-sign*.25, y, .60, .50, .76, .04))
        yield "termination", contact.cut(cq.Workplane("XY", origin=(x, y, 0)).circle(.25).extrude(.65)).val()
