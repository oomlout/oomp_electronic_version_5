"""MPD BC9VPC H. Empty cradle, PCB seating plane at 5.08. Display only."""
PART = "electronic_battery_holder_pp3_through_hole_leaf_contact_memory_protection_devices_bc9vpc"
PACKAGE = "mpd_bc9vpc"
PAGE = 1
BOUNDS = [55.12, 30.12, 26.54]
STUDIO_TURN = True  # Look into the open side of the positive-X leaf contacts.
MATERIALS = {"shell": ("plastic", [.035, .038, .043], .42),
             "termination": ("metal", [.65, .65, .64], .28)}


def solids():
    import cadquery as cq

    def block(x, y, z, a, b, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(a, b, h, centered=(True, True, False))

    def disc(x, y, z, r, h):
        return cq.Workplane("XY", origin=(x, y, z)).circle(r).extrude(h)

    tray = block(-2.16, 0, 6.35, 50.4, 30.12, 2.4)
    tray = tray.union(block(25.4, 0, 5.08, 4.72, 24.51, 3.67))
    tray = tray.union(block(-24.16, 0, 5.08, 6.4, 30.12, 1.27))
    tray = tray.union(block(-26.46, 0, 8.75, 1.8, 9.8, 15.76))
    tray = tray.union(block(26.95, 0, 8.75, 1.62, 24.51, 17.79))
    for s in (-1, 1):
        tray = tray.union(block(-21.9, s*14.18, 8.75, 10.8, 1.76, 15.76))
        tray = tray.union(block(11.88, s*14.18, 8.75, 22.32, 1.76, 17.79))
        tray = tray.union(block(24.62, s*11.4, 8.75, 3.32, 1.7, 17.79))
        tray = tray.union(block(23.7, s*1.8, 8.75, 5.2, 1.55, 17.79))
        tray = tray.cut(block(0. if s > 0 else 9.45, s*10.52, 6., 10.6, 3.64, 4.))
    for x, y in ((-13.49, 11.25), (13.38, 11.25), (0., -11.25)):
        tray = tray.union(disc(x, y, 5.08, 2.8, 1.27))
        tray = tray.cut(disc(x, y, 4., 1.145, 5.)).cut(disc(x, y, 7.74, 2.285, 2.))
    for y in (6.51, -6.44):
        tray = tray.cut(block(25.67, y, 4., .72, 1.95, 6.))
        yield "termination", block(25.67, y, 0, .46, 1.7, 10.).val()
        leaf = (cq.Workplane("XZ", origin=(0, y+2.35, 0))
                .polyline([(25.9, 9.), (25.9, 24.5), (24.8, 24.5), (21.5, 18.),
                           (22.6, 13.), (22.95, 13.1), (21.91, 17.94),
                           (25.0, 24.1), (25.45, 24.1), (25.45, 9.)])
                .close().extrude(4.7))
        yield "termination", leaf.val()
        yield "shell", disc(17.1, y, 8.75, 1.68, .22).cut(disc(17.1, y, 8.7, 1.5, .4)).val()
        yield "shell", block(17.1, y, 8.75, 2., .24, .2).val()
        if y > 0:
            yield "shell", block(17.1, y, 8.75, .24, 2., .2).val()
    yield "shell", tray.val()
    label = cq.Workplane("XY", origin=(-4, 0, 8.75)).text("M.P.D.  BC9VPC", 3., .18, combine=False)
    for glyph in label.val().Solids():
        yield "shell", glyph
