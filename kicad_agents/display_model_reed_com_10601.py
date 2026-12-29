"""SparkFun COM-10601, pictured Soway version formed to suit the board holes."""
PART = "electronic_switch_reed_spst_normally_open_through_hole_sparkfun_com_10601"
PACKAGE = "reed_insulated"
MPN = "COM-10601"
REVIEWED_FOOTPRINT = "OOMP_Custom:" + PART
ONLINE_DRAWING = "https://cdn.sparkfun.com/datasheets/Dev/LilyPad/RS-01C.jpg"
BOUNDS = [18.28, 3.3, 7.4]
MATERIALS = {"coating": ("plastic", [.019, .019, .023], .43),
             "termination": ("metal", [.68, .67, .65], .28)}


def solids():
    import cadquery as cq

    housing = cq.Workplane("XY").box(15.1, 3.3, 4.4).translate((0, 0, 2.2)).edges().fillet(.18)
    recess = cq.Workplane("XY").box(10.5, 2.7, .3).edges("|Z").fillet(.20).translate((0, 0, 4.4))
    yield "coating", housing.cut(recess).val()
    for s in (-1, 1):
        yield "termination", cq.Solid.makeCylinder(.25, .74, (s*7.55, 0, 1.83), (s, 0, 0))
        arc = cq.Workplane("XY", origin=(s*8.29, 0, 1.23)).center(s*.6, 0).circle(.25)
        yield "termination", arc.revolve(90, (-s*.6, 0), (-s*.6, -s)).val()
        yield "termination", cq.Solid.makeCylinder(.25, 4.23, (s*8.89, 0, -3))
