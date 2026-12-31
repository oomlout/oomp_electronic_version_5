"""Display-only ESP32-PICO-V3-02 per Espressif Fig. 5, page 25."""
PART = "electronic_ic_microcontroller_xtensa_qfn_48_espressif_esp32_pico_v3_02"
PACKAGE = "esp32_pico_v3_02"
BOUNDS = [7., 7., 1.11]
PAGE = 25
MATERIALS = {
    "coating": ("plastic", [.027, .026, .029], .57),
    "termination": ("metal", [.68, .66, .63], .32),
}


def solids():
    import cadquery as cq
    # Indicative index recess and edge finish. Bottom view mirrored along X.
    shell = cq.Workplane("XY").box(7, 7, 1.07).translate((0, 0, .575))
    dot = cq.Workplane("XY", origin=(-2.8, 2.8, 1.05)).circle(.24).extrude(.18)
    yield "coating", shell.edges().fillet(.033).cut(dot).val()
    q = 2.475
    ep = [(-q, q - .3), (-q, -q), (q, -q), (q, q), (-q + .3, q)]
    yield "termination", cq.Workplane("XY").polyline(ep).close().extrude(.04).val()
    for i in range(12):
        land = cq.Workplane("XY").box(.4, .25, .04).translate((-3.225, 2.75 - i * .5, .02))
        for a in (0, 90, 180, 270):
            yield "termination", land.rotate((0, 0, 0), (0, 0, 1), a).val()
