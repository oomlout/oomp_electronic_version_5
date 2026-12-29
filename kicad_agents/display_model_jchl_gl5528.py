"""JCHL GL5528, straight trimmed lead illustration in mm."""
PART = "electronic_sensor_ambient_light_photoresistor_5_mm_diameter_jchl_gl5528_10_20"
PACKAGE = "gl5528"
PAGE = 1
BOUNDS = [5.1, 4.3, 6.4]
MATERIALS = {
    "coating": ("plastic", [.45, .095, .045], .32),
    "ceramic": ("plastic", [.64, .56, .46], .43),
    "film": ("plastic", [.105, .02, .013], .36),
    "termination": ("metal", [.79, .76, .68], .29),
}


def solids():
    import cadquery as cq

    def disk(z, r, flat_width, height):
        plane = cq.Workplane("XY", origin=(0, 0, z))
        trim = plane.box(6, flat_width, height, centered=(True, True, False))
        return plane.circle(r).extrude(height).intersect(trim)

    for x in (-1.7, 1.7):
        yield "termination", cq.Workplane("XY").center(x, 0).circle(.25).extrude(4).val()
        yield "termination", cq.Workplane("XY", origin=(x, 0, 6.36)).circle(.25).extrude(.04).val()
    yield "coating", disk(4, 2.55, 4.3, 2.26).edges(">Z").fillet(.08).val()
    yield "ceramic", disk(6.26, 2.45, 4.12, .10).val()
    # Alternate the return arcs of the resistive path between the end contacts.
    path = cq.Workplane("XY", origin=(0, 0, 6.36)).moveTo(-1, -1.86)
    for i in range(6):
        y = -1.86 + .62*i
        x = 1 if i % 2 == 0 else -1
        path = path.lineTo(x, y).threePointArc((1.31*x, y+.31), (x, y+.62))
    path = path.lineTo(1, 1.86).wire()
    section = cq.Workplane("YZ", origin=(-1, -1.86, 6.38)).rect(.21, .04)
    yield "film", section.sweep(path).val()
