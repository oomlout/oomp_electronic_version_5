"""Toptek MTS-102-C3, p. 3. Display only, facing negative model Y."""
PART = "electronic_switch_toggle_spdt_through_hole_right_angle_on_on_toptek_mts_102_c3"
PACKAGE = "toptek_mts_102_c3"
PAGE = 3
BOUNDS = [13.2, 27.75, 10.60]
MATERIALS = {
    "body": ("plastic", [.004, .167, .354], .31),
    "plate": ("metal", [.56, .57, .53], .33),
    "lever": ("metal", [.77, .76, .72], .20),
    "termination": ("metal", [.55, .50, .42], .34),
    "seal": ("plastic", [.121, .031, .016], .42),
    "pivot": ("plastic", [.018, .018, .016], .47),
}


def solids():
    import cadquery as cq

    def box(x, y, z, a, b, c):
        return cq.Workplane("XY", origin=(x, y, z)).box(a, b, c)

    def front(y):
        return cq.Workplane("XZ", origin=(0, -y, 3.95))

    # Rear moulding follows RedBoard Edge F.Fab. Metal wrap flush with side walls.
    body = box(0, -8.765, 3.95, 13.20, 9.91, 7.9).edges().fillet(.30)
    for x in (-6.56, 6.56):
        body = body.cut(box(x, -10.96, 3.95, .46, 6.34, 8.4))
        clip = box(x * (6.46 / 6.56), -10.85, 3.95, .28, 5.82, 7.75)
        yield "plate", clip.edges("|X").fillet(.25).edges("|Y").fillet(.06).val()
    yield "body", body.val()
    yield "plate", box(0, -13.97, 3.95, 13.2, .5, 7.9).edges("|Y").fillet(.40).edges("|X").fillet(.09).val()
    for x in (-2.5, 2.5):
        yield "plate", box(x, -13.97, -1.27, 1.2, .5, 2.86).edges("|Y").fillet(.15).val()

    # Formed contacts, 1.2 x 0.8 mm, at the original board's +1.27 KiCad Y.
    for x in (-4.7, 0., 4.7):
        contact = (cq.Workplane("YZ", origin=(x - .4, 0, 0))
                   .moveTo(-.67, -2.7).lineTo(-.67, 2.85)
                   .threePointArc((-1.13863, 3.98137), (-2.27, 4.45))
                   .lineTo(-4., 4.45).lineTo(-4., 3.25).lineTo(-2.27, 3.25)
                   .threePointArc((-1.98716, 3.13284), (-1.87, 2.85))
                   .lineTo(-1.87, -2.7).close().extrude(.8))
        yield "termination", contact.edges().fillet(.065).val()
        seal = cq.Workplane("XZ", origin=(x, -3.41, 3.85)).circle(1.2).extrude(.45)
        yield "seal", seal.edges("<Y or >Y").fillet(.15).val()

    # Short C handle on its drawing axis for scale. This is a two-position switch.
    bush = front(14.22).circle(3.).circle(1.83).extrude(7.30)
    yield "plate", bush.edges("<Y").chamfer(.42).val()
    yield "pivot", front(20.65).circle(1.83).extrude(.28).val()
    stem = cq.Solid.makeCone(.97, 1.5, 6.12, (0, -20.93, 3.95), (0, -1, 0))
    end = front(27.05).circle(1.5).extrude(1.37).edges("<Y").fillet(1.15)
    yield "lever", end.union(stem).val()
