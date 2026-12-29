"""Horizontal MORNSUN module without heatsink. Top view indexed from Ctrl."""
PART = "electronic_module_dc_dc_converter_5_volt_3_amp_mornsun_urb2405ymd_15wr3"
MPN = "URB2405YMD-15WR3"
REVIEWED_FOOTPRINT = "OOMP_Custom:" + PART
ONLINE_DRAWING = "https://www.alldatasheet.com/html-pdf/1106403/MORNSUN/URB2405YMD-15WR3/1783/5/URB2405YMD-15WR3.html"
PACKAGE = "urb_ymd_15wr3"
BOUNDS = [25.4, 25.4, 15.8]
MATERIALS = {
    "coating": ("plastic", [.026, .025, .029], .49),
    "base": ("plastic", [.011, .012, .013], .54),
    "termination": ("metal", [.81, .61, .25], .29),
    "legend": ("plastic", [.83, .81, .77], .52),
}
XY = [(-10.16, -10.16), (-10.16, -2.54), (-10.16, 2.54),
      (10.16, 10.16), (10.16, 0.), (10.16, -10.16)]


def solids():
    import cadquery as cq

    case = cq.Workplane("XY", origin=(0, 0, 4.50)).rect(25.4, 25.4).extrude(11.29)
    yield "coating", case.edges("|Z").fillet(.55).edges(">Z").fillet(.65).val()
    yield "base", cq.Workplane("XY", origin=(0, 0, 4.1)).rect(24.95, 24.95).extrude(.4).val()
    for x, y in XY:
        pin = cq.Workplane("XY", origin=(x, -y, 0)).circle(.5).extrude(4.1)
        yield "termination", pin.edges("<Z").chamfer(.08).val()
    label = cq.Workplane("XY", origin=(0, 5, 15.79)).text(
        "MORNSUN", 2.4, .01, font="Arial", kind="bold", combine=False)
    for glyph in label.val().Solids():
        yield "legend", glyph
