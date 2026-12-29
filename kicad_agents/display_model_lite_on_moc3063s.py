"""Lite-On MOC3063S. S outline and fixed IFT rank from PDF page 3."""
PART = "electronic_ic_optocoupler_zero_cross_triac_driver_smdip_6_lite_on_moc3063s"
PACKAGE = "lite_on_moc3063s"
BOUNDS = [10.16, 7.3, 3.85]
PAGE = 3
MARKING = dict(policy="verified_literal", text="MOC3063", rotation_degrees=270,
               maximum_width_mm=4.7, maximum_height_mm=.69,
               offset_x_mm=.08, offset_y_mm=.12, physical_aspect=True)
MATERIALS = {
    "coating": ("plastic", [.023, .021, .024], .49),
    "termination": ("metal", [.75, .73, .70], .34),
    "pin_indicator": ("plastic", [.58, .56, .54], .42),
}


def solids():
    import cadquery as cq

    profiles = [(6.02, 7.05, .35), (6.50, 7.30, 1.93),
                (6.50, 7.30, 2.19), (6.02, 7.05, 3.85)]
    body = cq.Solid.makeLoft([cq.Workplane("XY", origin=(0, 0, z)).rect(x, y).val()
                              for x, y, z in profiles], True)
    dot = cq.Workplane("XY", origin=(-2., 2.52, 3.83)).circle(.31).extrude(.02).val()
    yield "coating", body.cut(dot)
    yield "pin_indicator", dot

    # All six leads present including NC and substrate. The feet are 1.2 wide.
    section = [(3.25, 2.19), (3.81, 2.19), (4.33, .26), (5.08, .26),
               (5.08, 0), (4.08, 0), (3.61, 1.93), (3.25, 1.93)]
    for sign in (-1, 1):
        for y in (-2.54, 0., 2.54):
            leg = cq.Workplane("XZ", origin=(0, y + .60, 0)).polyline(
                [(sign*x, z) for x, z in section]).close().extrude(1.20)
            yield "termination", leg.edges("|Y").fillet(.045).val()
