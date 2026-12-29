"""DA7280 Rev 3.2 figure 40. QFN with isolated perimeter contacts, no EP."""
PART = "electronic_ic_driver_haptic_qfn_12_renesas_da7280_00fv2"
PACKAGE = "renesas_da7280"
BOUNDS = [3., 3., .78]
PAGE = 77
MATERIALS = {
    "coating": ("plastic", [.021, .021, .023], .47),
    "termination": ("metal", [.70, .69, .67], .34),
    "pin_indicator": ("plastic", [.38, .38, .37], .52),
}


def solids():
    import cadquery as cq

    cap = cq.Workplane("XY", origin=(0, 0, .057)).box(3, 3, .723, centered=(True, True, False))
    yield "coating", cap.edges(">Z").fillet(.036).val()
    yield "pin_indicator", cq.Workplane("XY", origin=(-1.25, 1.25, .78)).circle(.075).extrude(.0006).val()
    for angle in range(0, 360, 90):
        for y in (-.65, 0, .65):
            lead = cq.Workplane("XY", origin=(-1.25, y, 0)).box(.5, .30, .057, centered=(True, True, False))
            yield "termination", lead.rotate((0, 0, 0), (0, 0, 1), angle).val()
