"""SparkFun PRT-27911. Sullins 10487 C mounting style, dimensions in mm."""
PART = "electronic_connector_header_2_54_mm_pitch_surface_mount_single_row_10_pin_socket_sparkfun_prt_27911"
PACKAGE = "sullins_10487_10_c"
BOUNDS = [25.60, 4.30, 7.50]
PAGE = 1
MATERIALS = {"coating": ("plastic", [.017, .018, .022], .43),
             "termination": ("metal", [.66, .57, .45], .30)}


def solids():
    import cadquery as cq
    count = 10
    pitch = 2.54
    centres = [((count - 1) / 2 - i) * pitch for i in range(count)]
    block = (cq.Workplane("XY", origin=(0, 0, .4))
             .box(pitch * count + .20, 2.50, 7.10, centered=(True, True, False))
             .edges("|Z").fillet(.065).edges(">Z").fillet(.035))
    for i, x in enumerate(centres):
        slot = (cq.Workplane("XY", origin=(x, 0, .30))
                .rect(.93, .95).extrude(7.35))
        funnel = (cq.Workplane("XY", origin=(x, 0, 7.05)).rect(.93, .95)
                  .workplane(offset=.47).rect(1.87, 1.89).loft())
        block = block.cut(slot).cut(funnel)
        side = -1 if i % 2 == 0 else 1
        foot = [(side*y, z) for y, z in [(.19, .82), (.19, .10), (.29, 0),
                (2.15, 0), (2.15, .25), (.52, .25), (.44, .33), (.44, .82)]]
        yield "termination", (cq.Workplane("YZ", origin=(x-.30, 0, 0))
                              .polyline(foot).close().extrude(.60).edges("|X").fillet(.045).val())
        for s in (-1, 1):
            leaf = [(s*y, z) for y, z in [(.29, .76), (.29, 3.95), (.16, 5.88),
                    (.33, 6.55), (.46, 6.51), (.31, 5.86), (.45, 3.95), (.45, .76)]]
            yield "termination", (cq.Workplane("YZ", origin=(x-.31, 0, 0))
                                  .polyline(leaf).close().extrude(.62).edges("|X").fillet(.035).val())
        yield "termination", cq.Workplane("XY").box(.12, .90, .48).translate((x+.36, 0, .89)).val()
    yield "coating", block.val()
