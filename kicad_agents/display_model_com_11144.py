"""SparkFun COM-11144, JP-611 layout. Axis X, panel side at -X."""
PART = "electronic_connector_audio_jack_6_35_mm_trs_triple_switch_right_angle_sparkfun_com_11144"
PACKAGE = "jp_611"
MPN = "COM-11144"
REVIEWED_FOOTPRINT = "OOMP_Custom:" + PART
ONLINE_DRAWING = "https://cdn.sparkfun.com/datasheets/Components/General/JP-611%20DD.jpg"
BOUNDS = [33., 15.5, 16.1]
MATERIALS = {"coating": ("plastic", [.014, .015, .019], .39),
             "termination": ("metal", [.72, .70, .63], .27)}


def solids():
    import cadquery as cq

    def tube(x, r, length):
        return cq.Workplane("YZ", origin=(x, 0, 6.4)).circle(r).extrude(length)

    bore = tube(-10, 3.2, 35)
    for x in (0, 6.3, 12.6, 18.9):
        frame = (cq.Workplane("XY", origin=(x, -1.3, 0))
                 .box(2.1, 15.5, 12.8, centered=(False, True, False))
                 .edges("|X").fillet(.55).edges("|Z").fillet(.08))
        yield "coating", frame.cut(bore).val()
    yield "coating", (cq.Workplane("XY").box(18.4, 14, 1.3)
                      .translate((10.5, -1.3, 1.25)).val())
    for y in [-6.6, 4.]:
        yield "coating", (cq.Workplane("XY", origin=(7.4, y, -2.7)).circle(.88)
                          .extrude(3.6).edges("<Z").fillet(.23).val())
    rear = (cq.Workplane("YZ", origin=(21, 0, 6.4)).circle(4.65)
            .workplane(offset=3).circle(3).loft())
    yield "coating", rear.cut(tube(20.9, 2.54, 3.4)).val()
    yield "coating", tube(-9, 5.02, 9).edges("<X").fillet(.18).cut(bore).val()
    for i in range(9):
        rib = (cq.Workplane("XY").polyline([(-.33, 4.99), (-.05, 5.5),
               (.06, 5.5), (.33, 4.99)]).close().revolve(360, (0, 0), (1, 0)))
        yield "coating", rib.translate((-8.32+i, 0, 6.4)).val()
    # Loose panel washer and nut excluded from the bare socket envelope.
    for x in (4.2, 10.5, 16.8):
        for y in (-6.95, 4.35):
            tab = (cq.Workplane("XY", origin=(x, y, -3.3)).rect(1.1, .36)
                   .extrude(8.8).edges("|Y").fillet(.17))
            yield "termination", tab.val()
        leaf = [(-7.13, 4.4), (-7.13, 7.5), (-5.1, 10.4),
                (2.6, 11.74), (4.53, 10.32), (4.53, 4.5),
                (4.17, 4.5), (4.17, 10.12), (2.5, 11.35),
                (-4.94, 10.06), (-6.77, 7.38), (-6.77, 4.4)]
        band = (cq.Workplane("YZ", origin=(x-1.63, 0, 0)).polyline(leaf)
                .close().extrude(3.26).edges("|X").fillet(.12))
        # Insulated gap between the two separate spring stampings.
        split = cq.Workplane("XY").box(4, .12, 4).translate((x, 2.9, 11))
        for half in band.cut(split).solids().vals():
            yield "termination", half
