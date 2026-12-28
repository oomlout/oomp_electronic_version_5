"""RECOM R-78E-1.0 p. 4. Front-face lettering on the XZ plane."""
PART = "electronic_module_dc_dc_converter_5_volt_1_amp_recom_power_r_78e5_0_1_0"
PACKAGE = "r_78e5_0_1_0"
BOUNDS = [11.6, 8.5, 14.5]
PAGE = 4
MATERIALS = {
    "coating": ("plastic", [.020, .018, .023], .41),
    "potting": ("plastic", [.049, .045, .043], .5),
    "termination": ("metal", [.73, .71, .66], .30),
    "legend": ("plastic", [.52, .49, .44], .51),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    case = box(0, .002, 4.10, 11.6, 8.496, 10.40).edges("|Z").fillet(.14)
    case = case.edges(">Z").fillet(.12).cut(box(0, 0, 4, 10.58, 8.7, .65))
    yield "coating", case.val()
    yield "potting", box(0, 0, 4.61, 10.56, 7.95, .04).val()
    for x in (-2.54, 0, 2.54):
        yield "termination", box(x, -2.25, 0, .70, .25, 4.61).edges("|Z").fillet(.027).val()
    face = cq.Workplane("XZ", origin=(-2.54, -4.246, 5.86))
    yield "legend", face.circle(.43).extrude(.004).val()
    for text, size, z in (("R-78E5.0-1.0", 1.58, 12.86),
                          ("I/P: 8 - 28V", 1.12, 10.59),
                          ("O/P: 5V 1000mA", 1.06, 8.35)):
        face = cq.Workplane("XZ", origin=(-5.14, -4.246, z))
        line = face.text(text, size, .004, font="Arial", kind="bold", halign="left", combine=False)
        for character in line.val().Solids():
            yield "legend", character
