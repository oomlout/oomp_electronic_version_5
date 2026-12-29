"""LARA-R6001D-01B. UBX-21004391 R10 Figs 2, 6 and 9."""
PART = "electronic_module_cellular_lte_cat_1_u_blox_lara_r6001d_01b"
PACKAGE = "lara_r6001d_01b"
PAGE = 37
BOUNDS = [26., 24., 2.6]
MARKING = dict(policy="verified_literal", text="LARA-R6001D", physical_aspect=True,
               maximum_width_mm=14.1, maximum_height_mm=1.44, offset_x_mm=-2.82, offset_y_mm=3.35,
               photograph_url="https://www.sparkfun.com/media/catalog/product/2/1/21284_-_MIKROE_4G_LTE_2_Click_-_Data_2_.jpg?optimize=low&bg-color=255,255,255&fit=bounds&height=700&width=700&canvas=700:700")
INK = ("plastic", [.013, .013, .016], .50)
MATERIALS = {
    "carrier": ("plastic", [.015, .058, .036], .43),
    "shield": ("metal", [.65, .62, .58], .37),
    "coating": ("plastic", [.83, .81, .79], .66),
    "termination": ("metal", [.82, .53, .20], .36),
    "pin_indicator": INK,
}


def lands():
    """Bottom metal in top-view model coordinates, pin 1 at lower left."""
    for i in range(21):
        x = round(-11 + 1.1*i, 2)
        yield i+1, x, -6.95, .8, 1.5
        yield i+33, -x, 6.95, .8, 1.5
    for i in range(11):
        y = round(-5.5 + 1.1*i, 2)
        yield i+22, 11.95, y, 1.5, .8
        yield i+54, -11.95, -y, 1.5, .8
    pin = 65
    for x in (-10.25,-8.45,-6.65,-3.05,3.05,6.65,8.45,10.25):
        for y in ((-5.25,-3.15,-1.05,1.05,3.15,5.25) if abs(x) >= 8 else (-5.25,5.25)):
            yield pin, x, y, 1.1, 1.1
            pin += 1
    for i, x in enumerate((-6.65, 6.65)):
        for j, y in enumerate((-1.05, 1.05)):
            yield 97 + 2*i + j, x, y, 1.1, 1.1


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    yield "carrier", box(0,0,.025,26,24,.86).edges("|Z").fillet(.09).val()
    yield "shield", box(0,0,.885,25,22.3,1.66).edges("|Z").fillet(.32).edges(">Z").fillet(.16).val()
    yield "coating", box(0,0,2.545,23.4,20.9,.055).edges("|Z").fillet(.48).val()
    yield "pin_indicator", cq.Workplane("XY",origin=(-10.65,-9.4,2.60)).circle(.34).extrude(.0005).val()
    for _,x,y,w,h in lands():
        yield "termination", box(x,y,0,w,h,.025).val()
    yield "termination", box(-12.1,-7,0,.6,.6,.025).val()
