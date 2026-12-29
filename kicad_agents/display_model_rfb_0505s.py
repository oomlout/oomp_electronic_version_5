"""RECOM RFB-0505S. Figure on page 4. Front print from TME photo."""
PART = "electronic_module_dc_dc_converter_5_volt_200_milliamp_recom_power_rfb_0505s"
PACKAGE = "rfb_0505s"
BOUNDS = [19.6, 6., 14.3]
PAGE = 4
MATERIALS = {
    "coating": ("plastic", [.020, .018, .023], .41),
    "potting": ("plastic", [.049, .045, .043], .5),
    "termination": ("metal", [.73, .71, .66], .30),
    "legend": ("plastic", [.58, .56, .51], .51),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    case = box(0, .002, 4.10, 19.6, 5.996, 10.20).edges("|Z").fillet(.14)
    case = case.edges(">Z").fillet(.12).cut(box(0, 0, 4, 18.60, 6.3, .65))
    yield "coating", case.val()
    yield "potting", box(0, 0, 4.61, 18.58, 5.54, .04).val()
    for x in (-7.8, -5.26, -.18, 4.9):
        yield "termination", box(x, 1.73, 0, .51, .25, 4.61).edges("|Z").fillet(.022).val()
    face = cq.Workplane("XZ", origin=(-7.80, -2.996, 6.0))
    yield "legend", face.circle(.32).extrude(.004).val()
    for text, size, x, z in (("RFB-0505S", 1.86, 0, 11.8),
                             ("I/P: 5V", 1.06, -6.06, 8.9),
                             ("O/P: 5V", 1.06, -.15, 8.9),
                             ("200mA", 1.06, 5.96, 8.9)):
        face = cq.Workplane("XZ", origin=(x, -2.996, z))
        line = face.text(text, size, .004, font="Arial", kind="bold", combine=False)
        for character in line.val().Solids():
            yield "legend", character
    for x in (-3.23, 2.91):
        yield "legend", box(x, -2.998, 9.01, 1.26, .004, .10).val()
        for offset in (-.48, 0, .48):
            yield "legend", box(x + offset, -2.998, 8.66, .30, .004, .10).val()
