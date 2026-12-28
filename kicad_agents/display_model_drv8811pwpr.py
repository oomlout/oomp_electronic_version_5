"""TI PWP0028C, underside thermal pad and formed leads, display model."""
PART = "electronic_ic_driver_stepper_motor_htssop_28_texas_instruments_drv8811pwpr"
PACKAGE = "drv8811pwpr"
BOUNDS = [6.4, 9.7, 1.2]
PAGE = 25
MARKING = dict(policy="verified_literal", text="DRV8811", physical_aspect=True,
               maximum_width_mm=4.89, maximum_height_mm=.68, rotation_degrees=270,
               offset_x_mm=1.02, offset_y_mm=-1.45)
INK = ("plastic", [.54, .52, .48], .46)
MATERIALS = {
    "coating": ("plastic", [.021, .019, .018], .46),
    "termination": ("metal", [.70, .68, .64], .32),
    "pin_indicator": ("plastic", [.008, .008, .008], .60),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    body = box(0, 0, .11, 4.40, 9.7, 1.09).edges("not |Z").chamfer(.137)
    pit = cq.Workplane("XY", origin=(-1.43, 4.04, 1.14)).circle(.275).extrude(.12)
    yield "coating", body.cut(pit).val()
    yield "pin_indicator", cq.Workplane("XY", origin=(-1.43, 4.04, 1.14)).circle(.27).extrude(.007).val()
    yield "termination", box(0, 0, .10, 2.75, 4.83, .04).val()
    for s in (-1, 1):
        profile = [(s*x, z) for x, z in [
            (2.18, .72), (2.55, .72), (2.66, .15), (3.2, .15), (3.2, 0),
            (2.54, 0), (2.43, .57), (2.18, .57)]]
        lead = cq.Workplane("XZ", origin=(0, .1225, 0)).polyline(profile).close().extrude(.245)
        lead = lead.edges("|Y").fillet(.048).val()
        for j in range(14):
            yield "termination", lead.translate((0, (j-6.5)*.65, 0))
