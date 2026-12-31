"""MAX7456EUI+ display model. Maxim Integrated MAX7456. Ordering p. 1, operating range pp. 2–3, terminals p. 9, grounding p. 42, package drawing 21-0108 Rev. F and U28E-5 p. 43."""
PART = "electronic_ic_interface_video_on_screen_display_tssop_28_ep_maxim_integrated_max7456eui_plus"
PACKAGE = "maxim_max7456_u28e"
BOUNDS = [6.4, 9.7, 1.0]
PAGE = 43
MATERIALS = {"coating": ("plastic", [.022, .021, .021], .38),
             "termination": ("metal", [.68, .67, .63], .30)}
MATERIALS["pin_indicator"] = ("plastic", [.12, .115, .11], .40)


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h, radius):
        return (cq.Workplane("XY").box(w, d, h).edges().fillet(radius)
                .translate((x, y, z + h/2)).val())

    def disc(x, y, z, radius, depth):
        return cq.Workplane("XY", origin=(x, y, z)).circle(radius).extrude(depth).val()


    yield "coating", box(0, 0, .10, 4.40, 9.70, .90, .105)
    yield "pin_indicator", disc(-1.28, 3.80, .998, .50, .002)
    yield "termination", box(0, 0, 0, 3., 5.50, .17, .024)
    # Nominal 0.60 mm flat toes and 0.65 mm pitch, drawing 21-0108.
    path = [(2.07, .615), (2.43, .615), (2.60, .14), (3.20, .14),
            (3.20, 0), (2.50, 0), (2.33, .475), (2.07, .475)]
    for side in (-1, 1):
        for index in range(14):
            centre = .65*(index-6.5)
            lead = (cq.Workplane("XZ", origin=(0, centre+.12, 0))
                    .polyline([(x*side, z) for x, z in path]).close()
                    .extrude(.24).edges("|Y").fillet(.045))
            yield "termination", lead.val()
