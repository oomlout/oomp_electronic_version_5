"""OPSCO MINI-B top view, B/1 p. 4. Package corner mark at DIN."""
PART = "electronic_led_3535_rgb_sk6812_opsco_optoelectronics_sk6812mini_b_012"
PACKAGE = "sk6812mini_b_012"
PAGE = 4
BOUNDS = [3.7, 3.5, 1.1]
MATERIALS = {"coating": ("plastic", [.022, .018, .021], .43),
             "housing": ("plastic", [.93, .9, .84], .38),
             "resin": ("lens", [.95, .9, .82], .23),
             "termination": ("metal", [.78, .76, .70], .31),
             "die": ("plastic", [.25, .21, .17], .45),
             "emitter": ("metal", [.61, .52, .45], .47)}


def solids():
    import cadquery as cq

    def plane(z):
        return cq.Workplane("XY", origin=(0, 0, z))

    # The X coordinates below mirror the bottom view into the top view.
    for x, y, w, h in ((1.26, -.88, 1.08, .90), (.84, .72, 1.92, 1.24),
                       (-1.25, .685, 1.10, 1.31), (-.78, -.88, 2.04, .94)):
        land = plane(0).center(x, y).rect(w, h).extrude(.045)
        yield "termination", land.edges("|Z").fillet(.14).val()
    shell = plane(.045).rect(3.7, 3.5).extrude(1.025).edges("|Z").fillet(.035)
    aperture = (plane(.34).circle(1.38).workplane(offset=.76)
                .circle(1.57).loft(ruled=True))
    yield "housing", shell.cut(aperture).val()
    mask = (plane(1.07).polyline([(-1.78, -1.68), (1.40, -1.68), (1.78, -1.30),
                                  (1.78, 1.68), (-1.78, 1.68)]).close().extrude(.03))
    yield "coating", mask.cut(aperture).val()
    yield "die", plane(.34).center(0, -.50).rect(.76, .75).extrude(.12).val()
    for x in (-.6, 0, .6):
        yield "emitter", plane(.34).center(x, .55).rect(.24, .22).extrude(.10).val()
    yield "resin", plane(.96).circle(1.53).extrude(.12).edges(">Z").fillet(.02).val()
