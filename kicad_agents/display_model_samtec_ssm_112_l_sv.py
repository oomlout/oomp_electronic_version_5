"""Samtec SSM-112-L-SV, print DG fig. 1. Position 1 tail faces -Y."""
PART = "electronic_connector_header_2_54_mm_pitch_surface_mount_single_row_12_pin_socket_samtec_ssm_112_l_sv"
PACKAGE = "ssm_112_l_sv"
BOUNDS = [30.48, 4.6, 7.49]
PAGE = 1
MATERIALS = {"coating": ("plastic", [.016, .017, .020], .41),
             "termination": ("metal", [.67, .65, .61], .29),
             "pin_indicator": ("metal", [.84, .54, .18], .31)}


def solids():
    import cadquery as cq

    block = (cq.Workplane("XY", origin=(0, 0, .12))
             .box(30.48, 2.54, 7.37, centered=(True, True, False))
             .edges("|Z").fillet(.065).edges(">Z").fillet(.035))
    for i in range(-5, 6):
        x = i * 2.54
        divider = (cq.Workplane("XY", origin=(x, 0, 7.21)).rect(.24, 1.83)
                   .extrude(.4).edges("|Z").fillet(.11))
        block = block.cut(divider)
    for i in range(12):
        x = (i - 5.5) * 2.54
        slot = cq.Workplane("XY", origin=(x, 0, .05)).rect(1.06, 1.06).extrude(7.6)
        funnel = (cq.Workplane("XY", origin=(x, 0, 7.13)).rect(1.06, 1.06)
                  .workplane(offset=.38).rect(1.76, 1.76).loft())
        relief = cq.Workplane("XY", origin=(x, 0, 0)).rect(1.06, 2.8).extrude(.46)
        block = block.cut(slot).cut(funnel).cut(relief)
        side = -1 if i % 2 == 0 else 1
        foot = [(side*y, z) for y, z in [(.2, .82), (.2, .12), (.32, 0),
                (2.30, 0), (2.30, .2), (.5, .2), (.4, .30), (.4, .82)]]
        yield "termination", (cq.Workplane("YZ", origin=(x-.24, 0, 0))
                              .polyline(foot).close().extrude(.48).edges("|X").fillet(.05).val())
        for s in (-1, 1):
            leaf = [(s*y, z) for y, z in [(.30, .78), (.30, 3.95), (.22, 5.88),
                    (.36, 6.55), (.49, 6.51), (.37, 5.86), (.46, 3.95), (.46, .78)]]
            yield "pin_indicator", (cq.Workplane("YZ", origin=(x-.31, 0, 0))
                                    .polyline(leaf).close().extrude(.62).edges("|X").fillet(.035).val())
        yield "termination", cq.Workplane("XY").box(.12, .92, .48).translate((x+.36, 0, .89)).val()
    yield "coating", block.val()
