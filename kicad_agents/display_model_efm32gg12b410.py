"""Series 1 EFM32GG12 preliminary 0.5, tables 6.1/6.2 and fig 6.3."""
PART = "electronic_ic_microcontroller_arm_cortex_m4_bga_120_silicon_labs_efm32gg12b410f1024gl120_a"
MPN = "EFM32GG12B410F1024GL120-A"
REVIEWED_FOOTPRINT = "OOMP_Custom:" + PART
ONLINE_DRAWING = "https://www.alldatasheet.com/html-pdf/2294549/SILABS/EFM32GG12/56153/216/EFM32GG12.html"
PACKAGE = "efm32gg12b410"
BOUNDS = [7., 7., .84]
MATERIALS = {
    "coating": ("plastic", [.026, .027, .028], .53),
    "substrate": ("plastic", [.016, .061, .043], .45),
    "termination": ("metal", [.71, .70, .68], .33),
    "legend": ("plastic", [.53, .52, .50], .55),
}


def solids():
    import cadquery as cq

    body = cq.Workplane("XY", origin=(0, 0, .6145)).box(6.98, 6.98, .449)
    yield "coating", body.edges(">Z").fillet(.032).val()
    yield "substrate", cq.Workplane("XY", origin=(0, 0, .285)).box(7, 7, .21).val()
    ball = cq.Workplane("XY", origin=(0, 0, .125)).sphere(.125).val()
    for row in range(13):
        for col in range(13):
            if min(row, col, 12-row, 12-col) < 3:
                yield "termination", ball.translate(((col-6)*.5, (6-row)*.5, 0))
    yield "legend", cq.Workplane("XY", origin=(-3, 3, .839)).circle(.17).extrude(.001).val()
    line = cq.Workplane("XY", origin=(0, 2.28, .839)).text(
        "EFM32", .93, .001, font="Times New Roman", kind="italic", combine=False)
    for glyph in line.val().Solids():
        yield "legend", glyph
