"""TI NDJ0011B approximate formed leads, grounded tab down."""
PART = "electronic_ic_driver_h_bridge_motor_to_220_11_texas_instruments_lmd18201t_nopb"
PACKAGE = "lmd18201t_nopb"
BOUNDS = [24.79, 20.02, 9.575]
PAGE = 14
MATERIALS = {"coating": ("plastic", [.019, .018, .021], .45),
             "termination": ("metal", [.74, .72, .67], .29),
             "pin_indicator": ("plastic", [.008, .008, .009], .55)}
MARKING = dict(policy="verified_literal", text="LMD18201T P+", offset_x_mm=-.24,
               rotation_degrees=90, physical_aspect=True, maximum_width_mm=12.8, maximum_height_mm=1.72)
INK = ("plastic", [.47, .44, .42], .41)


def solids():
    import cadquery as cq

    profile = [(0, -6.96), (3.05, -10.01), (17.5, -10.01), (17.5, 10.01), (3.05, 10.01), (0, 6.96)]
    tab = cq.Workplane("XY").polyline(profile).close().extrude(1.55)
    yield "termination", tab.cut(cq.Workplane("XY").center(2.79, 0).circle(1.905).extrude(2)).val()
    body = cq.Workplane("XY", origin=(12.16, 0, 3.025)).box(10.68, 20.02, 2.95).edges(">Z").chamfer(.218)
    dot = cq.Workplane("XY", origin=(15.96, -8.44, 4.44)).circle(.74).extrude(.06)
    yield "coating", body.cut(dot).val()
    yield "pin_indicator", dot.val()
    for i in range(11):
        z = 9.37 if i % 2 == 0 else 4.29
        u = 19.69 - (z - 2.30) * .12
        path = [(17.5, 2.095), (u + .205, 2.095), (19.895, z - .205),
                (24.79, z - .205), (24.79, z + .205), (19.485, z + .205),
                (u - .205, 2.505), (17.5, 2.505)]
        pin = cq.Workplane("XZ", origin=(0, (i - 5)*1.70 + .485, 0)).polyline(path).close().extrude(.97)
        yield "termination", pin.edges(">X and |Z").chamfer(.24).val()
