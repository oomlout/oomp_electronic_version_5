"""TE 2041119-2, customer drawing rev D pp. 1–2. Card enters from +Y."""
PART = "electronic_connector_card_edge_0_8_mm_pitch_surface_mount_right_angle_52_pin_mini_pcie_te_connectivity_2041119_2"
PACKAGE = "mini_pcie_2041119_2"
BOUNDS = [29.90, 9.09, 4.70]
PAGE = 1
MATERIALS = {"coating": ("plastic", [.019, .020, .024], .39),
             "ceramic": ("plastic", [.010, .012, .014], .42),
             "termination": ("metal", [.79, .51, .17], .29),
             "pin_indicator": ("metal", [.65, .65, .66], .26)}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    housing = box(0, .34, .17, 29.90, 8.20, 3.83).edges("|Z").fillet(.14)
    housing = housing.cut(box(0, 2.32, 1.495, 25.90, 4.9, 1.11))
    housing = housing.cut(box(0, 3.71, 2.605, 26.55, 1.95, 1.5))
    housing = housing.cut(box(0, -3.53, .10, 26.7, 1.4, 1.53))
    for side in (-1, 1):
        housing = housing.cut(box(side*14.39, -3.18, .1, 1.8, 2, 2.08))
        tab = box(side*14.15, -3.0, 0, 1.5, 1.52, .24)
        bridge = box(side*13.83, -2.54, .15, .27, 1.12, 2.08)
        yield "pin_indicator", tab.union(bridge).edges("|Z").fillet(.06).val()
        radius = .675 if side < 0 else .425
        yield "coating", (cq.Workplane("XY", origin=(side*12.5, 0, -.70))
                          .circle(radius).extrude(.87).edges("<Z").chamfer(.08).val())
    yield "ceramic", box(-3.85, 2.08, 1.495, 1.37, 4.28, 1.11).val()
    marker = (cq.Workplane("XY", origin=(-11.8, -2.26, 3.90))
              .polyline([(-.53, .54), (.53, .54), (0, -.39)]).close().extrude(.18))
    yield "coating", housing.cut(marker).val()
    for i in range(52):
        x = -11.8 + .4*i + (3.2 if i >= 16 else 0)
        # Odd tails on the pin-one edge. Even tails leave under the card.
        front = i % 2
        far = 4.58 if front else -4.51
        near = 2.82 if front else -2.62
        tail = box(x, (far+near)/2, 0, .35, abs(far-near), .15)
        rise = box(x, near, .0, .35, .21, .48)
        yield "termination", tail.union(rise).edges("|X").fillet(.042).val()
        spring = box(x, 1.48, 1.40 if front else 2.39, .34, 2.86, .31)
        yield "termination", spring.edges("|X").fillet(.14).val()
