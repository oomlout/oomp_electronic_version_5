"""SparkFun Thing DEV-13907, unpopulated headers. Origin at PCB centre."""
PART = "electronic_module_development_board_esp32_thing_sparkfun_dev_13907"
PACKAGE = "esp32_thing"
BOUNDS = [25.4, 59.928, 6.6]
PAGE = 1
MARKING = dict(policy="verified_literal", text="ESP32 Thing", physical_aspect=True,
               maximum_width_mm=13., maximum_height_mm=1.52, offset_x_mm=1.397,
               offset_y_mm=23.7)
INK = ("plastic", [.95,.95,.93], .37)
MATERIALS = {
    "coating": ("plastic", [.65,.008,.014], .34),
    "termination": ("metal", [.72,.72,.68], .28),
    "black": ("plastic", [.023,.023,.03], .45),
    "cream": ("plastic", [.90,.89,.85], .43),
    "led": ("plastic", [.021,.08,.47], .21),
}


def solids():
    import cadquery as cq

    def box(x,y,z,w,d,h):
        return cq.Workplane("XY", origin=(x-12.7,y-29.464,z)).box(w,d,h,centered=(True,True,False))

    holes = [(x, (i-9.5)*2.54-4.064) for x in (-11.43,11.43) for i in range(20)]
    pcb = box(12.7,29.464,0,25.4,58.928,1.6).edges("|Z and >Y").chamfer(.635)
    yield "coating", pcb.faces(">Z").workplane().pushPoints(holes).hole(1.016).val()
    for x,y in holes:
        yield "termination", cq.Workplane("XY",origin=(x,y,1.6)).circle(.94).circle(.508).extrude(.04).val()
    for x,y,w,d in [(12.065,34.925,6,6),(16.51,25.4,3.9,4.9),(8.57,20.955,8.6,3.9),
                    (17.78,11.43,2.8,1.6),(7.62,14.605,2.8,1.6),(16.51,19.05,2,1.3)]:
        yield "black", box(x,y,1.6,w,d,1).edges("|Z").fillet(.15).val()
    for x,y,w,d in [(18.415,35.56,2.5,3.2),(5.715,38.1,1.5,3.2)]:
        yield "termination", box(x,y,1.6,w,d,.9).edges("|Z").fillet(.29).val()
    for x in (7.62,17.78):
        yield "termination", box(x,45.72,1.6,2.8,4.6,1.4).val()
        yield "black", box(x,45.72,3,1.5,2,.75).edges("|Z").fillet(.3).val()
    shell = box(7.62,1.97,1.6,7.6,5.94,2.75).edges("|Y").fillet(.47)
    yield "termination", shell.cut(box(7.62,.9,1.9,6.9,4.4,2.15)).val()
    yield "black", box(7.62,1.4,2.1,4.9,4.3,.62).val()
    yield "cream", box(19.05,4.1,1.6,6,7.8,5).cut(box(19.05,2.7,2.24,4.85,5.6,3.66)).val()
    for x in (18.05,20.05):
        yield "termination", box(x,3.54,4,.5,4,.5).val()
    yield "led", box(20.955,29.21,1.6,1.6,.8,.65).val()
    for x,y in [(13.33,2.16),(15.24,2.16),(13.34,14.61),(4.44,9.52),(13.97,12.06)]:
        yield "cream", box(x,y,1.6,.83,1.6,.6).val()
