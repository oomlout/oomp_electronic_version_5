"""Everlight DMO-0000008 rev 3 page 6 in KiCad footprint orientation."""
PART = "electronic_ic_sensor_infrared_receiver_smd_4_everlight_irm_h638t_tr2"
PACKAGE = "everlight_irm_h6xxt"
BOUNDS = [7.0, 5.0, 4.0]
PAGE = 6
MATERIALS = {"coating": ("plastic", [.010, .008, .017], .26),
             "ceramic": ("plastic", [.013, .010, .024], .135),
             "termination": ("metal", [.70, .69, .65], .27)}


def solids():
    import cadquery as cq
    body = (cq.Workplane("XY", origin=(0, 0, .06)).rect(3.82, 4.82)
            .workplane(offset=.70).rect(4., 5.)
            .workplane(offset=1.74).rect(3.73, 4.82).loft(ruled=True))
    yield "coating", body.val()
    dome = cq.Solid.makeSphere(1.50, angleDegrees1=0, angleDegrees2=90)
    stretch = cq.Matrix([[3.4/3, 0, 0, 0], [0, 1, 0, .88], [0, 0, 1, 2.50]])
    yield "ceramic", dome.transformGeometry(stretch)
    for side in (-1, 1):
        profile = [(side*x, z) for x, z in [
            (1.88, .60), (2.42, .60), (2.55, .16), (2.71, 0), (3.50, 0),
            (3.50, .20), (2.81, .20), (2.72, .29), (2.60, .71),
            (2.49, .80), (1.88, .80)]]
        for y in (-1.27, 1.27):
            yield "termination", (cq.Workplane("XZ", origin=(0, y+.25, 0))
                                  .polyline(profile).close().extrude(.50)
                                  .edges("|Y").fillet(.055).val())
