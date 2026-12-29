"""USB2241-AEZG-04. DS00001979A p. 37 and SparkFun shield 19217 top photo."""
PART = "electronic_ic_interface_usb_2_0_flash_card_reader_qfn_36_microchip_usb2241_aezg_04"
PACKAGE = "usb2241_aezg"
BOUNDS = [6., 6., .85]
PAGE = 37
MARKING = dict(policy="verified_literal", text="USB2241-04", physical_aspect=True,
               maximum_width_mm=3.95, maximum_height_mm=.52, rotation_degrees=270)
MATERIALS = {
    "coating": ("plastic", [.025, .025, .027], .50),
    "termination": ("metal", [.70, .69, .67], .34),
    "pin_indicator": ("plastic", [.008, .008, .008], .47),
}


def solids():
    import cadquery as cq

    cap = cq.Workplane("XY", origin=(0, 0, .02)).box(6, 6, .83, centered=(True, True, False))
    dimple = cq.Workplane("XY", origin=(-2.45, 2.45, .8)).circle(.20).extrude(.1)
    yield "coating", cap.edges(">Z").fillet(.04).cut(dimple).val()
    yield "pin_indicator", cq.Workplane("XY", origin=(-2.45, 2.45, .8)).circle(.2).extrude(.002).val()
    yield "termination", cq.Workplane("XY").box(4.1, 4.1, .02, centered=(True, True, False)).val()
    for angle in range(0, 360, 90):
        for row in range(-4, 5):
            end = cq.Workplane("XY", origin=(-2.7, row*.5, 0)).box(.6, .25, .02, centered=(True, True, False))
            side = cq.Workplane("XY", origin=(-2.99, row*.5, .02)).box(.0204, .25, .18, centered=(True, True, False))
            yield "termination", end.union(side).rotate((0, 0, 0), (0, 0, 1), angle).val()
