"""JZC-11F p. 3. Coil to left, COM at front. SparkFun 00100-01c side print."""
PART = "electronic_relay_power_spdt_non_latching_5_volt_through_hole_zhejiang_dongya_jzc_11f_05vdc_1z"
PACKAGE = "dongya_jzc_11f"
BOUNDS = [18.5, 10.4, 19.3]
PAGE = 3
MATERIALS = {
    "coating": ("plastic", [.023, .023, .025], .47),
    "potting": ("plastic", [.040, .038, .038], .51),
    "termination": ("metal", [.72, .7, .66], .32),
    "legend": ("plastic", [.81, .82, .82], .49),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    yield "coating", box(0, .002, 3.8, 18.5, 10.396, 14.58).edges("|Z").fillet(.18).val()
    lid = box(0, .002, 18.38, 18.46, 10.36, .92).edges("|Z").fillet(.25)
    yield "coating", lid.edges(">Z").fillet(.45).val()
    yield "potting", box(0, 0, 3.79, 17.96, 9.97, .01).val()
    for x, y in [(-7.62, -3.8), (-7.62, 3.8), (3.58, 3.8), (7.62, 3.8), (5.08, -3.8)]:
        pin = box(x, y, 0, .30, .80, 3.8).edges("|Z").fillet(.06)
        yield "termination", pin.edges("<Z").chamfer(.05).val()
    # The top is plain. The side legends are solid ink, not the top texture.
    for text, size, z in (("JZC-11F", 2.04, 16.37), ("005-1Z", 1.78, 12.43),
                          ("5VDC", 1.86, 10.23), ("T:85°C  220/250V AC5A", 1.34, 7.73)):
        face = cq.Workplane("XZ", origin=(7.51, -5.196, z))
        line = face.text(text, size, .004, font="Arial", kind="bold", halign="right", combine=False)
        for character in line.val().Solids():
            yield "legend", character
