"""KWL-R1230CDUGB. W123010A/BEG p.3, lettering per Adafruit 1719-04."""
PART = "electronic_display_led_bar_graph_12_segment_red_green_common_cathode_lucky_light_kwl_r1230cdugb"
PACKAGE = "kwl_r1230cdugb"
BOUNDS = [30.4, 10.1, 14.3]
PAGE = 3
MATERIALS = {
    "ceramic": ("plastic", [.79, .785, .74], .34),
    "termination": ("metal", [.61, .61, .60], .3),
    "mask": ("plastic", [.014, .015, .016], .41),
    "legend": ("plastic", [.18, .17, .18], .51),
    "diffuser": ("plastic", [.865, .872, .866], .34),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    def outline(z, height):
        return cq.Workplane("XY", origin=(0, 0, z)).polyline(
            [(-15.2, -4.24), (-14.4, -5.046), (15.2, -5.046), (15.2, 5.05), (-15.2, 5.05)]
        ).close().extrude(height)

    body = outline(6.3, 7.87)
    for plane, r in (("XZ", 12.2), ("YZ", 2.14)):
        cut = (cq.Workplane(plane).polyline([(-r-1, 6.2), (r+1, 6.2), (r, 7.3), (-r, 7.3)])
               .close().extrude(16, both=True))
        body = body.cut(cut)
    yield "ceramic", body.val()
    mask = outline(14.17, .13)
    for i in range(12):
        window = box((i-5.5)*2.54, 0, 14.17, 1.74, 5.08, .13).edges("|Z").fillet(.074)
        mask = mask.cut(window)
        yield "diffuser", window.val()
    yield "mask", mask.val()
    for i in range(-3, 4):
        for y in (-3.71, 3.71):
            yield "termination", cq.Workplane("XY", origin=(2.54*i, y, 0)).circle(.25).extrude(7.3).val()
    for text, size, z in (("Luckylight", 1.46, 12.68), ("KWL-R1230CDUGB", 1.23, 11.21)):
        face = cq.Workplane("XZ", origin=(-7.21, -5.046, z))
        line = face.text(text, size, .004, font="Arial", halign="left", combine=False)
        for character in line.val().Solids():
            yield "legend", character
