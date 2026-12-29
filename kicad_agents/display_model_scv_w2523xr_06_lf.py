"""SCV-W2523XR-06-LF, drawing p. 1, empty and locked, hinge left."""
PART = "electronic_connector_sim_card_surface_mount_6_pin_hinged_morethanall_scv_w2523xr_06_lf"
PACKAGE = "scv_w2523xr_06_lf"
PAGE = 1
BOUNDS = [29.7, 17.2, 2.3]
MARKING = dict(policy="verified_literal", text="LOCK", rotation_degrees=270,
               maximum_width_mm=3.33, maximum_height_mm=.98, offset_x_mm=7.38, offset_y_mm=.54)
INK = ("plastic", [.056, .056, .061], .41)
MATERIALS = {"coating": ("plastic", [.021, .022, .025], .44),
             "ceramic": ("plastic", [.014, .015, .018], .45),
             "termination": ("metal", [.68, .68, .65], .30),
             "pin_indicator": ("metal", [.82, .55, .18], .28),
             "legends": INK}


def solids():
    import cadquery as cq

    def box(x, y, z, a, b, c):
        return cq.Workplane("XY", origin=(x, y, z)).box(a, b, c, centered=(True, True, False))

    base = box(-1.25, 0, .08, 22.50, 15.4, .54)
    lid = (cq.Workplane("XY", origin=(0, 0, 1.75))
           .ellipse(10.05, 7.4).extrude(.51)
           .union(box(-.1, 0, 1.75, 14.18, 15.4, .51)))
    for sign in (-1, 1):
        yield "ceramic", box(1.175, sign*8.11, .08, 27.35, .98, 1.05).edges("|Z").fillet(.15).val()
        yield "ceramic", box(12.425, sign*6.13, .08, 4.85, 3.03, 2.22).edges("|Z").fillet(.13).val()
        yield "ceramic", box(-13.675, sign*6.16, .08, 2.35, 2.92, 1.46).val()
        yield "ceramic", box(-13.67, sign*6.15, 1.45, 1.85, 2, .81).edges("|Y").fillet(.32).val()
        yield "ceramic", box(-1.00, sign*7.96, 1.13, 23.45, .64, 1.13).val()
        x = -3.35 if sign < 0 else 3.45
        lid = lid.cut(cq.Workplane("XY", origin=(x, .43, 1.6)).slot2D(9.4, 3., 90).extrude(.8))
        for y in (-3.81, -1.27, 1.27):
            base = base.cut(box(x+sign*2.14, y, 0, 6.85, 1.41, .79))
            section = [(x+sign*u, z) for u, z in [
                (-1.14, .72), (-.48, 1.22), (.46, 1.22), (5.20, .32),
                (5.20, .52), (.46, 1.42), (-.52, 1.42), (-1.14, .94)]]
            yield "pin_indicator", (cq.Workplane("XZ", origin=(0, y+.4, 0)).polyline(section)
                                    .close().extrude(.80).edges("|Y").fillet(.06).val())
            tail_x = -13.53 if sign < 0 else 10.50
            bridge = -10.36 if sign < 0 else 9.01
            span = 3.96 if sign < 0 else 1.16
            yield "termination", box(bridge, y, .11, span, .69, .31).val()
            yield "termination", box(tail_x, y, 0, 2.64, .80, .16).val()
        yield "legends", (cq.Workplane("XY", origin=(0, 0, 2.26))
                          .polyline([(sign*9.66, .54), (sign*8.31, 1.3), (sign*8.31, -.22)])
                          .close().extrude(.04).val())
    yield "ceramic", base.val()
    yield "coating", lid.edges(">Z").fillet(.05).val()
    yield "legends", (cq.Workplane("XY").text("OPEN", 1.16, .04, font="Arial", kind="bold")
                      .rotate((0, 0, 0), (0, 0, 1), -90).translate((-7.4, .54, 2.26)).val())
