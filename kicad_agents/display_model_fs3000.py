"""FS3000-1005. Inlet at positive Y, per Renesas pp. 3 and 11."""
PART = "electronic_module_sensor_air_velocity_renesas_fs3000_1005"
PACKAGE = "fs3000"
BOUNDS = [9., 8., 4.]
PAGE = 11
MARKING = dict(policy="verified_literal", text="1005", physical_aspect=True,
               maximum_width_mm=3.75, maximum_height_mm=1.16,
               offset_x_mm=.52, offset_y_mm=2.18)
INK = ("plastic", [.59, .51, .41], .48)
MATERIALS = {
    "coating": ("plastic", [.037, .030, .027], .51),
    "substrate": ("plastic", [.068, .047, .027], .42),
    "termination": ("metal", [.87, .57, .17], .26),
    "pin_indicator": INK,
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x,y,z)).box(w,d,h,centered=(True,True,False))

    yield "substrate", box(0,0,.045,7.8,8,1.555).val()
    for s in (-1,1):
        for i in range(-2,3):
            w = 2.1 if s == -1 and not i else 1.55
            yield "termination", box(s*(3.9-w/2),1.27*i,0,w,.8,.045).val()
        yield "termination", box(0,s*3.22,0,2,1.56,.045).edges("|Z").fillet(.35).val()
        yield "coating", box(s*3.45,0,1.6,.9,7.6,2.03).val()
    hood = box(0,0,.36,9,7.6,3.638).edges("|Y").fillet(.26)
    bore = box(0,0,0,7.8,8,3.63).edges("|Y").fillet(.18)
    pit = cq.Workplane("XY", origin=(0,0,4.82)).sphere(1.05)
    yield "coating", hood.cut(bore).cut(pit).val()
    yield "coating", box(0,0,1.6,3.2,3.5,.18).val()
    mark = [(-2.94,2.76),(-1.74,2.76),(-2.34,1.72)]
    yield "pin_indicator", cq.Workplane("XY", origin=(0,0,3.998)).polyline(mark).close().extrude(.002).val()
