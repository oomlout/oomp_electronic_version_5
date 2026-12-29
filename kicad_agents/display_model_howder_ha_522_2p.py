"""HOWDER HA-522, upright latch display approximation from supplier section."""
MATERIALS = {"coating": ("plastic", [.044, .049, .057], .46),
             "handle": ("plastic", [.92, .90, .84], .37),
             "termination": ("metal", [.73, .72, .69], .25)}


def latch_solids(poles):
    import cadquery as cq

    def block(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h)

    for i in range(poles):
        x = (i - (poles - 1) / 2) * 5
        shell = (cq.Workplane("YZ", origin=(x-2.5, 0, 0))
                 .polyline([(-6.625, .92), (6.625, .92), (6.625, 8.53), (3.7, 11.4),
                            (-5.35, 11.4), (-6.625, 10.)]).close().extrude(5.))
        opening = (cq.Workplane("XZ", origin=(x, -6.725, 5.45)).rect(3.65, 4.35)
                   .workplane(offset=-1.13).rect(2.85, 3.12).loft())
        slot = block(x, -1.46, 5.45, 2.84, 9., 3.10)
        recess = block(x, -3.28, 10.8, 3.5, 4.02, 2.62)
        yield "coating", (shell.edges("|Z").fillet(.067)
                          .cut(opening).cut(slot).cut(recess).val())
        for y in (-5.645, 5.645):
            yield "coating", block(x, y, .46, 4.96, 1.96, .92).val()
        lever = (cq.Workplane("YZ", origin=(x-1.55, 0, 0))
                 .polyline([(-4.97, 9.5), (-4.97, 18.9), (-3.48, 18.9),
                            (-1.6, 11.35), (-1.6, 9.5)]).close().extrude(3.1))
        yield "handle", lever.edges().fillet(.145).val()
        pin = block(x, -.325, -1.29, 1.2, .50, 4.42)
        yield "termination", pin.edges("|Y and <Z").fillet(.49).val()
        spring = (cq.Workplane("YZ", origin=(x-1., 0, 0))
                  .polyline([(-4.5, 4.42), (2.6, 4.53), (2.6, 6.43), (-4.5, 6.75),
                             (-4.4, 6.5), (2.34, 6.14), (2.34, 4.82), (-4.4, 4.68)])
                  .close().extrude(2.))
        yield "termination", spring.val()
    for side in (-1, 1):
        yield "coating", block(side*(2.5*poles+.05), 0., 4.76, .1, 13.20, 7.5).edges("|X").fillet(.3).val()

PART = "electronic_connector_terminal_block_5_mm_through_hole_2_pin_right_angle_latch_howder_ha_522_2p"
PACKAGE = "ha_522_2p"
BOUNDS = [10.20, 13.25, 22.40]
PAGE = 1


def solids():
    yield from latch_solids(2)
