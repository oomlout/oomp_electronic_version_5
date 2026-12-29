"""Honeywell 32332628-F-EN Fig. 10, long port, absolute, pin 1 at +X -Y."""
PART = "electronic_ic_sensor_pressure_smd_12_honeywell_mprls0025pa00001a"
PACKAGE = "mprls0025pa00001a"
BOUNDS = [5., 5., 5.8]
PAGE = 20
MATERIALS = {
    "substrate": ("plastic", [.025, .27, .145], .40),
    "termination": ("metal", [.86, .59, .16], .31),
    "coating": ("metal", [.67, .63, .59], .30),
    "sensor": ("plastic", [.026, .02, .024], .4),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    yield "substrate", box(0, 0, .02, 5, 5, .58).edges("|Z").fillet(.035).val()
    for s in (-1, 1):
        for v in (-1.27, 0, 1.27):
            yield "termination", box(s * 2, v, 0, .56, .56, .02).val()
            yield "termination", box(v, s * 2, 0, .56, .56, .02).val()
        stud = cq.Workplane("XY", origin=(s*2.15, s*2.15, .60)).circle(.135).extrude(.008)
        yield "termination", stud.val()

    # Rolled rim and the pin-one flat on the drawn shoulder.
    rim = box(0, 0, .60, 4.74, 4.74, .22).edges("|Z").fillet(1.35)
    yield "coating", rim.edges(">Z").fillet(.055).val()
    flat = (cq.Workplane("XY").polyline([(0, -3.04), (3.04, 0), (4, 0), (4, -4), (0, -4)])
            .close().extrude(3))
    seat = box(0, 0, .82, 4.10, 4.10, 1.28).cut(flat)
    corners = seat.edges("|Z")
    wide = [e for e in corners.vals() if abs(e.Center().x - e.Center().y) < 3]
    seat = corners.newObject(wide).fillet(1.35)
    narrow = [e for e in seat.edges("|Z").vals() if e.Center().x - e.Center().y > 3]
    seat = seat.newObject(narrow).fillet(.5).edges(">Z").fillet(.22)
    # The bore and gel below the lip are representative.
    port = (cq.Workplane("XZ").moveTo(.99, 2.10).lineTo(1.55, 2.10)
            .radiusArc((1.25, 2.40), .30).lineTo(1.25, 5.8)
            .lineTo(.99, 5.8).close().revolve(360, (0, 0), (0, 1))
            .edges(">Z").fillet(.045))
    yield "coating", seat.val()
    yield "coating", port.val()
    yield "sensor", cq.Workplane("XY", origin=(0, 0, 2.10)).circle(.99).extrude(.08).val()
