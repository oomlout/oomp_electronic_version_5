"""SparkFun COM-10860 / On Shine KPS-1290. Board at Z=0, lever at -Y."""
PART = "electronic_switch_slide_surface_mount_spdt_sparkfun_com_10860"
PACKAGE = "kps_1290"
BOUNDS = [7.7, 5.0, 1.9]
PAGE = 1
MATERIALS = {
    "ceramic": ("plastic", [.014, .014, .017], .43),
    "coating": ("metal", [.48, .48, .46], .37),
    "termination": ("metal", [.66, .66, .64], .32),
}


def solids():
    import cadquery as cq

    def slab(x, y, z, w, d, h, r):
        body = cq.Workplane("XY").box(w, d, h).edges("|Z").fillet(r)
        return body.translate((x, y, z+h/2)).val()

    yield "ceramic", slab(0, 0, 0, 6.46, 2.58, 1.24, .11)
    lever = cq.Workplane("XY", origin=(.75, 0, .15)).polyline([
        (-.65, -1.29), (.65, -1.29), (.65, -2.6), (.45, -2.8),
        (-.45, -2.8), (-.65, -2.6)]).close().extrude(1.1)
    yield "ceramic", lever.edges().fillet(.035).val()
    for x in (-2.25, .75, 2.25):
        yield "termination", slab(x, 1.745, 0, .4, .91, .15, .028)
    for sign in (-1, 1):
        peg = cq.Workplane("XY", origin=(sign*1.5, 0, 0)).circle(.4).extrude(-.5)
        yield "ceramic", peg.edges("<Z").chamfer(.2).val()
        yield "coating", slab(sign*3.29, 0, .19, .12, 1.36, 1.05, .045)
        for side in (-1, 1):
            yield "termination", slab(sign*3.54, side*1.1, 0, .62, .4, .2, .115)
            yield "coating", slab(sign*3.29, side*1.1, .20, .12, .4, .50, .048)
    lid = cq.Workplane("XY", origin=(0, 0, 1.24)).polyline([
        (-2.72, 1.3), (2.72, 1.3), (2.72, .68), (3.35, .68),
        (3.35, -.68), (2.72, -.68), (2.72, -1.3), (-2.72, -1.3),
        (-2.72, -.68), (-3.35, -.68), (-3.35, .68), (-2.72, .68)]).close().extrude(.16)
    yield "coating", lid.edges("|Z").fillet(.08).edges(">Z").fillet(.03).val()
