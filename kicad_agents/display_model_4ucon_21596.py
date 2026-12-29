"""4UCON 21596. Seating face Z=0, aperture faces +Y."""
PART = "electronic_connector_atx_5_08_mm_4_pin_through_hole_right_angle_4ucon_21596"
PACKAGE = "21596"
BOUNDS = [23.5, 13., 12.3]
PAGE = 1
MATERIALS = {"coating": ("plastic", [.84, .82, .76], .37),
             "termination": ("metal", [.76, .74, .69], .235)}


def solids():
    import cadquery as cq

    def box(x, y, z, dx, dy, dz):
        return cq.Workplane("XY").box(dx, dy, dz).translate((x, y, z))

    face = cq.Workplane("XZ", origin=(0, 12.4, 0))
    bore = [(-10.75, 7.35), (10.75, 7.35), (10.75, 2.55),
            (9.25, 1.05), (-9.25, 1.05), (-10.75, 2.55)]
    case = box(0, 6.1, 4.2, 23.5, 12.2, 8.4).edges().fillet(.09)
    case = case.cut(face.polyline(bore).close().extrude(10.1))
    yield "coating", case.edges(">Y").chamfer(.065).val()
    for s in (-1, 1):
        peg = cq.Workplane("XY", origin=(s*10.25, 2.54, 0)).circle(1).extrude(-3.7)
        yield "coating", peg.edges("<Z").chamfer(.22).val()
        hook = cq.Workplane("YZ", origin=(s*5 - 1.475, 0, 0))
        profile = [(9.4, 0), (9.4, -3.9), (10.7, -3.9),
                   (11.9, -2), (11.33, -2), (11.33, 0)]
        yield "coating", hook.polyline(profile).close().extrude(2.95).val()
        for x in (s*2.54, s*7.62):
            pin = cq.Workplane("XZ", origin=(x, 11.4, 4.2)).circle(1.05).extrude(10.5)
            yield "termination", pin.edges(">Y").chamfer(.72).val()
            leg = box(x, -.4, .69, 1.45, .8, 8.58).edges("<Z").chamfer(.2)
            yield "termination", leg.union(box(x, .52, 4.2, 1.45, 1.64, 1.56)).val()
