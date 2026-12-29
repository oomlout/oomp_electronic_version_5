"""SparkFun COM-08720. On Shine 5.2 mm square switch, top view in mm."""
PART = "electronic_switch_tactile_surface_mount_sparkfun_com_08720"
PACKAGE = "sparkfun_com_08720"
BOUNDS = [6.4, 5.2, 1.6]
PAGE = 1
MATERIALS = {
    "ceramic": ("plastic", [.016, .015, .019], .42),
    "coating": ("metal", [.54, .53, .49], .32),
    "termination": ("metal", [.69, .67, .63], .31),
    "pin_indicator": ("metal", [.83, .59, .14], .29),
}


def solids():
    import cadquery as cq

    def octagon(half, side, z):
        return cq.Workplane("XY", origin=(0, 0, z)).polyline([
            (half, side), (side, half), (-side, half), (-half, side),
            (-half, -side), (-side, -half), (side, -half), (half, -side)]).close()

    base = octagon(2.52, 1.44, .04).extrude(.64)
    yield "ceramic", base.edges("|Z").fillet(.12).val()
    cover = octagon(2.60, 1.21, .68).extrude(.12)
    yield "coating", cover.edges("|Z").fillet(.08).faces(">Z").workplane().hole(2.34).val()
    collar = octagon(1.99, .84, .80).extrude(.40, taper=29)
    collar = collar.edges(">Z").fillet(.08).faces(">Z").workplane().hole(2.34)
    yield "coating", collar.val()
    stem = cq.Workplane("XY", origin=(0, 0, .68)).circle(1.1).extrude(.92)
    yield "pin_indicator", stem.edges(">Z").fillet(.055).val()
    for sign in (-1, 1):
        for axis in (0, 90):
            fold = cq.Workplane("XY").box(.08, 1.80, .43).translate((sign*2.56, 0, .47))
            yield "coating", fold.rotate((0, 0, 0), (0, 0, 1), axis).val()
        for side in (-1, 1):
            profile = [(sign*x, z) for x, z in [
                (1.94, .29), (2.60, .29), (2.91, .105), (3.2, .105),
                (3.2, 0), (2.88, 0), (2.57, .18), (1.94, .18)]]
            lead = cq.Workplane("XZ", origin=(0, side*1.85 + .25, 0))
            yield "termination", lead.polyline(profile).close().extrude(.50).edges("|Y").fillet(.026).val()
