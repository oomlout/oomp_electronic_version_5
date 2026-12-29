"""Display geometry in mm. See the definition for measured and estimated details."""
PART = "electronic_switch_tactile_through_hole_right_angle_sparkfun_com_10791"
PACKAGE = "com_10791"
BOUNDS = [8.5, 5.3, 8.55]
PAGE = 1
MATERIALS = {
    'coating': ('plastic', [0.018, 0.019, 0.024], 0.39),
    'termination': ('metal', [0.7, 0.69, 0.66], 0.31),
    'button': ('plastic', [0.03, 0.029, 0.033], 0.45),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    def disc(x, y, z, r, h):
        return cq.Workplane("XY", origin=(x, y, z)).circle(r).extrude(h)

    yield 'coating', box(0, .18, 4.25, 6.78, 3.94, 4.2).edges().fillet(.13).val()
    yield 'button', box(0, -2.35, 6, 3, 1.6, 1.5).edges().fillet(.18).val()
    plate = box(0, -1.98, 4.25, 7.4, .34, 4.3).edges('|Y').fillet(.32)
    yield 'termination', plate.cut(box(0, -2, 5.85, 3.3, .6, 1.8)).val()
    for s in (-1, 1):
        yield 'coating', box(2.48*s, -2.15, 5.72, .78, .3, 2).edges('|Y').fillet(.36).val()
        yield 'termination', box(2.5*s, -.85, .7, .5, .3, 3.65).edges('<Z').chamfer(.05).val()
        yield 'termination', box(3.53*s, .13, 4.25, .34, 4.04, 4.3).edges('|X').fillet(.19).val()
        profile = [(3.35,0),(3.65,0),(3.65,.82),(4.25,2.05),(3.65,3.3),(3.65,4.25),
                   (3.35,4.25),(3.35,3.23),(3.91,2.05),(3.35,.89)]
        leg = cq.Workplane('XZ', origin=(0, 2.15, 0)).polyline([(s*x,z) for x,z in profile]).close().extrude(1)
        yield 'termination', leg.val()

MPN = "COM-10791"
REVIEWED_FOOTPRINT = "OOMP_Custom:" + PART
ONLINE_DRAWING = "https://cdn.sparkfun.com/datasheets/Components/Switches/SW016.JPG"
