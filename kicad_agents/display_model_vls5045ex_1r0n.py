"""TDK VLS5045EX, p.4 outline and LCSC C404484 top marking."""
PART = "electronic_inductor_5_mm_x_5_mm_1_micro_henry_tdk_vls5045ex_1r0n"
PACKAGE = "vls5045ex"
PAGE = 4
BOUNDS = [5., 5., 4.5]
MATERIALS = {"coating": ("plastic", [.19, .20, .23], .59),
             "termination": ("metal", [.66, .65, .62], .32),
             "winding": ("plastic", [.018, .013, .014], .41),
             "copper": ("metal", [.63, .19, .067], .36),
             "legend": ("plastic", [.022, .019, .020], .48)}


def solids():
    import cadquery as cq

    contour = [(-2.5, -2.03), (-1.55, -2.50), (1.55, -2.50), (2.5, -2.03),
               (2.5, 2.03), (1.55, 2.50), (-1.55, 2.50), (-2.5, 2.03)]
    for z, h in ((.15, .71), (3.80, .694)):
        flange = cq.Workplane("XY", origin=(0, 0, z)).polyline(contour).close().extrude(h)
        yield "coating", flange.edges().fillet(.085).val()
    yield "coating", cq.Workplane("XY", origin=(0, 0, .86)).circle(1.71).extrude(2.94).val()
    for i in range(6):
        yield "winding", cq.Solid.makeTorus(1.955, .245, pnt=(0, 0, 1.105 + i*.49))
    for side in (-1, 1):
        pad = cq.Workplane("XY", origin=(side*1.85, 0, 0)).rect(1.30, 3.90).extrude(.15)
        yield "termination", pad.edges("|Z").fillet(.08).val()
        lead = cq.Workplane("XZ", origin=(side*1.85, -1.67, .99)).circle(.17).extrude(.71)
        yield "copper", lead.edges("<Y").fillet(.06).val()
    yield "legend", cq.Workplane("XY", origin=(-1.59, 0, 4.494)).circle(.43).extrude(.006).val()
    plane = cq.Plane(origin=(.32, 0, 4.494), xDir=(0, 1, 0), normal=(0, 0, 1))
    ink = cq.Workplane(plane).text("1R0", 1.86, .006, font="Arial", kind="bold", combine=False)
    for char in ink.val().Solids():
        yield "legend", char
