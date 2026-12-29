"""VCNL4000 Rev 1.8 p. 11 top view. Pin 1 lower left, +Y up."""
PART = "electronic_ic_sensor_proximity_ambient_light_llp_12_vishay_vcnl4000_gs08"
PACKAGE = "llp_12_vcnl4000"
PAGE = 1
BOUNDS = [3.95, 3.95, .75]
MARKING = dict(policy="illustrative_literal", text="VCNL", physical_aspect=True,
               maximum_width_mm=1.54, maximum_height_mm=.46,
               rotation_degrees=90, offset_x_mm=1.11, offset_y_mm=-.76)
MATERIALS = {"coating": ("plastic", [.009, .016, .014], .51),
             "lens": ("plastic", [.006, .014, .013], .16),
             "termination": ("metal", [.69, .46, .17], .32)}
INK = ("plastic", [.043, .050, .046], .49)


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    body = box(0, 0, .03, 3.95, 3.95, .57).edges("|Z").fillet(.045)
    yield "coating", body.edges(">Z").fillet(.012).val()
    for x, y, w, d in [(-1.04, 1.23, .98, .73), (.64, 1.38, .72, .40),
                        (-.99, -1.24, 1.23, .63)]:
        lens = box(x, y, .60, w, d, .15).edges("|Z").fillet(.14)
        yield "lens", lens.edges(">Z").fillet(.135).val()
    for side in (-1, 1):
        for i in range(5):
            yield "termination", box((i-2)*.75, side*1.66, 0, .35, .63, .03).val()
        y = -.715 if side == 1 else -.175
        yield "termination", box(side*1.66, y, 0, .63, .40, .03).val()
