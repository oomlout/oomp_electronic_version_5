"""NIC NACE 10 x 10.5 case. Pages 4–5, positive at -X."""
PART = "electronic_capacitor_10_mm_diameter_10_5_mm_tall_electrolytic_100_micro_farad_63_volt_nic_components_nace101m63v10x10_5tr13f"
PACKAGE = "nace_10x10_5"
BOUNDS = [11., 10.3, 10.5]
PAGE = 5
MATERIALS = {"coating": ("metal", [.68, .68, .65], .36),
             "ceramic": ("plastic", [.016, .016, .02], .35),
             "termination": ("metal", [.64, .62, .58], .27),
             "pin_indicator": ("plastic", [.012, .012, .014], .41)}


def solids():
    import cadquery as cq

    profile = [(-5.15, -3.48), (-3.48, -5.15), (5.15, -5.15),
               (5.15, 5.15), (-3.48, 5.15), (-5.15, 3.48)]
    base = (cq.Workplane("XY", origin=(0, 0, .18)).polyline(profile)
            .close().extrude(.85).edges("|Z").fillet(.11).edges(">Z").fillet(.055))
    for side in (-1, 1):
        cut = cq.Workplane("XY").box(3.36, 1.54, .72).translate((side*3.74, 0, 0))
        base = base.cut(cut)
        lead = [(side*x, z) for x, z in [(2.30, .04), (2.30, .87), (2.54, .87),
                (2.54, .25), (5.50, .25), (5.50, 0), (2.34, 0)]]
        yield "termination", (cq.Workplane("XZ", origin=(0, .55, 0)).polyline(lead)
                              .close().extrude(1.1).edges("|Y").fillet(.032).val())
    yield "ceramic", base.val()
    body = (cq.Workplane("XZ").moveTo(0, 1.03).lineTo(4.7, 1.03)
            .threePointArc((4.92, 1.12), (5., 1.34)).lineTo(5., 1.62)
            .threePointArc((4.95, 1.76), (4.82, 1.84))
            .threePointArc((4.64, 2.08), (4.82, 2.32))
            .threePointArc((4.95, 2.40), (5., 2.54)).lineTo(5., 10.10)
            .threePointArc((4.88, 10.39), (4.60, 10.50))
            .lineTo(4.46, 10.50).lineTo(4.41, 10.43).lineTo(0, 10.43)
            .close().revolve())
    yield "coating", body.val()
    sector = (cq.Workplane("XY", origin=(0, 0, 10.43)).circle(4.39).extrude(.012)
              .intersect(cq.Workplane("XY").box(3, 10, 1).translate((3.43, 0, 10.43))))
    yield "pin_indicator", sector.val()
