"""Molex SD-1462000001 C3 sheet 1. Right feed, left marking."""
PART = "electronic_antenna_chip_40_mm_x_5_mm_lte_molex_1462000001"
PACKAGE = "molex_1462000001"
PAGE = 2
BOUNDS = [40., 5., 5.]
MARKING = dict(policy="verified_literal", text="146200\nMOLEX", physical_aspect=True,
               maximum_width_mm=3.20, maximum_height_mm=2.4, offset_x_mm=-16.8, offset_y_mm=-.79)
INK = ("plastic", [.018, .017, .019], .51)
MATERIALS = {
    "termination": ("metal", [.85, .83, .78], .35),
    "coating": ("plastic", [.84, .81, .72], .40),
    "pin_indicator": INK,
}


def solids():
    import cadquery as cq

    body = cq.Workplane("XY", origin=(0,0,.007)).box(40,5,4.993,centered=(True,True,False))
    yield "coating", body.edges().fillet(.038).val()
    for x,y,w,d in [(-19,0,2,5), (10.5,0,1,5), (12.5,-1.5,1,2), (19,0,2,5)]:
        yield "termination", cq.Workplane("XY").center(x,y).box(w,d,.007,centered=(True,True,False)).val()
    tri = cq.Workplane("XY",origin=(-19,-1.47,5)).polyline([(-.39,.34),(.39,.34),(0,-.34)]).close()
    yield "pin_indicator", tri.polyline([(-.27,.26),(.27,.26),(0,-.21)]).close().extrude(.0005).val()
