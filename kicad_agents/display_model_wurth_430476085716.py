"""Würth Elektronik WS-TATV 430476085716, sheet 1. PCB surface at Z=0."""
PART = "electronic_switch_tactile_through_hole_wurth_elektronik_430476085716"
PACKAGE = "ws_tatv_430476085716"
PAGE = 1
BOUNDS = [14., 12., 12.]
MATERIALS = {
    "ceramic": ("plastic", [.016, .014, .016], .44),
    "pin_indicator": ("plastic", [.024, .023, .026], .53),
    "coating": ("metal", [.51, .48, .43], .32),
    "termination": ("metal", [.72, .71, .66], .28),
}


def solids():
    import cadquery as cq

    def square(size, base, thick, r):
        return (cq.Workplane("XY", origin=(0, 0, base))
                .box(size, size, thick, centered=(True, True, False)).edges("|Z").fillet(r))

    def post(x, y, z, radius, height):
        return cq.Workplane("XY", origin=(x, y, z)).circle(radius).extrude(height)

    frame = square(12, 0, 3.5, .84).cut(square(11.51, 3.22, .50, .65))
    cover = square(11.4, 3.22, .245, .61).cut(post(0, 0, 3, 3.60, .65))
    for x in (-4.30, 4.30):
        for y in (-4.30, 4.30):
            cover = cover.cut(post(x, y, 3, .68, .65))
            yield "ceramic", post(x, y, 3.20, .65, .68).edges(">Z").fillet(.29).val()
    yield "ceramic", frame.edges(">Z").fillet(.06).val()
    yield "coating", cover.edges(">Z").fillet(.035).val()
    yield "pin_indicator", post(0, 0, 3.21, 3.5, 5.29).edges(">Z").fillet(.17).val()

    # Lugs neck down from 1 mm at the root to .6 mm below the retention bend.
    for sign in (-1, 1):
        for y in (-2.5, 2.5):
            def strip(coords, width):
                points = [(sign*x, z) for x, z in coords]
                return (cq.Workplane("XZ", origin=(0, y+width/2, 0))
                        .polyline(points).close().extrude(width))
            root = [(5.86, .92), (6.22, .92), (6.40, .72), (6.40, -.73),
                    (6.10, -.73), (6.10, .62), (5.86, .62)]
            toe = [(6.10, -.73), (6.40, -.73), (7.0, -2.10), (6.42, -3.50),
                   (6.12, -3.38), (6.67, -2.10)]
            yield "termination", strip(root, 1.).edges("|Y").fillet(.045).val()
            yield "termination", strip(toe, .6).val()
