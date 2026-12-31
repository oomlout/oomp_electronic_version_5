"""CDRH2D18/HPNP-4R7NC display model. Sumida CDRH2D18/HP, 2022-02-15. PDF p. 1 dimensions and package, p. 2 land pattern and connections, p. 3 model row, stamp and current criteria."""
PART = "electronic_inductor_cdrh2d18_surface_mount_4_7_micro_henry_sumida_cdrh2d18_hpnp_4r7nc"
PACKAGE = "sumida_cdrh2d18_hpnp_4r7nc"
BOUNDS = [3.3, 3.65, 1.8]
PAGE = 3
MATERIALS = {"coating": ("plastic", [.034, .033, .032], .42),
             "termination": ("metal", [.68, .67, .63], .30)}
MATERIALS["ferrite"] = ("plastic", [.075, .071, .070], .39)
MATERIALS["winding"] = ("metal", [.51, .21, .068], .32)
MARKING = dict(policy="verified_literal", text='G', rotation_degrees=0,
               physical_aspect=True, maximum_width_mm=0.88, maximum_height_mm=1.07,
               offset_x_mm=0, offset_y_mm=0)
INK = ("plastic", [.60, .57, .50], .45)


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h, radius):
        return (cq.Workplane("XY").box(w, d, h).edges().fillet(radius)
                .translate((x, y, z + h/2)).val())

    def disc(x, y, z, radius, depth):
        return cq.Workplane("XY", origin=(x, y, z)).circle(radius).extrude(depth).val()


    # P. 2 top view, rotate 45 degrees CCW onto horizontal land centres.
    # Chamfers to both contact flats and a single larger flat above.
    footprint = [(-1.52,.60),(-.49,1.63),(.49,1.63),(1.52,.60),
                 (1.52,-.60),(.105,-2.020),(-.105,-2.020),(-1.52,-.60)]
    shield = (cq.Workplane("XY", origin=(0,0,.11)).polyline(footprint)
              .close().extrude(1.35).edges("|Z").fillet(.11)
              .edges(">Z").fillet(.024))
    yield "coating", shield.val()
    yield "ferrite", (cq.Workplane("XY",origin=(0,0,1.46)).circle(1.40)
                      .extrude(.34).edges(">Z").fillet(.028).val())
    for sign in (-1, 1):
        yield "termination", box(sign*1.34,0,0,.62,1.,.11,.033)
        yield "termination", box(sign*1.585,0,.082,.13,1.,1.43,.027)
        yield "termination", box(sign*1.521,0,1.446,.23,1.,.11,.025)
        yield "winding", box(sign*1.415,.305,1.535,.23,.12,.07,.032)
