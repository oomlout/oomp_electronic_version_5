"""TPS62827DMQR display model. TI SLVSEF9I revised March 2024. Options, bottom view and functions p. 3, order and marking p. 27, DMQ0006A outline, lands and stencil pp. 32–34."""
PART = "electronic_ic_power_management_buck_converter_adjustable_vson_hr_6_texas_instruments_tps62827dmqr"
PACKAGE = "ti_tps62827_dmq"
BOUNDS = [1.5, 1.5, 0.9]
PAGE = 27
MATERIALS = {"coating": ("plastic", [.022, .021, .021], .38),
             "termination": ("metal", [.68, .67, .63], .30)}
MATERIALS["pin_indicator"] = ("plastic", [.12, .115, .11], .40)
MARKING = dict(policy="verified_literal", text='EH', rotation_degrees=270,
               physical_aspect=True, maximum_width_mm=0.75, maximum_height_mm=0.34,
               offset_x_mm=0, offset_y_mm=0)
INK = ("plastic", [.60, .57, .50], .45)


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h, radius):
        return (cq.Workplane("XY").box(w, d, h).edges().fillet(radius)
                .translate((x, y, z + h/2)).val())

    def disc(x, y, z, radius, depth):
        return cq.Workplane("XY", origin=(x, y, z)).circle(radius).extrude(depth).val()


    yield "coating", box(0, 0, .025, 1.50, 1.50, .875, .035)
    yield "pin_indicator", disc(-.515, .51, .898, .080, .002)
    for y in (-.50, 0., .50):
        yield "termination", box(-.55, y, 0, .40, .25, .10, .012)
        yield "termination", box(.35, y, 0, .80, .20, .10, .012)
