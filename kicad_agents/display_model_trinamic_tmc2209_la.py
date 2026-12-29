"""TMC2209-LA, Rev 1.08 section 22. The TMC2208 uses a different slug."""
PART = "electronic_ic_driver_stepper_motor_qfn_28_ep_trinamic_tmc2209_la"
PACKAGE = "qfn_28_ep_3_7_mm"
BOUNDS = [5., 5., .85]
PAGE = 84
MARKING = dict(policy="verified_literal", text="TMC2209-LA", physical_aspect=True,
               maximum_width_mm=3.4, maximum_height_mm=.55, offset_y_mm=.25)
INK = ("plastic", [.53, .51, .48], .46)
MATERIALS = {
    "coating": ("plastic", [.021, .020, .023], .47),
    "termination": ("metal", [.73, .71, .67], .32),
    "pin_indicator": INK,
}


def solids():
    import cadquery as cq
    body = cq.Workplane("XY", origin=(0, 0, .035)).rect(5, 5).extrude(.815)
    body = body.edges("|Z").fillet(.055).edges(">Z").fillet(.045)
    frame = [cq.Workplane("XY").rect(3.7, 3.7).extrude(.203).val()]
    for axis in (-1, 1):
        for index in range(-3, 4):
            x, y = 2.3 * axis, .5 * index
            frame.append(cq.Workplane("XY", origin=(x, y, 0)).rect(.4, .25).extrude(.203).val())
            frame.append(cq.Workplane("XY", origin=(y, x, 0)).rect(.25, .4).extrude(.203).val())
    dot = cq.Workplane("XY", origin=(-1.87, 1.87, .83)).circle(.19).extrude(.02)
    yield "coating", body.cut(cq.Compound.makeCompound(frame)).cut(dot).val()
    yield "pin_indicator", dot.val()
    for pad in frame:
        yield "termination", pad
