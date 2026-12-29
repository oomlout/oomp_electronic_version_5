"""B1034.FL45-00-015. Display pose with two 45 mm flying leads."""
from math import pi

PART = "electronic_motor_vibration_coin_10_mm_3_volt_yuesui_b1034_fl45_00_015"
PACKAGE = "b1034_fl45_00_015"
PAGE = 12
BOUNDS = [23.28, 30.35124, 3.55]
MATERIALS = {"can": ("metal", [.60, .58, .53], .36),
             "termination": ("metal", [.75, .73, .70], .32),
             "sticker": ("plastic", [.88, .84, .69], .51),
             "boot": ("plastic", [.12, .085, .042], .44),
             "red": ("plastic", [.61, .009, .018], .35),
             "blue": ("plastic", [.008, .053, .22], .35)}


def solids():
    import cadquery as cq

    # Put the can towards the left of the bounding box. Wires exit at -Y.
    x, y = -6.64, 1.55438

    def disc(z, r, h):
        return cq.Workplane("XY", origin=(x, y, z)).circle(r).extrude(h)

    yield "sticker", disc(0, 4.2, .15).val()
    yield "can", disc(.15, 4.86, .31).edges().fillet(.06).val()
    lid = disc(.46, 5., 3.09).edges(">Z").fillet(.38).edges("<Z").fillet(.13)
    dimple = cq.Workplane("XY", origin=(x, y, 4.25)).sphere(.86)
    yield "can", lid.cut(dimple).val()
    boot = cq.Workplane("XY", origin=(x, y-5.5, .15)).rect(3.25, 3.).extrude(1.74)
    yield "boot", boot.edges("|Z").fillet(.47).edges(">Z").fillet(.53).cut(disc(.15, 5, 3.4)).val()

    # A semicircle plus a straight insulated section and 6 mm of tinned wire.
    for role, radius in (("red", 9.34), ("blue", 7.76)):
        cx, cy, z = x+8.55, y-7, .88
        end = cy + 39 - pi*radius
        diag = radius / 2**.5
        path = (cq.Workplane("XY", origin=(0, 0, z)).moveTo(cx-radius, cy)
                .threePointArc((cx-diag, cy-diag), (cx, cy-radius))
                .threePointArc((cx+diag, cy-diag), (cx+radius, cy)).lineTo(cx+radius, end))
        sleeve = cq.Workplane("XZ", origin=(cx-radius, cy, z)).circle(.39).sweep(path, clean=False)
        yield role, sleeve.val()
        tip = cq.Workplane("XZ", origin=(cx+radius, end, z)).circle(.105).extrude(-6)
        yield "termination", tip.val()
