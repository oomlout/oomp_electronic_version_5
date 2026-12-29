"""Melexis MLX90640ESF-BAA. TO-39 tab down, from the optical side."""
PART = "electronic_sensor_infrared_thermal_array_32_x_24_pixel_to_39_melexis_mlx90640esf_baa_000_tu"
PACKAGE = "mlx90640_baa"
PAGE = 58
BOUNDS = [9.30, 10.11, 11.70]
MATERIALS = {
    "termination": ("metal", [.72, .49, .21], .27),
    "seal": ("plastic", [.018, .013, .024], .19),
    "barrel": ("metal", [.028, .025, .033], .41),
    "window": ("metal", [.067, .059, .086], .11),
    "legend": ("plastic", [.53, .51, .47], .49),
}


def solids():
    import cadquery as cq

    def ring(r, z, height, bore=0):
        wp = cq.Workplane("XY", origin=(0, 0, z)).circle(r)
        return (wp.circle(bore) if bore else wp).extrude(height)

    base = ring(4.57, 6., .40)
    tab = cq.Workplane("XY", origin=(0, -4.96, 6.)).rect(.8, 1.).extrude(.4).edges("|Z").fillet(.12)
    base = base.union(tab)
    for x, y in ((1.12, -2.70), (1.12, 2.70), (-1.12, 2.70), (-1.12, -2.70)):
        yield "termination", ring(.225, 0, 6.).translate((x, y, 0)).val()
        if x > 0 or y < 0:
            base = base.cut(ring(.56, 5.99, .22).translate((x, y, 0)))
            yield "seal", ring(.56, 6., .21).translate((x, y, 0)).val()
    yield "termination", base.val()
    yield "barrel", ring(4.12, 6.40, .45).val()
    housing = ring(4.65, 6.85, 4.85).edges(">Z").chamfer(.50)
    recess = (cq.Workplane("XY", origin=(0, 0, 10.90)).circle(1.3)
              .workplane(offset=.80).circle(3.17).loft())
    # Preserve all four cardinal vertices even on coarse triangulations.
    shell = housing.cut(recess).cut(ring(1.3, 10.81, .1))
    quadrant = cq.Workplane("XY", origin=(5, 5, 9)).box(10, 10, 10)
    quarter = shell.intersect(quadrant)
    complete = quarter
    for angle in (90, 180, 270):
        complete = complete.union(quarter.rotate((0, 0, 0), (0, 0, 1), angle), clean=False)
    yield "barrel", complete.val()
    yield "window", ring(1.297, 10.81, .064).val()

    # Fixed prefix only. Project onto the cylindrical wall, never onto the lens.
    band = ring(4.656, 7.14, 2., 4.649)
    line = cq.Workplane("XZ", origin=(0, -4.30, 8.03)).text("0AA", 1.06, .5, font="Arial", combine=False)
    for char in line.val().Solids():
        for solid in char.intersect(band.val()).Solids():
            yield "legend", solid.rotate((0, 0, 0), (0, 0, 1), 30)
