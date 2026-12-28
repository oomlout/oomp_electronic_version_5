"""Silicon Labs Si1145, figures 19 and 20. Clear package cutaway."""
PART = "electronic_ic_sensor_uv_ambient_light_proximity_qfn_10_silicon_labs_si1145_a10_gmr"
PACKAGE = "si1145_a10_gmr"
BOUNDS = [2., 2., .65]
PAGE = 63
MATERIALS = {
    "termination": ("metal", [.76, .64, .47], .24),
    "rim": ("plastic", [.41, .35, .28], .18),
    "die": ("metal", [.037, .055, .084], .24),
    "detector": ("metal", [.12, .044, .019], .19),
    "wire": ("metal", [.91, .62, .20], .21),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, h, d):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, h, d, centered=(True, True, False))

    shell = box(0, 0, .01, 2, 2, .64).edges("|Z").fillet(.03)
    yield "rim", shell.cut(box(0, 0, .12, 1.91, 1.91, .56)).val()
    yield "die", box(0, -.115, .12, 1.05, 1.26, .20).val()
    yield "detector", box(-.415, -.66, .32, .12, .16, .004).val()
    yield "detector", box(.175, -.66, .32, .65, .16, .004).val()
    for sign in (-1, 1):
        for j in range(4):
            y = (j-1.5)*.5
            land = box(sign*.825, y, 0, .35, .25, .126)
            if sign == 1 and not j:
                land = land.edges("|Z").edges("<X").edges("<Y").chamfer(.075)
            yield "termination", land.val()
            a = cq.Vector(sign*.81, y, .126)
            b = cq.Vector(sign*.418, y*.44-.10, .32)
            peak = cq.Vector(sign*.65, y*.73, .408)
            for start, end in ((a, peak), (peak, b)):
                vector = end - start
                yield "wire", cq.Solid.makeCylinder(.009, vector.Length, start, vector)
        yield "termination", box(0, sign*.825, 0, .25, .35, .126).val()
