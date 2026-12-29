"""4UCON 15765 B1. Shield stakes at Y=0, socket opens toward -Y."""
PART = "electronic_connector_usb_b_through_hole_4_pin_right_angle_gold_4ucon_15765"
PACKAGE = "4ucon_15765"
BOUNDS = [14.60, 16.40, 14.]
PAGE = 1
MATERIALS = {"termination": ("metal", [.66, .66, .64], .28),
             "ceramic": ("plastic", [.87, .84, .76], .31),
             "pin_indicator": ("metal", [.87, .57, .17], .25)}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h)

    # Keyed entry with the two upper corners clipped, unlike a Type-A port.
    aperture = [(-4.225, 1.7), (-4.225, 7.55), (-2.8, 8.98),
                (2.8, 8.98), (4.225, 7.55), (4.225, 1.7)]
    opening = (cq.Workplane("XZ", origin=(0, .4, 0)).polyline(aperture)
               .close().extrude(11).edges("|Y").fillet(.34))
    shell = box(0, -2.10, 5.425, 12.04, 16.4, 10.85).edges("|Y").fillet(.42)
    shell = shell.cut(opening).cut(box(0, 2.1, .1, 10.58, 7.8, 1.5))
    shell = shell.cut(box(0, 1.8, 10.85, 12.2, .10, .14))
    for side in (-1, 1):
        shell = shell.cut(box(5.98*side, -.85, 5.36, .3, 13.8, .085))
        for z in (2.18, 8.67):
            shell = shell.cut(box(6*side, .15, z, .5, 1.44, 1.42).edges("|X").fillet(.11))
        # Bent spring stakes at the free, pre-insertion span.
        leg = [(side*x, z) for x, z in [(5.77, .72), (6.02, .72), (6.02, .02),
               (7.3, -1.64), (7.3, -2.05), (6.4, -3.15), (6.19, -2.98),
               (7.02, -1.96), (7.02, -1.73), (5.77, -.10)]]
        stake = cq.Workplane("XZ", origin=(0, .68, 0)).polyline(leg).close().extrude(1.36)
        yield "termination", stake.val()
        yield "termination", box(4.12*side, -6.15, 5.35, .48, 7.90, 2.38).edges("|Z").fillet(.21).val()
    yield "termination", shell.edges("<Y").fillet(.055).val()
    yield "ceramic", box(0, 2.63, 4.71, 10.4, 5.80, 9.31).edges("|Y").fillet(.36).val()
    yield "ceramic", box(0, -4.75, 5.34, 5.25, 9.4, 2.97).edges().fillet(.21).val()
    for x in (-1.25, 1.25):
        for y, z in [(4.71, 6.94), (2.71, 3.74)]:
            tail = box(x, y, -1.29, .60, .32, 3.62).faces("<Z").edges().chamfer(.085)
            yield "termination", tail.val()
            finger = box(x, -4.98, z, .64, 8.92, .34).edges("|X").fillet(.15)
            yield "pin_indicator", finger.val()
