"""MiCS-5524, SGX 1084 Rev 8 p. 4, oriented as Adafruit's unrotated part."""
PART = "electronic_sensor_gas_metal_oxide_surface_mount_sgx_sensortech_mics_5524"
PACKAGE = "sgx_mics_5524"
PAGE = 4
BOUNDS = [7., 5., 1.5]
MATERIALS = {
    "ceramic": ("plastic", [.095, .088, .107], .53),
    "gold": ("metal", [.81, .51, .18], .29),
    "cap": ("metal", [.72, .73, .75], .40),
    "cavity": ("plastic", [.009, .011, .014], .70),
}


def solids():
    import cadquery as cq

    def plate(w, h, z, t, r):
        return (cq.Workplane("XY", origin=(0, 0, z)).rect(w, h).extrude(t)
                .edges("|Z").fillet(r))

    base = plate(7., 5., .025, 1.315, .15)
    for angle in (0, 180):
        for count, depth, direction in ((1.25, 2.5, angle), (1.27, 3.5, angle + 90)):
            for x in ((-count, 0, count) if depth == 2.5 else (-count, count)):
                land = cq.Workplane("XY").center(x, depth - .5).rect(.6, 1.).extrude(.025)
                edge = cq.Workplane("XY").center(x, depth - .10).rect(.6, .2).extrude(1.34)
                drill = cq.Workplane("XY").center(x, depth).circle(.15).extrude(1.35)
                metal = land.union(edge).cut(drill).rotate((0, 0, 0), (0, 0, 1), direction)
                base = base.cut(edge.rotate((0, 0, 0), (0, 0, 1), direction))
                yield "gold", metal.val()
    for y in (-2.5, 2.5):
        for x in (-2.54, 2.54):
            base = base.cut(cq.Workplane("XY").center(x, y).circle(.15).extrude(1.36))
    yield "ceramic", base.val()
    yield "cavity", plate(6.6, 4.6, 1.34, .03, .46).val()
    vents = [(x, y) for x in (-2.6, -1.56, -.52, .52, 1.56, 2.6) for y in (-.85, 0, .85)]
    lid = plate(6.88, 4.88, 1.37, .13, .52)
    yield "cap", lid.faces(">Z").workplane().pushPoints(vents).hole(.5).edges(">Z").fillet(.024).val()
