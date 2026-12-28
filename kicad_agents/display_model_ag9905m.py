"""Ag9905M, Silvertel V2.4 pp. 1, 3, 20. Rotate for legible winding marking."""
PART = "electronic_module_power_over_ethernet_5_volt_silvertel_ag9905m"
PACKAGE = "ag9905m"
PAGE = 3
BOUNDS = [16.92, 21.19, 13.35]
MARKING = dict(policy="verified_literal", text="5", maximum_width_mm=.92,
               maximum_height_mm=1.46, offset_x_mm=-2.6, offset_y_mm=-1.75, physical_aspect=True)
INK = ("plastic", [.024, .025, .025], .47)
MATERIALS = {"carrier": ("plastic", [.011, .012, .017], .40),
             "body": ("plastic", [.019, .021, .026], .43),
             "coating": ("plastic", [.22, .23, .23], .52),
             "ceramic": ("plastic", [.41, .27, .15], .41),
             "wire": ("metal", [.71, .23, .065], .34),
             "termination": ("metal", [.71, .70, .66], .29)}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h, radius=.05):
        # Rotate the plan +90 degrees, with pin 1 now at the lower right.
        return cq.Workplane("XY", origin=(-y, x, z)).box(
            d, w, h, centered=(True, True, False)).edges().fillet(radius).val()

    yield "carrier", box(0, 0, 2.50, 21.19, 14, 1.20, .10)
    for x in (-9.325, -6.785, 6.785, 9.325):
        for s in (-1, 1):
            y = 5.69*s
            yield "body", box(x, y, 1, 2.40, 2.40, 1.5, .14)
            yield "termination", box(x, y, .15, .64, .64, 4.64, .07)
            yield "termination", box(x, s*6.915, 0, .64, 3.09, .45, .09)
            yield "termination", cq.Workplane("XY", origin=(-y, x, 3.7)).circle(.88).extrude(.42).edges(">Z").fillet(.25).val()
    # Transformer and nearby parts are illustrative, not a populated BOM.
    yield "body", box(-.475, 0, 3.7, 7.94, 10, 1.30, .12)
    yield "wire", box(-.475, 0, 5, 7.86, 8.80, 6.7, .45)
    for y in (-4.35, 4.35):
        yield "coating", box(-.475, y, 5, 7.94, 1.28, 6.7, .14)
    yield "coating", box(-.475, 0, 11.70, 7.94, 10, 1.65, .12)
    for x, w, d in [(-8.8, 2.2, 4.4), (6.0, 2.4, 5.1)]:
        yield "body", box(x, 0, 3.7, w, d, 1.9, .12)
        for side in (-1, 1):
            for y in (-1.55, -.52, .52, 1.55):
                yield "termination", box(x+side*(w/2+.3), y, 3.7, .65, .48, .60)
    for x, y in [(9, 0), (9, -2.45), (9, 2.45), (-6, -1), (-6, 1)] + [
            (x, s*6) for x in (-3, -.5, 2) for s in (-1, 1)]:
        yield "ceramic", box(x, y, 3.70, 1.38, 1.03, 1)
        for side in (-1, 1):
            yield "termination", box(x+side*.82, y, 3.70, .30, 1.06, 1.03)
