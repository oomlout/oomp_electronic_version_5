"""LND 712 detector, drawing p. 2 and photograph p. 4. Bare pin without clip."""
PART = "electronic_sensor_geiger_mueller_tube_end_window_lnd_712"
PACKAGE = "lnd_712"
PAGE = 2
BOUNDS = [49.2, 15.1, 15.1]
MATERIALS = {
    "shell": ("metal", [.49, .44, .39], .24),
    "lip": ("metal", [.53, .53, .52], .25),
    "ceramic": ("plastic", [.10, .065, .046], .29),
    "termination": ("metal", [.62, .61, .59], .22),
    "mica": ("plastic", [.13, .094, .067], .28),
}


def solids():
    import cadquery as cq

    def cylinder(start, end, radius, y=0.):
        return cq.Workplane("YZ", origin=(start, y, 7.55)).circle(radius).extrude(end-start)

    # Preserve the cardinal points of the two rolled seams in the mesh.
    def rim(start, end, aperture=0.):
        side = cq.Workplane("XY").moveTo(start, aperture).lineTo(end, aperture)
        side = side.lineTo(end, 7.35).lineTo(end-.20, 7.55)
        side = side.lineTo(start+.20, 7.55).lineTo(start, 7.35).close()
        quarter = side.revolve(90, (0, 0), (1, 0))
        for angle in (0, 90, 180, 270):
            yield "lip", quarter.rotate((0, 0, 0), (1, 0, 0), angle).translate((0, 0, 7.55)).val()

    yield from rim(-16.2, -12.85)
    yield "shell", cylinder(-12.85, -11.1, 6.78).val()
    yield "shell", cylinder(-11.1, 21.0, 7.49).edges().fillet(.28).val()
    yield "shell", cylinder(21., 22.77, 6.82).val()
    yield from rim(22.77, 24.6, 4.55)
    yield "mica", cylinder(22.77, 24.09, 4.55).val()
    yield "ceramic", cylinder(-18.5, -16.2, 2.65).edges("<X").fillet(.72).val()
    yield "termination", cylinder(-24.6, -18.5, .48).val()
    yield "termination", cylinder(-21.55, -16.2, .33, 5.15).val()
