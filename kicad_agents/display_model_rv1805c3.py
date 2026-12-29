"""Micro Crystal C3 per RV-1805-C3 v6.4 pp. 1–2, index at lower left."""
from kicad_agents.display_model_rv3028c7 import MATERIALS, INK

PART = "electronic_ic_clock_management_real_time_clock_son_10_micro_crystal_rv_1805_c3_ta_qc"
PACKAGE = "micro_crystal_c3"
BOUNDS = [3.7, 2.5, .9]
PAGE = 2
MARKING = dict(policy="verified_literal", text="1805", maximum_width_mm=1.34,
               maximum_height_mm=.42, offset_x_mm=.63, offset_y_mm=-.39, physical_aspect=True)


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x,y,z)).box(w,d,h,centered=(True,True,False))

    core = box(0,0,.02,3.7,2.5,.68).edges("|Z").fillet(.045)
    for y in (-1,1):
        for i in range(-2,3):
            pad = box(.8*i,y*.975,0,.3,.55,.02)
            if (i,y) == (-2,-1):
                pad = pad.edges("|Z and >X and >Y").chamfer(.086)
            edge = box(.8*i,y*1.24,.02,.3,.02,.68)
            core = core.cut(edge)
            yield "termination", pad.union(edge).val()
    yield "ceramic", core.val()
    lid = box(0,0,.7,3.58,2.36,.198).edges("|Z").fillet(.106)
    yield "coating", lid.edges(">Z").fillet(.026).val()
    yield "pin_indicator", cq.Workplane("XY",origin=(-1.17,-.54,.898)).circle(.15).extrude(.002).val()
