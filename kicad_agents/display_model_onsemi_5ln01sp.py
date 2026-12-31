"""5LN01SP display model. ON Semiconductor EN6559C, March 2014, PDF p. 1 SC-72 SPA case 7524-007, 500-piece bag order, YB front marking and S-D-G leadout. Page 2 electrical ratings. Obsolete per DigiKey."""
PART = "electronic_transistor_sc_72_mosfet_n_channel_enhancement_mode_50_volt_onsemi_5ln01sp"
PACKAGE = "onsemi_5ln01sp"
BOUNDS = [4.0, 2.2, 18.0]
PAGE = 1
MATERIALS = {"coating": ("plastic", [.022, .021, .021], .38),
             "termination": ("metal", [.68, .67, .63], .30)}
MATERIALS["legend"] = ("plastic", [.51, .49, .45], .49)


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h, radius):
        return (cq.Workplane("XY").box(w, d, h).edges().fillet(radius)
                .translate((x, y, z + h/2)).val())

    def disc(x, y, z, radius, depth):
        return cq.Workplane("XY", origin=(x, y, z)).circle(radius).extrude(depth).val()


    # Leads are full length before any board-specific forming.
    outline = [(-1.95, .90), (1.95, .90), (2., .20), (1.90, -.50),
               (1.50, -1.297), (-1.50, -1.297), (-1.90, -.50), (-2., .20)]
    yield "coating", (cq.Workplane("XY", origin=(0, 0, 15.)).polyline(outline)
                      .close().extrude(3.).edges("#Z").fillet(.025).val())
    for x in (-1.30, 0, 1.30):
        yield "termination", box(x, 0, 0, .40, .40, 15.04, .025)
        yield "termination", box(x, 0, 13.20, .50, .40, .60, .018)
    face = cq.Workplane("XZ", origin=(0, -1.297, 17.00))
    letters = face.text("YB", .91, .003, font="Arial", combine=False).val().Solids()
    if len(letters) != 2:
        raise ValueError("Inspect YB front legend")
    for letter in letters:
        yield "legend", letter
