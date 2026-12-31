"""DRV8830DGQR display model. TI SLVSAB2G revised December 2015. Pin functions p. 3, operating limits pp. 4–5, ordering and mark p. 22, DGQ0010E outline, lands and stencil pp. 27–29."""
PART = "electronic_ic_driver_h_bridge_motor_hvssop_10_ep_texas_instruments_drv8830dgqr"
PACKAGE = "ti_drv8830_dgq"
BOUNDS = [4.9, 3, 1.05]
PAGE = 22
MATERIALS = {"coating": ("plastic", [.022, .021, .021], .38),
             "termination": ("metal", [.68, .67, .63], .30)}
MATERIALS["pin_indicator"] = ("plastic", [.12, .115, .11], .40)
MARKING = dict(policy="verified_literal", text='8830', rotation_degrees=270,
               physical_aspect=True, maximum_width_mm=1.93, maximum_height_mm=0.51,
               offset_x_mm=0, offset_y_mm=0)
INK = ("plastic", [.60, .57, .50], .45)


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h, radius):
        return (cq.Workplane("XY").box(w, d, h).edges().fillet(radius)
                .translate((x, y, z + h/2)).val())

    def disc(x, y, z, radius, depth):
        return cq.Workplane("XY", origin=(x, y, z)).circle(radius).extrude(depth).val()


    yield "coating", box(0, 0, .08, 3., 3., .97, .092)
    yield "pin_indicator", disc(-1.08, 1.10, 1.048, .165, .002)
    yield "termination", box(0, 0, 0, 1.73, 2.0, .13, .018)
    # Leadframe section through the centre of a gull-wing finger.
    path = [(1.39, .60), (1.74, .60), (1.91, .15), (2.45, .15),
            (2.45, 0), (1.81, 0), (1.64, .45), (1.39, .45)]
    for side in (-1, 1):
        for y in (-1., -.5, 0., .5, 1.):
            lead = (cq.Workplane("XZ", origin=(0, y+.105, 0))
                    .polyline([(x*side, z) for x, z in path]).close()
                    .extrude(.21).edges("|Y").fillet(.041))
            yield "termination", lead.val()
