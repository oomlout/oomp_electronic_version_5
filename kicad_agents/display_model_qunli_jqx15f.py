"""Qunli JQX-15F T90. Drawing page 2, case print from SparkFun KIT-13815."""
PART = "electronic_relay_power_spdt_non_latching_5_volt_through_hole_shaanxi_qunli_jqx_15f_005_1z1"
PACKAGE = "qunli_jqx15f_t90"
BOUNDS = [32.6, 27.7, 25.]
PAGE = 2
MARKING = dict(policy="verified_literal", text="JQX-15F\n005-1Z1",
               maximum_width_mm=11., maximum_height_mm=5.4,
               rotation_degrees=270, offset_x_mm=6.7, physical_aspect=True)
MATERIALS = {"coating": ("plastic", [.016, .018, .023], .31),
             "potting": ("plastic", [.035, .036, .036], .47),
             "termination": ("metal", [.73, .7, .65], .26)}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    # Case offsets, lead protrusion and corner details estimated from the drawing.
    shape = [(-16.3, -13.85), (1.3, -13.85), (1.3, -9.25),
             (16.3, -9.25), (16.3, 9.25), (1.3, 9.25), (1.3, 13.85), (-16.3, 13.85)]
    case = cq.Workplane("XY", origin=(0, 0, 4.)).polyline(shape).close().extrude(21.)
    case = case.edges("|Z").fillet(.53).edges(">Z").fillet(.33)
    for y in (-11.58, 11.58):
        case = case.cut(cq.Workplane("XY", origin=(-5.55, y, 24.)).circle(.84).extrude(1.1))
    case = case.cut(cq.Workplane("XY", origin=(0, 0, 24.6)).circle(1.11).extrude(.51))
    yield "coating", case.val()
    yield "potting", box(0, 0, 3.98, 31.3, 15.6, .02).val()
    for x, y, w, d in [(12.36, 5.08, .59, .59), (12.36, -5.01, .59, .59),
                       (-10.5, 8.89, .8, 1.6), (-2.88, 8.89, .8, 1.6), (-.34, -8.89, 1.14, 1.14)]:
        yield "termination", box(x, y, 0, w, d, 3.98 if x > 10 else 4.).edges("<Z").chamfer(.08).val()
