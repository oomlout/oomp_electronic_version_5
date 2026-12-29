"""4UCON 18666 A2. Seating plane z=0, shield stake row y=0."""
PART = "electronic_connector_usb_a_surface_mount_4_pin_right_angle_gold_4ucon_18666"
PACKAGE = "4ucon_18666"
BOUNDS = [15.70, 15.15, 11.35]
PAGE = 1
MATERIALS = {"termination": ("metal", [.68, .67, .64], .29),
             "ceramic": ("plastic", [.81, .79, .70], .32),
             "pin_indicator": ("metal", [.87, .57, .17], .25)}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h)

    def spring(x, z, a, b):
        return (cq.Workplane("XY", origin=(x, 0, z))
                .polyline([(-a, -3.0), (-b, -9.1), (b, -9.1), (a, -3.0)])
                .close().extrude(.33).edges("|Z").fillet(.21))

    shell = box(0, -3.45, 3.87, 13.14, 13.70, 6.06).edges("|Y").fillet(.45)
    shell = shell.cut(box(0, -3.45, 3.87, 12.50, 14, 5.12).edges("|Y").fillet(.19))
    for s in (-1, 1):
        x = 3.0*s
        for z in (.84, 6.57):
            opening = spring(x, z-.25, 1.74, 1.42).faces(">Z").wires().toPending().extrude(.74)
            shell = shell.cut(opening)
            leaf = spring(x, z, 1.46, .59)
            leaf = leaf.union(box(x, -3, z+.165, 2.50, .51, .33))
            yield "termination", leaf.cut(box(x, -8.17, z, .81, .65, 1)).val()
        shell = shell.cut(box(s*6.45, -5.57, 3.87, 1.27, 5.82, 2.45))
        yield "termination", box(s*6.39, -5.39, 3.87, .29, 5.68, 1.55).edges("|X").fillet(.21).val()
        yield "termination", box(s*6.82, -10.12, 3.87, .86, .36, 3.95).edges("|X").fillet(.14).val()
        yield "termination", box(0, -10.12, 3.99+s*3.155, 11.42, .36, .81).edges("|X").fillet(.14).val()
        leg = [(s*u, z) for u, z in [(6.25, 1.35), (6.57, 1.35), (6.57, .04),
               (7.85, -1.91), (7.85, -2.42), (6.58, -3.80), (6.34, -3.58),
               (7.53, -2.29), (7.53, -2.00), (6.25, -.06)]]
        stake = cq.Workplane("XZ", origin=(0, .66, 0)).polyline(leg).close().extrude(1.32)
        yield "termination", stake.edges("|Y and not <Z").fillet(.085).val()
    yield "termination", shell.val()
    yield "ceramic", box(0, 1.18, 3.87, 12.48, 4.44, 5.10).edges("|Y").fillet(.24).val()
    yield "ceramic", box(0, -5.32, 4.97, 11.42, 8.56, 1.90).edges("|Y").fillet(.18).val()
    for x in (-3.5, -1., 1., 3.5):
        reach = 7.59 if abs(x) > 2 else 6.66
        yield "pin_indicator", box(x, -1.04-reach/2, 3.85, 1.06, reach, .34).edges("|X").fillet(.12).val()
        path = [(2.62, 1.40), (2.91, 1.40), (2.91, .31), (4.85, .31),
                (4.85, 0), (2.62, 0)]
        tail = cq.Workplane("YZ", origin=(x-.325, 0, 0)).polyline(path).close().extrude(.65)
        yield "termination", tail.edges("|X").fillet(.09).val()
