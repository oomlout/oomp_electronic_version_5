"""CFP3 per Nexperia Fig. 14. Cathode left with four stripes per C179430."""
PART = "electronic_diode_schottky_sod_123w_nexperia_pmeg4010er_115"
PACKAGE = "sod_123w"
BOUNDS = [3.5, 1.7, 1.]
PAGE = 2
MARKING = dict(policy="verified_literal", text="BD", physical_aspect=True,
               maximum_width_mm=.80, maximum_height_mm=.58, offset_x_mm=.12)
INK = ("plastic", [.30, .29, .28], .55)
MATERIALS = {
    "coating": ("plastic", [.020, .019, .023], .48),
    "termination": ("metal", [.72, .70, .69], .34),
    "pin_indicator": INK,
}


def solids():
    import cadquery as cq

    # Draft and break edges approximate. Flat ends extend .45 beyond body.
    cap = (cq.Workplane("XY", origin=(0, 0, .023)).rect(2.6, 1.7)
           .extrude(.14).faces(">Z").workplane().rect(2.6, 1.7)
           .extrude(.837, taper=6).edges(">Z").fillet(.024))
    for sign in (-1, 1):
        tab = cq.Workplane("XY", origin=(sign*1.35, 0, 0)).box(
            .8, .90, .16, centered=(True, True, False)).edges("|Z").fillet(.014)
        cap = cap.cut(tab)
        yield "termination", tab.val()
    yield "coating", cap.val()
    for x in (-1.06, -.86, -.66, -.46):
        yield "pin_indicator", cq.Workplane("XY", origin=(x, 0, 1.)).box(
            .030, 1.39, .0005, centered=(True, True, False)).val()
