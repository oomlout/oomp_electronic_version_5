"""Cree CLX6F-FKC page 7, top view with blue cathode upper left."""
PART = "electronic_led_3535_rgb_independent_cree_led_clx6f_fkc_ck1n1d1bb7d3d3"
PACKAGE = "clx6f_fkc"
BOUNDS = [3.50, 3.40, 2.80]
PAGE = 7
MATERIALS = {"ceramic": ("plastic", [.84, .80, .75], .38),
             "coating": ("plastic", [.046, .041, .048], .45),
             "diffuser": ("lens", [.91, .85, .75], .31),
             "termination": ("metal", [.71, .69, .66], .28)}


def solids():
    import cadquery as cq

    def outline(a):
        return [(-a, -a), (a, -a), (a, a), (-a+.4, a), (-a, a-.4)]

    body = (cq.Workplane("XY", origin=(0, 0, .24)).rect(3., 3.16)
            .workplane(offset=1.16).rect(3.08, 3.36).loft())
    yield "ceramic", body.edges("|X").fillet(.04).val()
    crown = (cq.Workplane("XY", origin=(0, 0, 1.60)).polyline(outline(1.70)).close()
             .workplane(offset=1.19).polyline(outline(1.64)).close().loft())
    lens = cq.Workplane("XY", origin=(0, 0, 2.59)).box(2.9, 2.9, .42).edges("|Z").fillet(1.02)
    yield "ceramic", cq.Workplane("XY", origin=(0, 0, 1.50)).box(3.06, 3.35, .20).val()
    yield "coating", crown.cut(lens).val()
    yield "diffuser", lens.edges(">Z").fillet(.02).val()
    for y in (-1., 0., 1.):
        lead = (cq.Workplane("XZ", origin=(0, y+.3, 0))
                .polyline([(1., 0), (1.75, 0), (1.75, 1.60), (1.53, 1.60),
                           (1.53, 1.40), (1.55, 1.40), (1.55, .2), (1., .2)])
                .close().extrude(.60).edges("|Y and >X").fillet(.145))
        yield "termination", lead.val()
        yield "termination", lead.mirror("YZ").val()
