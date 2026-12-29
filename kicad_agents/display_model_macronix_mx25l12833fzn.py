"""Macronix PM2517 p. 88. Display model with illustrative index and edge detail."""
PART = "electronic_ic_memory_serial_flash_128_megabit_wson_8_macronix_mx25l12833fzni_10g"
PACKAGE = "macronix_mx25l12833fzn"
PAGE = 88
BOUNDS = [6., 5., .75]
MATERIALS = {"coating": ("plastic", [.022, .023, .024], .52),
             "index": ("plastic", [.21, .21, .20], .61),
             "termination": ("metal", [.68, .65, .61], .32)}


def solids():
    import cadquery as cq

    plane = cq.Workplane("XY")
    body = plane.box(6., 5., .73).translate((0, 0, .385)).edges("|Z").fillet(.055)
    for x in (-2.70, 2.70):
        for y in (-1.905, -.635, .635, 1.905):
            lead = (plane.box(.60, .40, .20).edges("|Z and " + (">X" if x < 0 else "<X"))
                    .fillet(.198).translate((x, y, .10)))
            body = body.cut(lead)
            yield "termination", lead.val()
    ep = plane.polyline([(-1.70, 1.68), (-1.38, 2.), (1.70, 2.), (1.70, -2.), (-1.70, -2.)]).close()
    yield "termination", ep.extrude(.02).val()
    dot = plane.center(-2.35, 1.4).circle(.125).extrude(.005).translate((0, 0, .745))
    yield "index", dot.val()
    yield "coating", body.cut(dot).val()
