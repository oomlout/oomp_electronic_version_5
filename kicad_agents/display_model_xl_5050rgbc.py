"""XINGLIGHT XL-5050RGBC p.9, blue cathode at the lower right."""
PART = "electronic_led_5050_rgb_independent_xinglight_xl_5050rgbc"
PACKAGE = "xl_5050rgbc"
BOUNDS = [5.4, 5., 1.6]
PAGE = 9
MATERIALS = {"ceramic": ("plastic", [.94, .90, .84], .37),
             "diffuser": ("lens", [.93, .89, .76], .24),
             "termination": ("metal", [.79, .77, .72], .29)}


def solids():
    import cadquery as cq

    def outline(a):
        return [(-a, -a), (a-.94, -a), (a, -a+.94), (a, a), (-a, a)]

    housing = (cq.Workplane("XY", origin=(0, 0, .2)).polyline(outline(2.43)).close()
               .workplane(offset=.42).polyline(outline(2.50)).close()
               .workplane(offset=.98).polyline(outline(2.46)).close().loft(ruled=True))
    pocket = (cq.Workplane("XY", origin=(0, 0, .85)).circle(1.59)
              .workplane(offset=.78).circle(1.90).loft())
    yield "ceramic", housing.cut(pocket).val()
    fill = (cq.Workplane("XY", origin=(0, 0, .91)).circle(1.61)
            .workplane(offset=.66).circle(1.87).loft())
    yield "diffuser", fill.val()
    for y in (-1.6, 0., 1.6):
        plate = (cq.Workplane("XY", origin=(0, y*.51, .88))
                 .box(2.95, .74, .06).intersect(pocket))
        yield "termination", plate.val()
        lead = (cq.Workplane("XZ", origin=(0, y+.45, 0))
                .polyline([(1.70, 0), (2.7, 0), (2.7, .59), (2.48, .59),
                           (2.48, .42), (2.51, .42), (2.51, .20), (1.70, .20)])
                .close().extrude(.90).edges("|Y and >X").fillet(.16))
        yield "termination", lead.val()
        yield "termination", lead.mirror("YZ").val()
