"""SparkFun PRT-11892. BAT-BLH-001 sheet metal outline and photo 2, empty."""
PART = "electronic_battery_holder_cr2032_surface_mount_4_leg_sparkfun_prt_11892"
PACKAGE = "bat_blh_001"
BOUNDS = [22.9, 15.3, 4.2]
PAGE = 1
MATERIALS = {"termination": ("metal", [.66, .64, .60], .29)}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x,y,z)).box(w,d,h,centered=(True,True,False))

    # 0.25 mm sheet. Two round reliefs free the spring tongues.
    roof = (cq.Workplane("XY", origin=(0,0,3.95)).moveTo(-7.5,7.65)
            .lineTo(7.5,7.65).lineTo(10.55,4.95).lineTo(10.55,-4.25)
            .lineTo(5.55,-7.65).threePointArc((0,-6.05),(-5.55,-7.65))
            .lineTo(-10.55,-4.25).lineTo(-10.55,4.95).close().extrude(.25))
    for x in (-5.55,5.55):
        hole = cq.Workplane("XY", origin=(x,2.85,3.9)).circle(3.10).extrude(.4)
        roof = roof.cut(hole).cut(box(x,-1.1,3.9,3.42,8.6,.4))
    yield "termination", roof.val()
    for s in (-1,1):
        x = s*5.55
        strip = (cq.Workplane("XY",origin=(x,-5.4,3.95)).moveTo(-1.60,0)
                 .lineTo(1.60,0).lineTo(1.60,8.1).threePointArc((0,9.70),(-1.60,8.1))
                 .close().extrude(.25).rotate((0,-5.4,3.95),(1,-5.4,3.95),-6.5))
        yield "termination", strip.val()
        yield "termination", box(s*10.425,.35,.75,.25,9.20,3.20).val()
        for y in (-1.55,1.55):
            leg = box(s*10.425,y,0,.25,2.,.75)
            foot = box(s*11.,y,0,.90,2.,.25)
            yield "termination", leg.union(foot).edges("|Y and <Z").fillet(.09).val()
