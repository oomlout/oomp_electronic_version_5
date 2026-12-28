"""UDE RB1111-00 p. 1. Plug faces -Y. Both shell stakes share SH."""
PART = "electronic_connector_rj45_8p8c_through_hole_right_angle_magnetics_gold_flash_ude_rb1_125bag1a"
PACKAGE = "rb1_125bag1a"
BOUNDS = [17.75, 21.78, 17.70]
PAGE = 2
MARKING = dict(policy="verified_literal", text="UDE", physical_aspect=True,
               maximum_width_mm=10., maximum_height_mm=3.25, rotation_degrees=90)
INK = ("metal", [.34, .34, .33], .37)
MATERIALS = {
    "coating": ("metal", [.57, .56, .54], .25),
    "ceramic": ("plastic", [.010, .012, .014], .38),
    "termination": ("metal", [.68, .66, .62], .32),
    "pin_indicator": ("metal", [.85, .54, .15], .18),
    "green": ("lens", [.047, .33, .078], .18),
    "yellow": ("lens", [.78, .43, .039], .18),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    # 3.35 mm board lock below PCB and 0.35 mm housing standoff.
    case = box(0, 0, 3.7, 15.75, 21.78, 13.).edges("|Y").fillet(.24)
    pocket = box(0, -.26, 3.90, 15.35, 21.90, 12.60)
    shell = case.cut(pocket)
    liner = box(0, -.10, 3.9, 15.35, 21.58, 12.6)
    for width, bottom, top in ((11.80, 7.15, 14.35), (6.6, 5.7, 7.3), (4.2, 4.25, 5.9)):
        liner = liner.cut(box(0, -4.48, bottom, width, 13.15, top-bottom))
    for sign, colour in ((-1, "green"), (1, "yellow")):
        lamp = box(sign*5.15, -9.89, 4.45, 3.1, 2., 2.2).edges("|Y").fillet(.14)
        liner = liner.cut(lamp)
        yield colour, lamp.val()
        # Spring strips, simplified arc and return.
        strip = (cq.Workplane("YZ", origin=(-.53, 0, 0)).moveTo(-10.87, 0)
                 .threePointArc((-7.87, 1.), (-4.87, 0)).lineTo(-4.87, -.18)
                 .threePointArc((-7.87, .82), (-10.87, -.18)).close().extrude(1.06))
        yield "termination", strip.translate((sign*4., 0, 16.70)).val()
        for z in (7., 12.2):
            spring = strip.rotate((0, 0, 0), (0, 1, 0), sign*90)
            yield "termination", spring.translate((sign*7.875, 0, z)).val()
        yield "termination", box(sign*7.775, 3.05, 0, .2, 1.20, 3.7).val()
        lock = cq.Workplane("XY", origin=(sign*5.715, 0, 0)).circle(1.575).extrude(3.9)
        yield "ceramic", lock.cut(box(sign*5.715, 0, 0, .55, 4., 3.1)).val()
        for x, y in ((3.785, -3.38 if sign < 0 else -4.90), (6.325, -4.90 if sign < 0 else -3.38)):
            yield "termination", box(sign*x, y, .15, .5, .30, 3.75).val()
    yield "coating", shell.val()
    yield "ceramic", liner.val()
    for n in range(8):
        x = (n-3.5)*1.02
        finger = (cq.Workplane("YZ", origin=(x-.225, 0, 0))
                  .polyline([(-9.8, 14.35), (-3., 11.85), (-3., 12.17), (-8.95, 14.35)])
                  .close().extrude(.45))
        yield "pin_indicator", finger.val()
        yield "termination", box((n-3.5)*1.27, 8.89 if n%2 else 6.35, .15, .45, .35, 3.75).val()
