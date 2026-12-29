"""Display geometry in mm. See the definition for measured and estimated details."""
PART = "electronic_module_development_board_esp32_s3_devkitc_espressif_esp32_s3_devkitc_1_n8"
PACKAGE = "esp32_s3_devkitc_1_n8"
BOUNDS = [70.22, 25.4, 13.45]
PAGE = 1
MARKING = {'policy': 'verified_literal', 'text': 'ESPRESSIF\nESP32-S3-WROOM-1', 'maximum_width_mm': 14.0, 'maximum_height_mm': 3.8, 'physical_aspect': True, 'offset_x_mm': -19.05, 'offset_y_mm': 5.06}
INK = ('plastic', [0.92, 0.91, 0.9], 0.39)
MATERIALS = {
    'coating': ('metal', [0.32, 0.31, 0.29], 0.44),
    'silver': ('metal', [0.7, 0.69, 0.66], 0.31),
    'termination': ('metal', [0.94, 0.61, 0.185], 0.245),
    'pcb': ('plastic', [0.01, 0.012, 0.017], 0.42),
    'black': ('plastic', [0.018, 0.019, 0.024], 0.39),
    'white': ('plastic', [0.92, 0.91, 0.9], 0.39),
    'cream': ('plastic', [0.86, 0.833, 0.749], 0.4),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    def disc(x, y, z, r, h):
        return cq.Workplane("XY", origin=(x, y, z)).circle(r).extrude(h)

    # Antenna left. Display centre includes both antenna and connector overhang.
    yield "pcb", box(2.94,0,8.5,62.74,25.4,1.6).edges("|Z").fillet(.52).val()
    for side in (-1, 1):
        y = side*11.43
        yield "black", box(-.36,y,6,55.88,2.48,2.5).edges("|Z").chamfer(.3).val()
        for i in range(22):
            x = -.36 + (i-10.5)*2.54
            yield "termination", box(x,y,0,.64,.64,11.04).edges("<Z").chamfer(.15).val()
            yield "silver", disc(x,y,10.1,.73,.23).edges(">Z").fillet(.16).val()
        y = side*5.15
        shell = box(32.36,y,10.1,5.5,7.65,2.86).edges("|X").fillet(.42)
        yield "silver", shell.cut(box(33.42,y,10.38,4.3,6.9,2.18)).val()
        yield "black", box(33,y,11.65,3.13,5.24,.51).val()
        yield "silver", box(20.3,y,10.1,3.25,4.74,1.35).val()
        yield "black", disc(20.3,y,11.45,1.14,1.03).val()
    yield "black", box(-22.36,0,10.1,25.5,18,.8).val()
    yield "coating", box(-19.05,0,10.9,17.6,16.7,2.55).edges().fillet(.32).val()
    for i in range(14):
        for sign in (-1, 1):
            yield "silver", box(-26.85+1.27*i,8.93*sign,10.1,.72,.81,.88).val()
    yield "cream", box(2,-5.75,10.1,4.9,4.9,1.68).val()
    yield "white", disc(2,-5.75,11.78,1.93,.14).val()
    for x,y,w,d in ((12,0,5,5),(-3,.65,6.5,3.8),(2,1.1,2.9,3.2),(2,6.1,2.9,3.2)):
        yield "black", box(x,y,10.1,w,d,1.23).edges("|Z").fillet(.11).val()
    for x in (10,12,14,16):
        for y in (-6,6):
            yield "cream", box(x,y,10.1,.85,1.64,.59).val()
