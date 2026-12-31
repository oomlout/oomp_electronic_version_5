"""NPI75C221KTRF display model. NIC Components NPI__C series via Datasheet Archive, PDF p. 1 (catalogue p. 53) package, code and land dimensions, p. 6 (58) case 75 electrical table, p. 10 (116) current definition."""
PART = "electronic_inductor_npi75c_surface_mount_220_micro_henry_nic_components_npi75c221ktrf"
PACKAGE = "nic_npi75c221ktrf"
BOUNDS = [7.8, 7.0, 5.0]
PAGE = 1
MATERIALS = {"coating": ("plastic", [.037, .035, .036], .42),
             "termination": ("metal", [.68, .67, .63], .30)}
MATERIALS["winding"] = ("metal", [.47, .126, .05], .29)


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h, radius):
        return (cq.Workplane("XY").box(w, d, h).edges().fillet(radius)
                .translate((x, y, z + h/2)).val())

    def disc(x, y, z, radius, depth):
        return cq.Workplane("XY", origin=(x, y, z)).circle(radius).extrude(depth).val()


    # Illustration of NIC catalogue p. 53 with the two wire notches along X.
    def flange(z, height):
        core = cq.Workplane("XY", origin=(0,0,z)).circle(3.90).extrude(height)
        core = core.intersect(cq.Workplane("XY", origin=(0,0,z)).box(8., 7., height, centered=(True,True,False)))
        for sign in (-1, 1):
            core = core.cut(cq.Workplane("XY", origin=(sign*3.61,0,z)).circle(.50).extrude(height))
        return core.edges("|Z").fillet(.085).edges(">Z").fillet(.035)
    yield "coating", flange(4.14, .86).val()
    yield "coating", flange(.14, .90).val()
    yield "coating", disc(0,0,1.04,2.02,3.10)
    yield "winding", (cq.Workplane("XY", origin=(0,0,1.04))
                      .circle(3.11).circle(2.02).extrude(3.10).val())
    for i in range(12):
        yield "winding", cq.Solid.makeTorus(3.16, .125, (0,0,1.17+i*.258))
    for sign in (-1, 1):
        metal = cq.Workplane("XY").circle(3.92).extrude(.16)
        metal = metal.intersect(cq.Workplane("XY", origin=(sign*2.67,0,.08)).box(2.46,7.,.17))
        yield "termination", metal.edges("|Z").fillet(.046).val()
