"""MIKROE-5210. SMD STEP coordinates relative to the rail centre and moulding base."""
PART = "electronic_connector_mikrobus_2_54_mm_pitch_surface_mount_vertical_16_pin_black_mikroelektronika_mikroe_5210"
PACKAGE = "mikrobus_host_smd_8gen"
PAGE = 1
BOUNDS = [27.46, 22.894, 12.2]
MATERIALS = {"coating": ("plastic", [.018, .020, .025], .43),
             "termination": ("metal", [.68, .66, .62], .28),
             "contact": ("metal", [.66, .48, .20], .32),
             "legend": ("plastic", [.84, .84, .82], .42)}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h)

    def letters(origin, xdir, norm, label, size, align):
        plane = cq.Plane(origin, xDir=xdir, normal=norm)
        text = cq.Workplane(plane).text(label, size, .014, font="Arial",
                                       kind="bold", halign=align, combine=False)
        for solid in text.val().Solids():
            yield "legend", solid

    left = "AN RST CS SCK CIPO COPI +3.3V GND".split()
    right = "PWM INT RX TX SCL SDA +5V GND".split()
    for s, row in ((-1, left), (1, right)):
        rail = box(11.33*s, 0, 4.3, 2.74, 20.52, 8.4)
        for i, label in enumerate(row):
            y = 8.99 - i*2.54
            hole = (cq.Workplane("XY", origin=(11.43*s, y, 1.2)).rect(.8, .8)
                    .workplane(offset=6.8).rect(.8, .8).workplane(offset=.5).rect(1.8, 1.8)
                    .loft(ruled=True))
            rail = rail.cut(hole)
            yield "contact", box(11.43*s, y, 3.75, .77, .77, 5.1).val()
            toe = box(s*13.055, y, .075, 1.35, .76, .25).edges("|Z").fillet(.12)
            heel = box(s*12.72, y, .57, .25, .76, 1.04)
            yield "termination", toe.union(heel).val()
            yield from letters((12.7*s, y, 7.75), (0, 0, -s), (s, 0, 0), label,
                               1.68, "right" if s < 0 else "left")
        yield "coating", rail.val()
    for x, y in ((-12.10, -10.45), (11.089, -10.462)):
        peg = cq.Workplane("XY", origin=(x, y, -1.2)).circle(.6).extrude(1.4)
        yield "coating", peg.edges("<Z").chamfer(.2).val()

    brace = box(0, 7.76, 4.25, 19.92, 5., 3.5)
    yield "coating", brace.cut(box(0, 7.76, 4.7, 16.92, 2., 3.4)).val()
    front = (cq.Workplane("XY").polyline([(-12.7, -10.26), (-12.7, -12.62),
                                          (10.34, -12.62), (12.7, -10.26)]).close().extrude(11.))
    for s in (-1, 1):
        front = front.cut(box(s*5.9, -11.44, 9.25, 3.8, 3., 4.))
    yield "coating", front.cut(box(0, -11.44, 10.5, 8., 3., 1.)).val()
    yield from letters((-10.35, -12.62, 5.45), (0, 0, 1), (0, -1, 0), "click", 3., "center")
    logo = box(0, -12.627, 5.4, 5.4, .014, .21)
    for i in range(-2, 3):
        z = 7.15 if i % 2 else 3.65
        disc = cq.Workplane("XZ", origin=(i*1.35, -12.62, z)).circle(.61).extrude(.014)
        logo = logo.union(box(i*1.35, -12.627, (5.4+z)/2, .21, .014, 1.75)).union(disc)
    yield "legend", logo.val()
