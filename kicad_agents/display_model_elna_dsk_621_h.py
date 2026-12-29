"""ELNA DSK-621, H terminals. Positive foot on +Y, seat Z=0."""
PART = "electronic_capacitor_6_8_mm_diameter_2_1_mm_tall_supercapacitor_220_milli_farad_3_3_volt_elna_dsk_3r3h224u_hl"
PACKAGE = "dsk_621_h"
BOUNDS = [6.8, 11.7, 2.8]
PAGE = 3
MATERIALS = {"termination": ("metal", [.57, .56, .53], .34),
             "seal": ("plastic", [.032, .027, .022], .48),
             "weld": ("metal", [.32, .20, .103], .42)}


def solids():
    import cadquery as cq

    def disc(z, radius, height):
        return cq.Workplane("XY", origin=(0, 0, z)).circle(radius).extrude(height)

    yield "termination", disc(.55, 3.4, 1.79).edges().fillet(.35).val()
    yield "seal", disc(2.29, 2.93, .19).edges().fillet(.075).val()
    yield "termination", disc(2.44, 2.65, .21).edges().fillet(.09).val()
    rim = disc(2.29, 3.09, .14).cut(disc(2.28, 2.89, .21))
    yield "termination", rim.edges().fillet(.055).val()

    # Fold the underside terminal to the seating plane on the positive side.
    positive = [(0, .55), (4.9, .55), (4.9, .15), (5.85, .15), (5.85, 0),
                (4.75, 0), (4.75, .4), (0, .4)]
    negative = [(1.26, 2.8), (-4.85, 2.8), (-4.85, .15), (-5.85, .15),
                (-5.85, 0), (-4.70, 0), (-4.70, 2.65), (1.26, 2.65)]
    for outline, width in ((positive, 4.), (negative, 3.)):
        tab = (cq.Workplane("YZ", origin=(-width/2, 0, 0)).polyline(outline)
               .close().extrude(width).edges("|X").fillet(.055))
        if width == 3.:
            for y in (-1.34, .22):
                mark = cq.Workplane("XY", origin=(0, y, 2.739)).circle(.34).extrude(.10)
                tab = tab.cut(mark)
                ring = (cq.Workplane("XY", origin=(0, y, 2.739))
                        .circle(.305).circle(.178).extrude(.045))
                yield "weld", ring.edges().fillet(.015).val()
        yield "termination", tab.val()
