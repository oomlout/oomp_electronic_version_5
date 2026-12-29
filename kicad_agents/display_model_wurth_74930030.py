"""74930030 WE-STST. Manufacturer p1 and the 2021 pin-one change notice."""
PART = "electronic_transformer_signal_4_7_mm_x_3_22_mm_1_to_1_wurth_elektronik_74930030"
PACKAGE = "wurth_74930030"
BOUNDS = [4.70, 3.22, 2.90]
PAGE = 1
MATERIALS = {"ferrite": ("plastic", [.023, .024, .028], .50),
             "winding": ("metal", [.37, .109, .046], .34),
             "dot": ("plastic", [.49, .50, .51], .47),
             "termination": ("metal", [.73, .72, .69], .28)}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h, radius):
        body = cq.Workplane("XY").box(w, d, h).translate((x, y, z + h/2))
        return body.edges('|Z').fillet(radius).edges('not |Z').chamfer(radius * .45).val()

    yield "ferrite", box(0, 0, 1.845, 4.70, 3.22, 1.05, .035)
    yield "dot", cq.Workplane("XY", origin=(-1.83, -1.11, 2.895)).circle(.18).extrude(.005).val()
    for x in (-1.84, 1.84):
        yield "ferrite", box(x, 0, .15, 1.02, 3.22, 1.695, .035)
    yield "ferrite", box(0, 0, .37, 2.68, 2.16, 1.20, .10)
    # Ridges illustrate the wire surface only. Actual turn count unspecified.
    for i in range(30):
        band = cq.Workplane("XY").box(.088, 2.56, 1.59).translate(((i-14.5)*.088, 0, .985))
        yield "winding", band.edges("|X").fillet(.27).edges("not |X").chamfer(.017).val()
    for x, y, w, d in [(-1.84, -1.33, 1.02, .56), (-1.975, -.68, .75, .40),
                       (-2.215, 1.33, .27, .56), (-1.54, 1.33, .42, .56),
                       (1.84, -1.33, 1.02, .56), (1.975, .68, .75, .40),
                       (1.84, 1.33, 1.02, .56)]:
        yield "termination", box(x, y, 0, w, d, .16, .021)
