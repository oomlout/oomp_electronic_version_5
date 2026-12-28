"""Sensirion SHTC3 v4, figures 8–9. Rotated clockwise, pin 1 upper right."""
PART = "electronic_ic_sensor_humidity_temperature_dfn_4_sensirion_shtc3_tr_2_5ks"
PACKAGE = "sensirion_shtc3"
BOUNDS = [2, 2, .75]
PAGE = 9
MARKING = dict(policy="verified_literal", text="SHTC3", physical_aspect=True,
               maximum_width_mm=1.12, maximum_height_mm=.25, rotation_degrees=270,
               offset_x_mm=.726)
INK = ("plastic", [.52, .49, .45], .46)
MATERIALS = {
    "coating": ("plastic", [.024, .023, .026], .47),
    "termination": ("metal", [.73, .57, .31], .27),
    "cavity": ("plastic", [.008, .009, .012], .37),
    "sensor": ("metal", [.18, .14, .10], .38),
    "pin_indicator": INK,
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    body = box(0, 0, .02, 2, 2, .73).edges("|Z").fillet(.021)
    for x in (-.5, .5):
        for y in (-.825, .825):
            land = box(x, y, 0, .35, .35, .15)
            yield "termination", land.val()
            body = body.cut(land)
    ep = (cq.Workplane("XY").polyline([(-.8, -.35), (.8, -.35), (.8, .15),
                                       (.6, .35), (-.8, .35)]).close().extrude(.02))
    yield "termination", ep.val()
    recess = cq.Solid.makeCone(.28, .46, .24, (0, 0, .51))
    disc = cq.Workplane("XY", origin=(.73, .737, .74)).circle(.086).extrude(.01)
    yield "coating", body.cut(recess).cut(disc).val()
    yield "pin_indicator", disc.val()
    yield "cavity", cq.Workplane("XY", origin=(0, 0, .51)).circle(.28).extrude(.01).val()
    yield "sensor", box(0, 0, .52, .31, .22, .012).val()
