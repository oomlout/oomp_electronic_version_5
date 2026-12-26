"""Datasheet-shaped geometry for the second unmatched-component population pass.

This module deliberately stays in the populate/extra-detail layer.  It adds
the physical information needed for useful drawings without asserting a later
project match or inventing a KiCad library identity.
"""


def _pin_map(names):
    pins = {}
    for index, name in enumerate(names, 1):
        lowered = str(name).lower()
        pin_type = "signal"
        if lowered in {"gnd", "vss", "vssa", "dgnd", "agnd", "vssd"}:
            pin_type = "gnd"
        elif lowered in {"vcc", "vdd", "vdda", "avdd", "dvdd", "vin", "vcc_io", "v_bckp", "vcc_rf", "vddl", "vddd"}:
            pin_type = "power"
        elif lowered in {"nc", "reserved"}:
            pin_type = "no_connect"
        pins[f"pin_{index}"] = {"number": str(index), "name": str(name), "type": pin_type}
    return pins


def _gullwing(names, body=(4.9, 3.9), overall=(6.0, 5.0), pad_width=0.7, pin_one=True, pitch=None):
    """Create a top-view two-row package drawing for SO/MSOP/VSSOP/SOT parts."""
    count = len(names)
    left_count = (count + 1) // 2
    right_count = count - left_count
    body_w, body_h = body
    overall_w, overall_h = overall
    pin_length = max(0.55, (overall_w - body_w) / 2)
    pins = []
    for index in range(left_count):
        y = body_h / 2 - (index + 0.5) * body_h / max(left_count, 1) if pitch is None else ((left_count - 1) / 2 - index) * pitch
        pins.append([str(index + 1), "left", -(body_w + pin_length) / 2, y, pin_length, pad_width])
    for index in range(right_count):
        y = body_h / 2 - (index + 0.5) * body_h / max(right_count, 1) if pitch is None else ((right_count - 1) / 2 - index) * pitch
        pins.append([str(count - index), "right", (body_w + pin_length) / 2, y, pin_length, pad_width])
    drawing = {
        "overall": list(overall),
        "body": list(body),
        "pins": pins,
    }
    if pin_one:
        drawing["pin_one"] = [-(body_w / 2) + 0.35, (body_h / 2) - 0.35]
    return drawing


def _soic(names, body_length, body_width, overall_width, pad_width=0.42):
    """Return a narrow-body SOIC top view in the conventional vertical pose."""
    count = len(names)
    per_side = count // 2
    pins = []
    for index in range(per_side):
        y = body_length / 2 - (index + 0.5) * body_length / per_side
        pins.append([str(index + 1), "left", -overall_width / 2 + (overall_width - body_width) / 4, y, (overall_width - body_width) / 2, pad_width])
        pins.append([str(count - index), "right", overall_width / 2 - (overall_width - body_width) / 4, y, (overall_width - body_width) / 2, pad_width])
    return {
        "overall": [overall_width, body_length],
        "body": [body_width, body_length],
        "pins": pins,
        "pin_one": [-body_width / 2 + 0.35, body_length / 2 - 0.35],
    }


def _winbond_ux():
    """W25Q16JV UX package, top view; dimensions are nominal millimetres."""
    pins = []
    for index in range(4):
        y = 0.75 - 0.5 * index
        pins.extend([[str(index + 1), 'left', -1.275, y, 0.45, 0.25],
                     [str(8 - index), 'right', 1.275, y, 0.45, 0.25]])
    return {'overall': [3.0, 2.0], 'body': [3.0, 2.0],
            'pins': pins, 'pin_one': [-1.25, 0.75]}


def _sot363():
    """Official SOT-363/SC-88 top view: 1/2/3 below, 6/5/4 above."""
    body_w, body_h = 2.0, 1.25
    overall_w, overall_h = 2.0, 2.15
    pad_length = (overall_h - body_h) / 2
    pins = []
    for number, x in zip(("1", "2", "3"), (-0.65, 0.0, 0.65)):
        pins.append([number, "bottom", x, -body_h / 2 - pad_length / 2, 0.30, pad_length])
    for number, x in zip(("6", "5", "4"), (-0.65, 0.0, 0.65)):
        pins.append([number, "top", x, body_h / 2 + pad_length / 2, 0.30, pad_length])
    return {
        "overall": [overall_w, overall_h],
        "body": [body_w, body_h],
        "pins": pins,
        "pin_one": [-0.65, -body_h / 2 - pad_length / 2],
    }


def _qfp(names, body=(7.0, 7.0), overall=(9.7, 9.7), pad_width=0.32):
    """Create a square gull-wing package with standard top-view numbering.

    QFP pin 1 is at the upper-left corner.  From there the numbers continue
    down the left edge, across the bottom, up the right edge, and back across
    the top.  The former helper started at the lower-left corner and mirrored
    every side, which made the package drawing disagree with KiCad footprints.
    """
    count = len(names)
    per_side = count // 4
    body_w, body_h = body
    overall_w, overall_h = overall
    pin_x = (body_w + overall_w) / 4
    pin_y = (body_h + overall_h) / 4
    pins = []
    for index in range(per_side):
        y = body_h / 2 - (index + 0.5) * body_h / per_side
        pins.append([str(index + 1), "left", -pin_x, y, pin_y - body_h / 2, pad_width])
    for index in range(per_side):
        number = per_side + index + 1
        x = -body_w / 2 + (index + 0.5) * body_w / per_side
        pins.append([str(number), "bottom", x, -pin_y, pad_width, pin_y - body_h / 2])
    for index in range(per_side):
        number = per_side * 2 + index + 1
        y = -body_h / 2 + (index + 0.5) * body_h / per_side
        pins.append([str(number), "right", pin_x, y, pin_y - body_h / 2, pad_width])
    for index in range(per_side):
        number = per_side * 3 + index + 1
        x = body_w / 2 - (index + 0.5) * body_w / per_side
        pins.append([str(number), "top", x, pin_y, pad_width, pin_y - body_h / 2])
    return {
        "overall": list(overall),
        "body": list(body),
        "pins": pins,
        "pin_one": [-body_w / 2 + 0.45, body_h / 2 - 0.45],
    }


def _qfn(names, body=(4.0, 4.0), overall=(5.3, 5.3), exposed_pad=False):
    """Create a leadless square package with contacts on four edges."""
    count = len(names)
    side_counts = [count // 4] * 4
    for index in range(count % 4):
        side_counts[index] += 1
    body_w, body_h = body
    pin_x = overall[0] / 2 - 0.35
    pin_y = overall[1] / 2 - 0.35
    pins = []
    current = 1
    for side, side_count in zip(["bottom", "right", "top", "left"], side_counts):
        for index in range(side_count):
            fraction = (index + 0.5) / side_count
            if side in {"bottom", "top"}:
                x = -body_w / 2 + body_w * fraction
                y = -pin_y if side == "bottom" else pin_y
                pins.append([str(current), side, x, y, 0.42, 0.7])
            else:
                y = -body_h / 2 + body_h * fraction
                x = pin_x if side == "right" else -pin_x
                pins.append([str(current), side, x, y, 0.7, 0.42])
            current += 1
    drawing = {
        "overall": list(overall),
        "body": list(body),
        "pins": pins,
        "pin_one": [-body_w / 2 + 0.45, -body_h / 2 + 0.45],
    }
    if exposed_pad:
        drawing["boxes"] = [[0, 0, body_w * 0.42, body_h * 0.42]]
    return drawing


def _qfn24(names):
    """QFN-24 with the 0.5 mm pitch used by the CH342F package.

    The old generic QFN helper distributed contacts over the full body edge,
    which made a 4 x 4 mm QFN-24 look like a much coarser package.  The WCH
    package has six contacts on each side at 0.5 mm pitch.
    """
    body = (4.0, 4.0)
    overall = (5.2, 5.2)
    centres = (-1.25, -0.75, -0.25, 0.25, 0.75, 1.25)
    pins = []
    for index, x in enumerate(centres, 1):
        pins.append([str(index), "bottom", x, -2.25, 0.25, 0.60])
    for index, y in enumerate(centres, 7):
        pins.append([str(index), "right", 2.25, y, 0.60, 0.25])
    for index, x in enumerate(reversed(centres), 13):
        pins.append([str(index), "top", x, 2.25, 0.25, 0.60])
    for index, y in enumerate(reversed(centres), 19):
        pins.append([str(index), "left", -2.25, y, 0.60, 0.25])
    return {
        "overall": list(overall),
        "body": list(body),
        "pins": pins,
        "pin_one": [-1.25, -2.25],
    }


def _module(width, height, names, antenna=False, body=None):
    """Create a module/LGA outline with evenly distributed edge contacts."""
    body = body or (width * 0.82, height * 0.82)
    count = len(names)
    side_counts = [count // 4] * 4
    for index in range(count % 4):
        side_counts[index] += 1
    pins = []
    number = 1
    for side, side_count in zip(["left", "bottom", "right", "top"], side_counts):
        for index in range(side_count):
            fraction = (index + 0.5) / side_count
            if side in {"left", "right"}:
                x = -width / 2 + 0.25 if side == "left" else width / 2 - 0.25
                y = -height / 2 + height * fraction
                pins.append([str(number), side, x, y, 0.5, max(0.25, height / side_count * 0.45)])
            else:
                x = -width / 2 + width * fraction
                y = -height / 2 + 0.25 if side == "bottom" else height / 2 - 0.25
                pins.append([str(number), side, x, y, max(0.25, width / side_count * 0.45), 0.5])
            number += 1
    drawing = {"overall": [width, height], "body": list(body), "pins": pins,
               "pin_one": [-width / 2 + 0.6, -height / 2 + 0.6]}
    if antenna:
        drawing["boxes"] = [[0, height * 0.08, width * 0.62, height * 0.45]]
    return drawing


def _bmp388_lga10():
    """Bosch BMP388 bottom-view land pattern from the package drawing."""
    # Bosch's 2 x 2 mm package uses a 1.525 mm pad array.  The six pads on
    # the north/south edges are 0.275 x 0.250 mm and the four side pads are
    # 0.250 x 0.275 mm; these positions also agree with KiCad's Bosch LGA-10
    # footprint.
    pins = [
        ["1", "bottom", 0.25, -0.7625, 0.275, 0.250],
        ["2", "bottom", -0.25, -0.7625, 0.275, 0.250],
        ["3", "left", -0.7625, -0.5, 0.250, 0.275],
        ["4", "left", -0.7625, 0.0, 0.250, 0.275],
        ["5", "left", -0.7625, 0.5, 0.250, 0.275],
        ["6", "top", -0.25, 0.7625, 0.275, 0.250],
        ["7", "top", 0.25, 0.7625, 0.275, 0.250],
        ["8", "right", 0.7625, 0.5, 0.250, 0.275],
        ["9", "right", 0.7625, 0.0, 0.250, 0.275],
        ["10", "right", 0.7625, -0.5, 0.250, 0.275],
    ]
    return {
        "overall": [2.0, 2.0],
        "body": [1.8, 1.8],
        "pins": pins,
        "pin_one": [0.25, -0.7625],
        "circles": [[0.4, -0.4, 0.10]],
    }


def _two_pin_crystal(length, width):
    """Two-pad ceramic crystal, with contacts at the short ends."""
    pad_length = min(0.65, length * 0.18)
    pad_width = width * 0.62
    x = length / 2 - pad_length / 2
    return {
        "overall": [length, width],
        "body": [length - pad_length * 1.7, width - 0.30],
        "pins": [
            ["1", "left", -x, 0.0, pad_length, pad_width],
            ["2", "right", x, 0.0, pad_length, pad_width],
        ],
        "pin_one": [-x, 0.0],
    }


def _chip_passive(length, width):
    """Simple two-terminal rectangular chip package with end contacts."""
    pad_length = min(0.55, length * 0.18)
    x = length / 2 - pad_length / 2
    return {
        "overall": [length, width],
        "body": [length - pad_length * 1.7, width * 0.68],
        "pins": [
            ["1", "left", -x, 0.0, pad_length, width * 0.72],
            ["2", "right", x, 0.0, pad_length, width * 0.72],
        ],
        "pin_one": [-x, 0.0],
    }



def _tc33x2_trimmer():
    """Bourns TC33X-2 3 mm top-adjust J-lead trimmer."""
    return {
        "overall": [3.8, 3.6],
        "body": [3.0, 2.8],
        "pins": [
            ["1", "bottom", -1.25, -1.55, 0.55, 0.65],
            ["2", "bottom", 0.0, -1.55, 0.55, 0.65],
            ["3", "bottom", 1.25, -1.55, 0.55, 0.65],
        ],
        "circles": [[0.0, 0.1, 0.78]],
        "pin_one": [-1.25, -1.55],
    }


def _lis3dh_lga16():
    """ST LIS3DH LGA-16: 5/3/5/3 pads around a 3 mm square body."""
    pins = []
    for number, y in zip(range(1, 6), (-1.0, -0.5, 0.0, 0.5, 1.0)):
        pins.append([str(number), "left", -1.4, y, 0.5, 0.36])
    for number, x in zip(range(6, 9), (-0.5, 0.0, 0.5)):
        pins.append([str(number), "bottom", x, 1.4, 0.36, 0.5])
    for number, y in zip(range(9, 14), (1.0, 0.5, 0.0, -0.5, -1.0)):
        pins.append([str(number), "right", 1.4, y, 0.5, 0.36])
    for number, x in zip(range(14, 17), (0.5, 0.0, -0.5)):
        pins.append([str(number), "top", x, -1.4, 0.36, 0.5])
    return {
        # The 3.0 mm body is retained, but the view box includes the pads
        # underneath the package so labels and contacts are not clipped.
        "overall": [3.4, 3.4],
        "body": [2.2, 2.2],
        "pins": pins,
        "pin_one": [-1.0, -1.0],
    }


def _adxl345_lga14():
    """ADI CC-14-1 top view: six pads on each long edge and one end pad."""
    pins = []
    for number, x in zip(range(1, 7), (-2.25, -1.35, -0.45, 0.45, 1.35, 2.25)):
        pins.append([str(number), "top", x, 1.5, 0.5, 0.55])
    pins.append(["7", "left", -2.1, 0.0, 0.55, 0.5])
    for number, x in zip(range(8, 14), (2.25, 1.35, 0.45, -0.45, -1.35, -2.25)):
        pins.append([str(number), "bottom", x, -1.5, 0.5, 0.55])
    pins.append(["14", "right", 2.1, 0.0, 0.55, 0.5])
    return {
        # ADXL345 is a 5 x 3 mm LGA; its bottom lands extend beyond the body
        # in the drawing, so the diagram envelope is deliberately larger.
        "overall": [5.2, 3.8],
        "body": [4.1, 2.46],
        "pins": pins,
        "pin_one": [-1.65, 1.0],
    }


def _button(width, depth, pin_count=4, body=None):
    body = body or (width * 0.72, depth * 0.72)
    pins = []
    if pin_count == 2:
        pins = [["1", "left", -width / 2 + 0.35, 0, 0.7, 0.7],
                ["2", "right", width / 2 - 0.35, 0, 0.7, 0.7]]
    else:
        pins = [["1", "left", -width / 2 + 0.35, -depth * 0.28, 0.7, 0.7],
                ["2", "left", -width / 2 + 0.35, depth * 0.28, 0.7, 0.7],
                ["3", "right", width / 2 - 0.35, depth * 0.28, 0.7, 0.7],
                ["4", "right", width / 2 - 0.35, -depth * 0.28, 0.7, 0.7]]
    return {"overall": [width, depth], "body": list(body), "pins": pins,
            "circles": [[0, 0, min(width, depth) * 0.16]],
            "pin_one": [-width / 2 + 0.35, -depth * 0.28]}


def _set(part, *, dimensions, pins, drawing, reference=None, url=None):
    part["dimensions_mm"] = dict(dimensions)
    part["pins"] = _pin_map(pins)
    part["package_drawing"] = drawing
    if reference:
        part["dimension_reference"] = reference
    if url:
        part["datasheet_url"] = url


def main(**kwargs):
    extras_dict = kwargs.get("extras_dict", {})

    # The nominal outlines replace generic placeholder dimensions. Keep
    # maximum envelopes and process allowances in the footprint recipes.
    micron = extras_dict.get("electronic_ic_memory_spi_nand_flash_1_gbit_updfn_8_micron_mt29f1g01abafdwb")
    if micron is not None:
        micron["dimensions_mm"] = dict(length=8.0, width=6.0, height=0.65)
        micron["dimension_reference"] = dict(document="Micron Rev H p59 Fig 37 WB",
                                            notes="8 x 6 mm nominal. Height 0.65 mm maximum. No centre pad.")
    for suffix, doc, dimensions in [
        ("spdt_hongfa_hf32f_012_zs3", "HF32F p3 changeover", (18.4, 10.2, 15.3)),
        ("spst_no_hongfa_hf49fd_012_1h11", "HF49FD p2 1HX1", (20., 5., 12.5)),
        ("spst_no_hongfa_jzc_32f_012_hs3_555", "JZC-32F p3 1H", (18.4, 10.2, 15.3)),
    ]:
        relay = extras_dict.get("electronic_relay_through_hole_12_volt_coil_" + suffix)
        if relay is not None:
            relay["dimensions_mm"] = dict(zip(("length", "width", "height"), dimensions))
            relay["dimension_reference"] = dict(document="Hongfa " + doc,
                                               notes="Nominal case. PCB view reflected once from bottom.")
    relay = extras_dict.get("electronic_relay_through_hole_12_volt_coil_spdt_hongfa_hfd23_012_1zs")
    if relay is not None:
        relay["dimensions_mm"] = dict(length=12.5, width=7.5, height=10.0)
        relay["dimension_reference"] = dict(document="Hongfa HFD23 p3, 1Z bottom view",
                                           notes="Nominal case. Both COM terminals are connected internally.")
    receiver = extras_dict.get("electronic_ir_receiver_sip_3_36_khz_vishay_intertech_tsop4836")
    if receiver is not None:
        receiver["dimensions_mm"] = dict(length=6.0, width=5.6, height=6.95)
        receiver["pins"] = _pin_map(["OUT", "GND", "VS"])
        receiver["dimension_reference"] = dict(document="Vishay 82459 Rev 1.4 pp1,6",
                                              notes="Lens included. Body height excludes leads and board standoff.")

    # Exact packages with manufacturer drawings.
    exact = {
        "electronic_ic_microcontroller_8_bit_avr_qfn_32_5_mm_x_5_mm_microchip_atmega328p_mu": {
            "dimensions": {"length": 5.0, "width": 5.0, "height": 0.9},
            "pins": ["PD3", "PD4", "GND", "VCC", "GND", "VCC", "PB6", "PB7", "PD5", "PD6", "PD7", "PB0", "PB1", "PB2", "PB3", "PB4", "PB5", "AVCC", "ADC6", "AREF", "GND", "ADC7", "PC0", "PC1", "PC2", "PC3", "PC4", "PC5", "PC6/RESET", "PD0", "PD1", "PD2", "GND"],
            "drawing": None,
            "reference": {"document": "Microchip ATmega328/P datasheet DS40001984A pp11,17,19-20,437", "notes": "32M1-A QFN, nominal 5 x 5 x 0.9 mm, maximum height 1.0 mm, 0.5 mm pitch. Bottom pad must be grounded; represented as pad 33."},
            "url": "https://ww1.microchip.com/downloads/cn/DeviceDoc/cn604759.pdf",
        },
        "electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_3_microchip_mcp1700t_3302e_tt": {
            "dimensions": {"length": 2.9, "width": 1.3},
            "pins": ["GND", "VOUT", "VIN"],
            "drawing": _gullwing(["1", "2", "3"], body=(2.9, 1.6), overall=(4.2, 3.2), pad_width=0.42),
            "reference": {"document": "Microchip MCP1700 DS20001826F pp11,18", "notes": "SOT-23 pin 1 GND, pin 2 VOUT, pin 3 VIN; 2.90 x 1.30 mm nominal body. Package drawing is illustrative and unverified."},
            "url": "https://ww1.microchip.com/downloads/aemDocuments/documents/APID/ProductDocuments/DataSheets/MCP1700-Data-Sheet-20001826F.pdf",
        },
        "electronic_ic_converter_thermocouple_to_digital_converter_tssop_14_maxim_max31856": {
            "dimensions": {"length": 5.0, "width": 4.4, "height": 1.2},
            "pins": [str(index) for index in range(1, 15)],
            "drawing": _gullwing([str(index) for index in range(1, 15)], body=(5.0, 4.4), overall=(6.4, 6.4), pad_width=0.28),
            "reference": {"document": "Analog Devices MAX31856 datasheet, TSSOP-14 package", "notes": "14-lead TSSOP, 0.65 mm pitch."},
            "url": "https://www.analog.com/media/en/technical-documentation/data-sheets/max31856.pdf",
        },
        "electronic_ic_trusted_platform_module_trusted_platform_module_qfn_32_5_mm_x_5_mm_infineon_slb9670": {
            "dimensions": {"length": 5.0, "width": 5.0, "height": 0.9},
            "pins": [],
            "drawing": None,
            "reference": {"document": "Infineon SLB9670 datasheet rev 1.4, p15", "notes": "PG-VQFN-32-13, 5 x 5 mm body, 0.5 mm pitch, 3.6 x 3.6 mm exposed pad connected to GND. Height 0.9 mm maximum. Verify official footprint against recommended pattern."},
        },
        "electronic_ic_trusted_platform_module_trusted_platform_module_qfn_32_5_mm_x_5_mm_infineon_slb9665": {
            "dimensions": {"length": 5.0, "width": 5.0, "height": 0.9},
            "pins": [],
            "drawing": None,
            "reference": {"document": "Infineon SLB9665 datasheet rev 1.2, p19", "notes": "VQ/XQ PG-VQFN-32-13, 5 x 5 mm body, 0.5 mm pitch, 3.6 x 3.6 mm exposed pad connected to GND. Height 0.9 mm maximum. Verify official footprint against recommended pattern."},
            "url": "https://www.infineon.com/dgdl/Infineon-data-sheet-SLB9665_2.0_Rev1.2-DS-v01_02-EN.pdf?fileId=5546d462689a790c016929d1d3054feb",
        },
        "electronic_ic_converter_usb_to_serial_converter_sop_16_wch_ch343g": {
            "dimensions": {"length": 10.0, "width": 3.9},
            "pins": ["GND", "TXD", "RXD", "V3", "UD+", "UD-", "VBUS", "ACT#", "DCD#", "DTR#/TNOW", "RTS#", "DSR#", "CTS#", "RI#", "VIO", "VDD5"],
            "drawing": _soic([str(index) for index in range(1, 17)], 10.0, 4.0, 6.0),
            "reference": {"document": "WCH CH343 datasheet and generic package guide", "notes": "Pin names from CH343G table; 10.0 x 3.9 mm nominal SOP16 body from generic WCH guide. Drawing is illustrative and requires order-specific verification."},
            "url": "https://www.wch-ic.com/downloads/CH343DS1_PDF.html",
        },
        "electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_223_4_st_ld1117_3_3": {
            "dimensions": {"length": 6.5, "width": 7.0, "height": 1.8},
            "pins": ["GND", "VOUT", "VIN", "VOUT"],
            "drawing": _gullwing(["1", "2", "3", "4"], body=(6.5, 3.5), overall=(7.6, 7.0), pad_width=0.75),
            "reference": {"document": "ST LD1117 datasheet, SOT-223-4 package", "notes": "SOT-223-4 with tab/duplicate VOUT connection."},
            "url": "https://www.st.com/resource/en/datasheet/ld1117.pdf",
        },
        "electronic_ic_microcontroller_wifi_bluetooth_qfn_33_5_mm_x_5_mm_espressif_esp8285h16": {
            "dimensions": {"length": 5.0, "width": 5.0, "height": 0.85},
            "pins": ["VDDA", "LNA", "VDD3P3", "VDD3P3", "VDD_RTC", "TOUT", "CHIP_EN", "XPD_DCDC", "MTMS", "MTDI", "VDDPST", "MTCK", "MTDO", "GPIO2", "GPIO0", "GPIO4", "VDDPST", "SDIO_DATA_2", "SDIO_DATA_3", "SDIO_CMD", "SDIO_CLK", "SDIO_DATA_0", "SDIO_DATA_1", "GPIO5", "U0RXD", "U0TXD", "XTAL_OUT", "XTAL_IN", "VDDD", "VDDA", "RES12K", "EXT_RSTB", "GND"],
            "drawing": None,
            "reference": {"document": "Espressif ESP8285 datasheet 2025.11 Figure 2-1, Table 2-1, Figure 6-1", "notes": "Nominal 5 x 5 x 0.85 mm QFN with 32 perimeter contacts and exposed ground pad 33; 0.9 mm maximum height."},
            "url": "https://www.espressif.com/sites/default/files/documentation/0a-esp8285_datasheet_en.pdf",
        },
        "electronic_crystal_2016_surface_mount_4_pin_26_mhz_20_pf_txc_nx3225gd": {
            "dimensions": {"length": 2.0, "width": 1.6, "height": 0.8},
            "pins": ["1", "2", "3", "4"],
            "drawing": {
                "overall": [2.2, 1.8],
                "body": [2.0, 1.6],
                "pins": [["1", "left", -0.9, -0.55, 0.4, 0.45], ["2", "left", -0.9, 0.55, 0.4, 0.45],
                         ["3", "right", 0.9, 0.55, 0.4, 0.45], ["4", "right", 0.9, -0.55, 0.4, 0.45]],
                "pin_one": [-0.9, -0.55],
            },
            "reference": {"document": "TXC NX3225GD package drawing", "notes": "Four-pad 2.0 x 1.6 mm ceramic crystal, 0.8 mm maximum height."},
        },
        "electronic_ic_microcontroller_wifi_bluetooth_module_esp_12s_espressif_esp_12s": {
            "dimensions": {},
            "pins": "RST ADC EN GPIO16 GPIO14 GPIO12 GPIO13 VCC GND GPIO15 GPIO2 GPIO0 GPIO4 GPIO5 RXD0 TXD0".split(),
            "drawing": None,
            "reference": {"document": "Ai-Thinker ESP-12S User Manual, Fig 2 and Table 2, PDF pp7-8",
                          "notes": "Wi-Fi reference pinout. Conflicting outlines on pp6,11. Verify the order, castellations and antenna clearance before layout."},
            "url": "https://www.elecrow.com/download/ESP-12S_User_Manual.pdf",
        },
        "electronic_ic_microcontroller_stm32_lqfp_48_st_stm32f103c8tx": {
            "dimensions": {"length": 9.7, "width": 9.7, "height": 1.6},
            "pins": ["VBAT", "PC13", "PC14", "PC15", "PD0", "PD1", "NRST", "VSSA", "VDDA", "PA0", "PA1", "PA2", "PA3", "PA4", "PA5", "PA6", "PA7", "PB0", "PB1", "PB2", "PB10", "PB11", "VSS", "VDD", "PB12", "PB13", "PB14", "PB15", "PA8", "PA9", "PA10", "PA11", "PA12", "PA13", "VSS", "VDD", "PA14", "PA15", "PB3", "PB4", "PB5", "PB6", "PB7", "BOOT0", "PB8", "PB9", "VSS", "VDD"],
            "drawing": _qfp([str(index) for index in range(1, 49)], body=(7.0, 7.0), overall=(9.7, 9.7)),
            "reference": {"document": "STM32F103x8/xB datasheet, LQFP48 package", "notes": "7 x 7 mm body, 0.5 mm pitch, 9.7 mm maximum lead span."},
            "url": "https://www.st.com/resource/en/datasheet/stm32f103c8.pdf",
        },
        "electronic_ic_microcontroller_8_bit_avr_tqfp_32_7_mm_x_7_mm_microchip_atmega328p_au": {
            "dimensions": {"length": 9.0, "width": 9.0, "height": 1.2},
            "pins": ["PD3", "PD4", "GND", "VCC", "GND", "VCC", "XTAL1/PB6", "XTAL2/PB7", "PD5", "PD6", "PD7", "PB0", "PB1", "PB2", "PB3", "PB4", "PB5", "AVCC", "ADC6", "AREF", "GND", "ADC7", "PC0", "PC1", "PC2", "PC3", "PC4", "PC5", "RESET/PC6", "PD0", "PD1", "PD2"],
            "drawing": _qfp([str(index) for index in range(1, 33)], body=(7.0, 7.0), overall=(9.0, 9.0), pad_width=0.3),
            "reference": {"document": "Microchip ATmega328/P datasheet, 32-lead TQFP package", "notes": "7 x 7 mm body, 0.8 mm pitch, pin 1 at the upper-left in the top view; numbering proceeds down the left edge."},
            "url": "https://ww1.microchip.com/downloads/en/DeviceDoc/ATmega48A-PA-88A-PA-168A-PA-328-P-DS40002061B.pdf",
        },
        "electronic_ic_memory_spi_nor_flash_uson_8_winbond_w25q16jvuxiq": {
            "dimensions": {"length": 3.0, "width": 2.0, "height": 0.55},
            "pins": ["CS", "DO_IO1", "WP_IO2", "GND", "DI_IO0", "CLK", "HOLD_IO3", "VCC"],
            "drawing": _winbond_ux(),
            "reference": {"document": "Winbond W25Q16JV Rev D, UX package drawing", "notes": "3 x 2 mm body, eight terminals on two opposite sides, 0.5 mm pitch; no centre terminal shown."},
            "url": "https://robu-prod-media.s3.ap-south-1.amazonaws.com/uploads/2025/02/Winbond-W25Q16JVSSIQ-datasheet.pdf",
        },
        "electronic_ic_power_management_linear_voltage_regulator_dfn_8_diodes_ap7361c_3_3v": {
            "dimensions": {"length": 3.0, "width": 3.0, "height": 0.6},
            "pins": ["OUT", "NC", "NC", "GND", "EN", "NC", "NC", "IN"],
            "drawing": _qfn([str(index) for index in range(1, 9)], body=(3.0, 3.0), overall=(4.2, 4.2), exposed_pad=True),
            "reference": {"document": "Diodes AP7361C datasheet, U-DFN3030-8 Type E", "notes": "Eight top-view contacts and centre GND pad; package body 3 x 3 mm."},
            "url": "https://www.diodes.com/datasheet/download/AP7361C.pdf",
        },
        # 74HC4066BQ moved to the manufacturer-verified IC family definition.
        "electronic_ic_converter_usb_to_serial_converter_qfn_24_wch_ch342f": {"dimensions": {"length": 4.0, "width": 4.0, "height": 0.8}, "pins": ["RI0", "GND", "UD+", "UD-", "VIO", "V3", "VDD5", "VBUS", "RST", "CTS1", "RTS1", "RXD1", "TXD1", "DSR1/TNOW1", "DTR1/TNOW1", "DCD1", "RI1", "CTS0", "RTS0", "RXD0", "TXD0", "DSR0", "DTR0/TNOW0", "DCD0"], "drawing": _qfn24([str(index) for index in range(1, 25)]), "reference": {"document": "WCH CH342 datasheet v1E, QFN24 package", "notes": "4 x 4 mm body, 0.5 mm pitch; exposed backplane is pin 0 GND. Display diagram omits EP0. See the reviewed CAD for the 2.8 mm land based on WCH guide p45. The 0.8 mm catalogue height is provisional. Confirm actual clearance."}, "url": "https://docs.sparkfun.com/SparkFun_GNSS_LG580P/assets/component_documentation/CH342%20Datasheet.pdf"},
        "electronic_ic_power_meter_energy_metering_qfn_28_analog_devices_ade7953acpz": {
            "dimensions": {"length": 5.0, "width": 5.0, "height": 0.8},
            "pins": ["ZX", "nRESET", "VINTD", "DGND", "IAP", "IAN", "PULL_HIGH", "PULL_HIGH", "IBP", "IBN", "VN", "VP", "REF", "PULL_LOW", "VINTA", "AGND", "VDD", "CLKIN", "CLKOUT", "nREVP", "ZX_I", "nIRQ", "CF1", "CF2", "SCLK", "MISO/SDA/TX", "MOSI/SCL/RX", "nCS", "GND"],
            "drawing": None,
            "reference": {"document": "Analog Devices ADE7953 datasheet Rev C Figures 4 and 79", "notes": "CP-28-10, nominal 5 x 5 mm, 0.8 mm maximum height; 28 leads plus exposed pad, represented as pad 29 and connected to AGND and DGND."},
            "url": "https://raw.githubusercontent.com/sparkfun/SparkFun_Qwiic_Current_Sensor_ADE7953/main/docs/static/ref/ADE7953.pdf",
        },
        "electronic_ic_rf_sub_ghz_rf_transceiver_qfn_32_ep_texas_instruments_cc1020rssr": {
            "dimensions": {"length": 7.0, "width": 7.0, "height": 0.9},
            "pins": ["PCLK", "PDI", "PDO", "DGND", "DVDD", "DGND", "DCLK", "DIO", "LOCK", "XOSC_Q1", "XOSC_Q2", "AVDD", "AVDD", "LNA_EN", "PA_EN", "AVDD", "R_BIAS", "AVDD", "RF_IN", "AVDD", "RF_OUT", "AVDD", "AVDD", "VC", "AGND", "AD_REF", "AVDD", "CHP_OUT", "AVDD", "DGND", "DVDD", "PSEL", "AGND"],
            "drawing": None,
            "reference": {"document": "TI CC1020 SWRS046I pp5-6 and TI RSS package table", "notes": "RSS QFN has 7 x 7 mm nominal body, 0.65 mm pitch, 0.9 mm nominal height. The exposed analog ground pad is represented as pad 33; verify PCB land pattern separately."},
            "url": "https://www.ti.com/lit/ds/symlink/cc1020.pdf",
        },
        "electronic_ic_converter_load_cell_amplifier_sop_16_avia_semiconductor_hx711": {
            "dimensions": {"length": 9.9, "width": 3.9, "height": 1.6},
            "pins": ["VSUP", "BASE", "AVDD", "VFB", "AGND", "VBG", "INA-", "INA+", "INB-", "INB+", "PD_SCK", "DOUT", "XO", "XI", "RATE", "DVDD"],
            "drawing": None,
            "reference": {"document": "Avia Semiconductor HX711 datasheet pp2,9", "notes": "SOP-16L nominal 9.90 x 3.90 mm, 1.60 mm maximum height; body tolerances 9.70-10.10 x 3.70-4.10 mm."},
            "url": "https://cdn.sparkfun.com/datasheets/Sensors/ForceFlex/hx711_english.pdf",
        },
        "electronic_ic_clock_management_zero_delay_clock_buffer_soic_16_infineon_cypress_semicon_cy2308sxi_1": {
            "dimensions": {"length": 9.893, "width": 3.8985, "height": 1.727},
            "pins": ["REF", "CLKA1", "CLKA2", "VDD", "GND", "CLKB1", "CLKB2", "S2", "S1", "CLKB3", "CLKB4", "GND", "VDD", "CLKA3", "CLKA4", "FBK"],
            "drawing": None,
            "reference": {"document": "Cypress CY2308 Rev C pp1-2,12-13, package 51-85068", "notes": "SOIC body length and width are midpoints of datasheet min/max; height 1.727 mm is maximum."},
            "url": "https://www.infineon.com/dgdl/Infineon-CY2308_3.3_V_Zero_Delay_Buffer-DataSheet-v21_00-EN.pdf?fileId=8ac78c8c7d0d8da4017d0ebcea4d2ec4",
        },
        "electronic_ic_pld_eepld_16v8b_dip_20_microchip_atf16v8b_15pu": {
            "dimensions": {"length": 26.162, "width": 6.35, "height": 5.334},
            "pins": ["I/CLK", "I1", "I2", "I3", "I4", "I5", "I6", "I7", "I8", "GND", "I9/OE", "I/O", "I/O", "I/O", "I/O", "I/O", "I/O", "I/O", "I/O", "VCC"],
            "drawing": None,
            "reference": {"document": "Atmel ATF16V8B datasheet 0364K pp2,20,23, package 20P3", "notes": "Nominal body 26.162 x 6.350 mm; total height 5.334 mm maximum; nominal lead row pitch 7.62 mm."},
            "url": "https://ww1.microchip.com/downloads/en/DeviceDoc/Atmel-0364-PLD-ATF16V8B-8BQ-8BQL-Datasheet.pdf",
        },
        "electronic_ic_microcontroller_8_bit_avr_soic_14_microchip_attiny1604_ssnr": {"dimensions": {"length": 8.69, "width": 3.9, "height": 1.75}, "pins": ["VDD", "PA4", "PA5", "PA6", "PA7", "PB3", "PB2", "PB1", "PB0", "PA0", "PA1", "PA2", "PA3", "GND"], "drawing": _soic([str(index) for index in range(1, 15)], 8.69, 3.9, 5.99), "url": "https://ww1.microchip.com/downloads/en/DeviceDoc/ATtiny804_1604-Data-Sheet-40002028A.pdf"},
        "electronic_ic_microcontroller_8_bit_avr_soic_14_microchip_attiny404_ssnr": {"dimensions": {"length": 8.69, "width": 3.9, "height": 1.6}, "pins": ["VDD", "PA4", "PA5", "PA6", "PA7", "PB3", "PB2", "PB1", "PB0", "PA0", "PA1", "PA2", "PA3", "GND"], "drawing": _soic([str(index) for index in range(1, 15)], 8.69, 3.9, 5.99), "reference": {"document": "Microchip ATtiny202/204/402/404/406 datasheet, 14-pin SOIC; Microchip C04-00065 / SL", "notes": "8.69 mm nominal package length, 3.90 mm molded body width, 5.99 mm nominal lead span, 1.27 mm pitch."}, "url": "https://onlinedocs.microchip.com/oxy/GUID-5A56DB3A-31E1-4F46-984F-39186535C84E-en-US-7/index.html"},
        "electronic_ic_timer_555_timer_soic_8_texas_instruments_tlc555cd": {"dimensions": {"length": 4.9, "width": 3.9, "height": 1.75}, "pins": ["GND", "TRIG", "OUT", "RESET", "CTRL", "THRESH", "DISCH", "VCC"], "drawing": _soic([str(index) for index in range(1, 9)], 4.9, 3.9, 6.02)},
        "electronic_ic_timer_555_timer_soic_8_texas_instruments_ne555dr": {"dimensions": {"length": 4.9, "width": 3.9, "height": 1.75}, "pins": ["GND", "TRIG", "OUT", "RESET", "CTRL", "THRESH", "DISCH", "VCC"], "drawing": _soic([str(index) for index in range(1, 9)], 4.9, 3.9, 6.02)},
        # electronic_ic_logic_comparator_soic_8_lm393 moved to the ic family
        # extra file with the datasheet-verified JLC C7955 integration data.
        "electronic_ic_sensor_hall_effect_current_sensor_soic_8_allegro_acs712": {"dimensions": {"length": 4.9, "width": 3.9, "height": 1.75}, "pins": ["IP_PLUS", "IP_PLUS", "IP_MINUS", "IP_MINUS", "GND", "FILTER", "VIOUT", "VCC"], "drawing": _soic([str(index) for index in range(1, 9)], 4.9, 3.9, 6.02)},
        "electronic_ic_capacitive_touch_controller_controller_soic_8_infineon_cy8cmbr3102": {"dimensions": {"length": 4.9, "width": 3.9, "height": 1.75}, "pins": ["I2C_SCL", "CMOD", "VCC", "VDD", "VSS", "CS1/PS1/GPO0/SH", "CS0/PS0", "I2C_SDA"], "drawing": _soic([str(index) for index in range(1, 9)], 4.9, 3.9, 6.02)},
        "electronic_ic_audio_audio_player_so_16_my_semi_my1690x_16s": {"dimensions": {"length": 10.0, "width": 4.0, "height": 1.75}, "pins": ["DACR", "BUSY", "GND", "DC5V", "3V3", "SD_CLK", "SD_CMD", "SD_DAT", "VCOM", "DM", "DP", "RX", "TX", "AGND", "VPN", "DACL"], "drawing": _soic([str(index) for index in range(1, 17)], 10.0, 4.0, 6.0)},
        "electronic_ic_amplifier_operational_amplifier_msop_8_sg_micro_sgm358yms_tr": {"dimensions": {"length": 3.0, "width": 3.0, "height": 1.1}, "pins": ["OUTA", "INA_MINUS", "INA_PLUS", "V_MINUS", "INB_PLUS", "INB_MINUS", "OUTB", "V_PLUS"], "drawing": _gullwing([str(index) for index in range(1, 9)], body=(3.0, 3.0), overall=(4.8, 3.2), pad_width=0.42)},
        "electronic_ic_amplifier_thermocouple_amplifier_msop_8_texas_instruments_ad8495armz": {"dimensions": {"length": 3.0, "width": 3.0, "height": 1.1}, "pins": ["NC", "-IN", "+IN", "V-", "V+", "OUT", "NC", "REF"], "drawing": _gullwing([str(index) for index in range(1, 9)], body=(3.0, 3.0), overall=(4.8, 3.2), pad_width=0.42)},
        "electronic_ic_converter_usb_to_serial_converter_msop_10_wch_ch340e": {
            "dimensions": {"length": 3.0, "width": 3.0, "height": 1.0},
            "pins": ["UD+", "UD-", "GND", "RTS_N", "CTS_N", "TNOW", "VCC", "TXD", "RXD", "V3"],
            "drawing": _gullwing(range(10), body=(3.0, 3.0), overall=(4.9, 3.0), pad_width=.22, pitch=.5),
            "reference": {"document": "WCH package guide 2E", "pages": [25],
                          "notes": "Nominal MSOP10. CH340DS1 v3.4 pp1-3 gives V3 on pin 10. Tie to VCC at 3.3 V or bypass to ground with 0.1 uF at 5 V."},
            "url": "https://www.wch.cn/downloads/CH340DS1_PDF.html",
        },
        "electronic_ic_converter_analog_to_digital_converter_tssop_16_texas_instruments_ads1219ipw": {"dimensions": {"length": 5.0, "width": 4.4, "height": 1.2}, "pins": ["A0", "A1", "RESET", "DGND", "AGND", "AIN3", "AIN2", "REFN", "REFP", "AIN1", "AIN0", "AVDD", "DVDD", "DRDY", "SDA", "SCL"], "drawing": _gullwing([str(index) for index in range(1, 17)], body=(5.0, 4.4), overall=(6.4, 6.4), pad_width=0.28)},
        "electronic_ic_logic_io_expander_tssop_16_texas_instruments_pca9554pw": {"dimensions": {"length": 5.0, "width": 4.4, "height": 1.2}, "pins": ["A0", "A1", "A2", "P0", "P1", "P2", "P3", "GND", "P4", "P5", "P6", "P7", "INT", "SCL", "SDA", "VCC"], "drawing": _gullwing([str(index) for index in range(1, 17)], body=(4.4, 5.0), overall=(6.4, 5.0), pad_width=0.24, pitch=0.65)},
        "electronic_ic_power_monitor_current_monitor_vssop_10_texas_instruments_ina228": {"dimensions": {"length": 3.0, "width": 3.0, "height": 1.1}, "pins": ["A1", "A0", "ALERT", "SDA", "SCL", "VS", "GND", "VBUS", "IN_MINUS", "IN_PLUS"], "drawing": _gullwing([str(index) for index in range(1, 11)], body=(3.0, 3.0), overall=(4.9, 3.0), pad_width=0.22, pitch=0.5)},
        "electronic_ic_power_monitor_current_monitor_sot_23_8_texas_instruments_ina219": {"dimensions": {"length": 2.9, "width": 1.6, "height": 1.1}, "pins": ["IN_PLUS", "IN_MINUS", "VCC", "GND", "SCL", "SDA", "A0", "A1"], "drawing": _gullwing([str(index) for index in range(1, 9)], body=(2.9, 1.6), overall=(4.2, 3.2), pad_width=0.42)},
        "electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3": {"dimensions": {"length": 2.9, "width": 1.6, "height": 1.1}, "pins": ["VIN", "GND", "EN", "NC", "VOUT"], "drawing": _gullwing([str(index) for index in range(1, 6)], body=(2.9, 1.6), overall=(4.2, 3.2), pad_width=0.42)},
        "electronic_ic_power_management_linear_voltage_regulator_sot_23_5_se5218": {"dimensions": {"length": 2.9, "width": 1.6, "height": 1.1}, "pins": [str(index) for index in range(1, 6)], "drawing": _gullwing([str(index) for index in range(1, 6)], body=(2.9, 1.6), overall=(4.2, 3.2), pad_width=0.42)},
        "electronic_ic_power_management_linear_voltage_regulator_sot_23_5_se5218alg": {"dimensions": {"length": 2.9, "width": 1.6, "height": 1.1}, "pins": [str(index) for index in range(1, 6)], "drawing": _gullwing([str(index) for index in range(1, 6)], body=(2.9, 1.6), overall=(4.2, 3.2), pad_width=0.42)},
        "electronic_ic_power_management_shunt_regulator_sot_23_3_texas_instruments_tl431acdbz": {"dimensions": {"length": 2.9, "width": 1.6, "height": 1.1}, "pins": ["REF", "ANODE", "CATHODE"], "drawing": _gullwing([str(index) for index in range(1, 4)], body=(2.9, 1.6), overall=(4.2, 3.2), pad_width=0.42)},
    }
    for current, data in exact.items():
        if current in extras_dict:
            _set(extras_dict[current], dimensions=data["dimensions"], pins=data["pins"], drawing=data["drawing"], reference=data.get("reference"), url=data.get("url"))

    # Atmel summary datasheets 8154B/8155D/8151H, figure 1-1 and package 44A/64A.
    atmega44 = (['PB5', 'PB6', 'PB7', 'RESET_N', 'VCC', 'GND', 'XTAL2', 'XTAL1']
                + [f'PD{i}' for i in range(8)] + ['VCC', 'GND']
                + [f'PC{i}' for i in range(8)] + ['AVCC', 'GND', 'AREF']
                + [f'PA{i}' for i in range(7, -1, -1)] + ['VCC', 'GND']
                + [f'PB{i}' for i in range(5)])
    atmega64 = (['PEN_N'] + [f'PE{i}' for i in range(8)] + [f'PB{i}' for i in range(8)]
                + ['PG3', 'PG4', 'RESET_N', 'VCC', 'GND', 'XTAL2', 'XTAL1']
                + [f'PD{i}' for i in range(8)] + ['PG0', 'PG1'] + [f'PC{i}' for i in range(8)]
                + ['PG2'] + [f'PA{i}' for i in range(7, -1, -1)] + ['VCC', 'GND']
                + [f'PF{i}' for i in range(7, -1, -1)] + ['AREF', 'GND', 'AVCC'])
    for current, names, body in (
            ('electronic_ic_microcontroller_8_bit_avr_16_kb_flash_tqfp_44_microchip_atmega16a_au', atmega44, 10.0),
            ('electronic_ic_microcontroller_8_bit_avr_32_kb_flash_tqfp_44_microchip_atmega32a_au', atmega44, 10.0),
            ('electronic_ic_microcontroller_8_bit_avr_128_kb_flash_tqfp_64_microchip_atmega128a_au', atmega64, 14.0)):
        if current in extras_dict:
            extras_dict[current]['pins'] = _pin_map(names)
            extras_dict[current]['dimensions_mm'] = {'length': body, 'width': body}
    ade7953 = extras_dict.get('electronic_ic_power_meter_energy_metering_qfn_28_analog_devices_ade7953acpz')
    if ade7953 is not None:
        ade7953.pop('package_drawing', None)
    cc1020 = extras_dict.get('electronic_ic_rf_sub_ghz_rf_transceiver_qfn_32_ep_texas_instruments_cc1020rssr')
    if cc1020 is not None:
        cc1020['pins']['pin_26']['type'] = 'power'
        cc1020.pop('package_drawing', None)
    hx711 = extras_dict.get('electronic_ic_converter_load_cell_amplifier_sop_16_avia_semiconductor_hx711')
    if hx711 is not None:
        hx711['pins']['pin_1']['type'] = 'power'
        hx711.pop('package_drawing', None)
    current = 'electronic_ic_microcontroller_wifi_bluetooth_module_esp_12s_espressif_esp_12s'
    if current in extras_dict:
        module = extras_dict[current]
        module['name_readable_override'] = 'ESP-12S Wi-Fi module (16-contact reference)'
        for field in ('dimensions_mm', 'package_drawing'):
            module.pop(field, None)
        for pin in (8, 9):
            module['pins'][f'pin_{pin}']['type'] = 'power'
        module['file_copy'] = [{'file_source': f'parts_source/{current}/esp12s_reference.pdf',
                                'file_destination': 'esp12s_reference.pdf'}]
    esp8285 = extras_dict.get('electronic_ic_microcontroller_wifi_bluetooth_qfn_33_5_mm_x_5_mm_espressif_esp8285h16')
    if esp8285 is not None:
        esp8285['name_readable_override'] = 'ESP8285H16 Wi-Fi SoC 2 MB QFN-32 + EP'
        for pin in (3, 4, 11, 17):
            esp8285['pins'][f'pin_{pin}']['type'] = 'power'
        esp8285['pins']['pin_5']['type'] = 'no_connect'
        esp8285.pop('package_drawing', None)
    for current in (
        'electronic_ic_microcontroller_8_bit_avr_qfn_32_5_mm_x_5_mm_microchip_atmega328p_mu',
        'electronic_ic_clock_management_zero_delay_clock_buffer_soic_16_infineon_cypress_semicon_cy2308sxi_1',
        'electronic_ic_pld_eepld_16v8b_dip_20_microchip_atf16v8b_15pu',
    ):
        part = extras_dict.get(current)
        if part is not None:
            part.pop('package_drawing', None)

    ch340e_id = 'electronic_ic_converter_usb_to_serial_converter_msop_10_wch_ch340e'
    if ch340e_id in extras_dict:
        ch340e = extras_dict[ch340e_id]
        ch340e['name_readable_override'] = 'CH340E USB to serial converter MSOP-10'
        ch340e['pins']['pin_10']['type'] = 'power'
        ch340e['file_copy'] = [
            dict(file_source=f'parts_source/{ch340e_id}/{name}', file_destination=name)
            for name in ('datasheet.pdf', 'CH340DS1_v3_4.pdf', 'wch_package_guide.pdf')
        ]
    ap7361 = extras_dict.get('electronic_ic_power_management_linear_voltage_regulator_dfn_8_diodes_ap7361c_3_3v')
    if ap7361 is not None:
        # Previous four-sided drawing placed terminals on the wrong edges. The
        # datasheet shows two rows and an unnumbered, ground-connected pad.
        ap7361.pop('package_drawing', None)

    tcrt = extras_dict.get('electronic_sensor_tcrt5000_4_pin_vishay_tcrt5000l')
    if tcrt is not None:
        # Numbering follows the matching official KiCad footprint. Vishay
        # identifies terminal functions by position rather than numbers.
        tcrt['pins'] = _pin_map(['C', 'E', 'K', 'A'])
        tcrt['dimensions_mm'] = {'length': 10.2, 'width': 5.8}
        tcrt['dimension_reference'] = {
            'document': 'Vishay TCRT5000L datasheet 83760 rev 1.7, p. 5',
            'notes': 'Nominal body dimensions; pin numbers follow the KiCad footprint.',
        }
    power_review_pins = {
        'electronic_ic_controller_usb_hub_controller_4_port_sop_16_corechips_sl21a':
            ['DM4', 'DP4', 'DM3', 'DP3', 'DM2', 'DP2', 'DM1', 'DP1', 'UDM', 'UDP', 'VCC5', 'VSS', 'VDD33', 'VDD18', 'XOUT', 'XIN'],
        'electronic_ic_power_management_buck_converter_soic_8_xlsemi_xl1509_5_0e1':
            ['VIN', 'OUTPUT', 'FEEDBACK', 'ON_OFF_N', 'GND', 'GND', 'GND', 'GND'],
        'electronic_ic_power_management_processor_supervisor_watchdog_soic_8_maxlinear_sp706sen_l_tr':
            ['MR_N', 'VCC', 'GND', 'PFI', 'PFO_N', 'WDI', 'RESET_N', 'WDO_N'],
        'electronic_ic_power_management_high_side_power_switch_with_flag_tsot_23_5_richtek_rt9742cgj5':
            ['VOUT', 'GND', 'FLG_N', 'EN', 'VIN'],
        'electronic_ic_power_management_linear_voltage_regulator_5_volt_sot_89_3_utc_unisonic_tech_78l05g_ab3_r':
            ['OUT', 'GND', 'IN'],
        'electronic_ic_power_management_power_factor_correction_controller_soic_16_texas_instruments_uc3854dwtr':
            ['GND', 'PKLMT', 'CAOUT', 'ISENSE', 'MULTOUT', 'IAC', 'VAOUT', 'VRMS', 'VREF', 'ENA', 'VSENSE', 'RSET', 'SS', 'CT', 'VCC', 'GTDRV'],
        'electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_89_3_holtek_semicon_ht7533_1':
            ['GND', 'VIN', 'VOUT'],
    }
    for current, names in power_review_pins.items():
        if current in extras_dict:
            extras_dict[current]['pins'] = _pin_map(names)
    adm213 = extras_dict.get('electronic_ic_interface_rs_232_transceiver_ssop_28_208mil_analog_devices_adm213earsz_reel')
    if adm213 is not None:
        # ADI ADM213E Rev E, figure 10: EN is active high; SHDN is active low.
        adm213['pins'] = _pin_map([
            'T3OUT', 'T1OUT', 'T2OUT', 'R2IN', 'R2OUT', 'T2IN', 'T1IN',
            'R1OUT', 'R1IN', 'GND', 'VCC', 'C1_PLUS', 'V_PLUS', 'C1_MINUS',
            'C2_PLUS', 'C2_MINUS', 'V_MINUS', 'R5IN', 'R5OUT', 'T3IN',
            'T4IN', 'R4OUT', 'R4IN', 'EN', 'SHDN_N', 'R3OUT', 'R3IN', 'T4OUT',
        ])
        adm213['dimensions_mm'] = {'length': 10.2, 'width': 5.3}
    # Exar SP232E and SP3223E sheets, and Sipex SP3232EB/SP3243E sheets:
    # suffix _N denotes the overbar on the manufacturer pin diagram.
    rs232_pins = {
        'electronic_ic_interface_rs_232_transceiver_soic_16_maxlinear_sp232een_l_tr':
            ['C1_PLUS', 'V_PLUS', 'C1_MINUS', 'C2_PLUS', 'C2_MINUS', 'V_MINUS', 'T2OUT', 'R2IN', 'R2OUT', 'T2IN', 'T1IN', 'R1OUT', 'R1IN', 'T1OUT', 'GND', 'VCC'],
        'electronic_ic_interface_rs_232_transceiver_soic_16_maxlinear_sp3232eben_l_tr':
            ['C1_PLUS', 'V_PLUS', 'C1_MINUS', 'C2_PLUS', 'C2_MINUS', 'V_MINUS', 'T2OUT', 'R2IN', 'R2OUT', 'T2IN', 'T1IN', 'R1OUT', 'R1IN', 'T1OUT', 'GND', 'VCC'],
        'electronic_ic_interface_rs_232_transceiver_ssop_20_208mil_maxlinear_sp3223eea_l_tr':
            ['EN_N', 'C1_PLUS', 'V_PLUS', 'C1_MINUS', 'C2_PLUS', 'C2_MINUS', 'V_MINUS', 'T2OUT', 'R2IN', 'R2OUT', 'STATUS_N', 'T2IN', 'T1IN', 'ONLINE_N', 'R1OUT', 'R1IN', 'T1OUT', 'GND', 'VCC', 'SHUTDOWN_N'],
        'electronic_ic_interface_rs_232_transceiver_ssop_28_208mil_maxlinear_sp3243eea_l_tr':
            ['C2_PLUS', 'C2_MINUS', 'V_MINUS', 'R1IN', 'R2IN', 'R3IN', 'R4IN', 'R5IN', 'T1OUT', 'T2OUT', 'T3OUT', 'T3IN', 'T2IN', 'T1IN', 'R5OUT', 'R4OUT', 'R3OUT', 'R2OUT', 'R1OUT', 'R2OUT_N', 'STATUS_N', 'SHUTDOWN_N', 'ONLINE_N', 'C1_MINUS', 'GND', 'VCC', 'V_PLUS', 'C1_PLUS'],
    }
    for current, names in rs232_pins.items():
        if current in extras_dict:
            extras_dict[current]['pins'] = _pin_map(names)
    for current, length in (('electronic_ic_interface_rs_232_transceiver_ssop_20_208mil_maxlinear_sp3223eea_l_tr', 7.2),
                            ('electronic_ic_interface_rs_232_transceiver_ssop_28_208mil_maxlinear_sp3243eea_l_tr', 10.2)):
        if current in extras_dict:
            extras_dict[current]['dimensions_mm'] = {'length': length, 'width': 5.3}
    interface_review = {
        'electronic_ic_interface_can_controller_soic_28_nxp_semiconductors_sja1000t_n1_118':
            ['AD6', 'AD7', 'ALE_AS', 'CS_N', 'RD_N_E', 'WR_N_RD_WR', 'CLKOUT', 'VSS1', 'XTAL1', 'XTAL2', 'MODE', 'VDD3', 'TX0', 'TX1', 'VSS3', 'INT_N', 'RST_N', 'VDD2', 'RX0', 'RX1', 'VSS2', 'VDD1', 'AD0', 'AD1', 'AD2', 'AD3', 'AD4', 'AD5'],
        'electronic_ic_interface_rs485_rs422_transceiver_dip_8_texas_instruments_sn75176bp':
            ['R', 'RE_N', 'DE', 'D', 'GND', 'A', 'B', 'VCC'],
    }
    for current, names in interface_review.items():
        if current in extras_dict:
            extras_dict[current]['pins'] = _pin_map(names)
    sja = extras_dict.get('electronic_ic_interface_can_controller_soic_28_nxp_semiconductors_sja1000t_n1_118')
    if sja is not None:
        sja['dimensions_mm'] = {'length': 17.9, 'width': 7.5}
    driver_review = {
        'electronic_ic_driver_darlington_array_soic_16_toshiba_uln2003afwg':
            ['I1', 'I2', 'I3', 'I4', 'I5', 'I6', 'I7', 'GND', 'COMMON', 'O7', 'O6', 'O5', 'O4', 'O3', 'O2', 'O1'],
        'electronic_ic_driver_dual_peripheral_and_gate_driver_dip_8_texas_instruments_sn75451bp':
            ['1A', '1B', '1Y', 'GND', '2Y', '2A', '2B', 'VCC'],
        'electronic_ic_driver_fluorescent_ballast_controller_dip_8_infineon_ir2520dpbf':
            ['VCC', 'COM', 'FMIN', 'VCO', 'LO', 'VS', 'HO', 'VB'],
    }
    for current, names in driver_review.items():
        if current in extras_dict:
            extras_dict[current]['pins'] = _pin_map(names)
    ir2520 = extras_dict.get('electronic_ic_driver_fluorescent_ballast_controller_dip_8_infineon_ir2520dpbf')
    if ir2520 is not None:
        ir2520['dimensions_mm'] = {'length': 9.88, 'width': 6.605}
        ir2520['dimension_reference'] = {
            'document': 'International Rectifier IR2520D PD60212 rev C, PDIP drawing p. 16',
            'notes': 'Midpoints of body limits 8.84–10.92 by 6.10–7.11 mm; mold protrusions excluded.',
        }
    ap4435 = extras_dict.get('electronic_transistor_so_8_mosfet_p_channel_enhancement_mode_30_volt_9_amp_apec_advanced_power_elec_ap4435gm')
    if ap4435 is not None:
        ap4435['pins'] = _pin_map(['S', 'S', 'S', 'G', 'D', 'D', 'D', 'D'])
        ap4435['dimensions_mm'] = {'length': 4.9, 'width': 3.9}
        ap4435['dimension_reference'] = {
            'document': 'Advanced Power Electronics AP4435GM datasheet, SO-8 drawing p. 5',
            'notes': 'Nominal body dimensions; mould protrusions excluded.',
        }
    uc3854 = extras_dict.get('electronic_ic_power_management_power_factor_correction_controller_soic_16_texas_instruments_uc3854dwtr')
    if uc3854 is not None:
        uc3854['dimensions_mm'] = {'length': 10.3, 'width': 7.5}

    regulator_pins = {
        "electronic_ic_power_management_boost_converter_sot_23_5_texas_instruments_tps613222a": ["SW", "GND", "NC", "VOUT", "NC"],
        "electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_richtek_rt9080_33": ["VIN", "GND", "EN", "NC", "VOUT"],
    }
    for current, names in regulator_pins.items():
        if current in extras_dict:
            extras_dict[current]["pins"] = _pin_map(names)

    tps = extras_dict.get('electronic_ic_power_management_boost_converter_sot_23_5_texas_instruments_tps613222a')
    if tps is not None:
        # TI DBV0005A drawing 4214839/K; midpoints are for the illustration.
        tps['dimensions_mm'] = {'length': 2.9, 'width': 1.6, 'height': 1.45}
        tps['ic_dimensions_mm'] = {
            'body_length': 2.9, 'body_width': 1.6,
            'body_length_min': 2.75, 'body_length_max': 3.05,
            'body_width_min': 1.45, 'body_width_max': 1.75,
            'overall_width': 2.8, 'overall_width_min': 2.6, 'overall_width_max': 3.0,
            'pin_pitch': 0.95, 'pin_width': 0.4, 'pin_length': 0.45,
        }
        tps['dimension_reference'] = {'document': 'TI TPS61322 SLVSDY5E, DBV0005A drawing 4214839/K',
                                      'pages': [31, 32], 'notes': 'Body and lead-span midpoints; height is maximum. Flash is additional.'}

    nexperia_logic = {
        'electronic_ic_logic_14_stage_binary_ripple_counter_oscillator_soic_16_nexperia_hef4060bt_653':
            ['Q11', 'Q12', 'Q13', 'Q5', 'Q4', 'Q6', 'Q3', 'VSS', 'CEXT', 'REXT', 'RS', 'MR', 'Q8', 'Q7', 'Q9', 'VDD'],
        'electronic_ic_logic_dual_jk_flip_flop_set_reset_soic_16_nexperia_hef4027bt_653':
            ['2Q', '2Q_N', '2CP', '2CD', '2K', '2J', '2SD', 'VSS', '1SD', '1J', '1K', '1CD', '1CP', '1Q_N', '1Q', 'VDD'],
        'electronic_ic_logic_parallel_in_serial_out_shift_register_soic_16_nexperia_hef4014bt':
            ['P7', 'O5', 'O7', 'P3', 'P2', 'P1', 'P0', 'VSS', 'PE', 'CP', 'DS', 'O6', 'P4', 'P5', 'P6', 'VDD'],
        'electronic_ic_logic_parallel_in_serial_out_shift_register_soic_16_nexperia_hef4021bt_653':
            ['D7', 'Q5', 'Q7', 'D3', 'D2', 'D1', 'D0', 'VSS', 'PL', 'CP', 'DS', 'Q6', 'D4', 'D5', 'D6', 'VDD'],
        'electronic_ic_logic_serial_in_parallel_out_shift_register_latched_tri_state_soic_16_nexperia_74hc4094d_653':
            ['STR', 'D', 'CP', 'QP0', 'QP1', 'QP2', 'QP3', 'GND', 'QS1', 'QS2', 'QP7', 'QP6', 'QP5', 'QP4', 'OE', 'VCC'],
        'electronic_ic_logic_triple_2_channel_analog_multiplexer_demultiplexer_soic_16_nexperia_hef4053bt_653':
            ['2Y1', '2Y0', '3Y1', '3Z', '3Y0', 'E', 'VEE', 'VSS', 'S3', 'S2', 'S1', '1Y0', '1Y1', '1Z', '2Z', 'VDD'],
    }
    for current, names in nexperia_logic.items():
        if current in extras_dict:
            extras_dict[current]['pins'] = _pin_map(names)

    reviewed_logic_pins = {
        'electronic_ic_logic_spdt_analog_switch_soic_8_vishay_intertech_dg419dy_t1_e3':
            ['D', 'S1', 'GND', 'V+', 'VL', 'IN', 'V-', 'S2'],
        'electronic_ic_logic_16_bit_bus_buffer_tri_state_tssop_48_onsemi_74lcx16244mtdx':
            ['OE1_N', 'O0', 'O1', 'GND', 'O2', 'O3', 'VCC', 'O4', 'O5', 'GND', 'O6', 'O7', 'O8', 'O9', 'GND', 'O10', 'O11', 'VCC', 'O12', 'O13', 'GND', 'O14', 'O15', 'OE4_N', 'OE3_N', 'I15', 'I14', 'GND', 'I13', 'I12', 'VCC', 'I11', 'I10', 'GND', 'I9', 'I8', 'I7', 'I6', 'GND', 'I5', 'I4', 'VCC', 'I3', 'I2', 'GND', 'I1', 'I0', 'OE2_N'],
        'electronic_ic_logic_4_to_16_line_decoder_demultiplexer_latched_soic_24_300mil_texas_instruments_cd74hc4514m96':
            ['LE', 'A0', 'A1', 'Y7', 'Y6', 'Y5', 'Y4', 'Y3', 'Y1', 'Y2', 'Y0', 'GND', 'Y13', 'Y12', 'Y15', 'Y14', 'Y9', 'Y8', 'Y11', 'Y10', 'A2', 'A3', 'E_N', 'VCC'],
        # SLIS032D fig. 4-1 and figs. 6-1/6-2 all put SRCK on 13;
        # table 4-1's duplicate assignment of 15 is a documentation error.
        'electronic_ic_logic_power_logic_octal_shift_register_driver_soic_20_300mil_texas_instruments_tpic6b595dwr':
            ['NC', 'VCC', 'SER_IN', 'DRAIN0', 'DRAIN1', 'DRAIN2', 'DRAIN3', 'SRCLR_N', 'G_N', 'GND', 'GND', 'RCK', 'SRCK', 'DRAIN4', 'DRAIN5', 'DRAIN6', 'DRAIN7', 'SER_OUT', 'GND', 'NC'],
        'electronic_ic_logic_octal_bus_buffer_tri_state_tssop_20_onsemi_74vhct244amtcx':
            ['OE1_N', 'I0', 'O4', 'I1', 'O5', 'I2', 'O6', 'I3', 'O7', 'GND', 'I7', 'O3', 'I6', 'O2', 'I5', 'O1', 'I4', 'O0', 'OE2_N', 'VCC'],
        'electronic_ic_logic_octal_bus_transceiver_tri_state_tssop_24_texas_instruments_sn74lvcc4245apwr':
            ['VCCA', 'DIR', 'A1', 'A2', 'A3', 'A4', 'A5', 'A6', 'A7', 'A8', 'GND', 'GND', 'GND', 'B8', 'B7', 'B6', 'B5', 'B4', 'B3', 'B2', 'B1', 'OE_N', 'NC', 'VCCB'],
        'electronic_ic_logic_octal_bus_transceiver_tri_state_tssop_24_nexperia_74lvc4245apw_118':
            ['VCCA', 'DIR', 'A0', 'A1', 'A2', 'A3', 'A4', 'A5', 'A6', 'A7', 'GND', 'GND', 'GND', 'B7', 'B6', 'B5', 'B4', 'B3', 'B2', 'B1', 'B0', 'OE_N', 'VCCB', 'VCCB'],
        'electronic_ic_optocoupler_phototransistor_output_optocoupler_soic_8_broadcom_limited_hcpl_0501_500e':
            ['NC', 'ANODE', 'CATHODE', 'NC', 'GND', 'VO', 'VB', 'VCC'],
        'electronic_ic_optocoupler_phototransistor_output_optocoupler_soic_8_broadcom_limited_hcpl_0600_500e':
            ['NC', 'ANODE', 'CATHODE', 'NC', 'GND', 'VO', 'VE', 'VCC'],
        'electronic_ic_optocoupler_phototransistor_output_optocoupler_sop_4_onsemi_fod817as':
            ['ANODE', 'CATHODE', 'EMITTER', 'COLLECTOR'],
    }
    for current, names in reviewed_logic_pins.items():
        if current in extras_dict:
            extras_dict[current]['pins'] = _pin_map(names)
    ltv217 = extras_dict.get('electronic_ic_optocoupler_phototransistor_output_sop_4_175mil_lite_on_ltv_217_b_g')
    if ltv217 is not None:
        ltv217['pins'] = _pin_map(['ANODE', 'CATHODE', 'EMITTER', 'COLLECTOR'])
        ltv217['dimensions_mm'] = {'length': 4.4, 'width': 2.6, 'height': 2.0}
        ltv217['ic_dimensions_mm'] = {'body_length': 4.4, 'body_width': 2.6,
                                     'body_length_min': 4.2, 'body_length_max': 4.6,
                                     'body_width_min': 2.3, 'body_width_max': 2.9,
                                     'overall_width': 7.0, 'overall_width_min': 6.3,
                                     'overall_width_max': 7.2, 'pin_pitch': 1.27}
        ltv217['dimension_reference'] = {'document': 'Lite-On LTV-217-G series 2012-07-16 drawing',
                                         'pages': [3], 'notes': 'Nominal body dimensions and lead span.'}
    ltv817s = extras_dict.get('electronic_ic_optocoupler_phototransistor_output_smd_4p_lite_on_ltv_817s_ta1_c')
    if ltv817s is not None:
        ltv817s['pins'] = _pin_map(['ANODE', 'CATHODE', 'EMITTER', 'COLLECTOR'])
        ltv817s['dimensions_mm'] = {'length': 6.5, 'width': 4.6, 'height': 3.5}
        ltv817s['ic_dimensions_mm'] = {'body_length': 6.5, 'body_width': 4.6,
                                      'body_length_min': 6.0, 'body_length_max': 7.0,
                                      'body_width_min': 4.1, 'body_width_max': 5.1,
                                      'overall_width': 10.16, 'overall_width_min': 9.86,
                                      'overall_width_max': 10.46, 'pin_pitch': 2.54}
        ltv817s['dimension_reference'] = {'document': 'Lite-On LTV-817 series 2013-09-25 S package drawing',
                                          'pages': [5], 'notes': 'Nominal body dimensions and lead span.'}
    sfh6106 = extras_dict.get('electronic_ic_optocoupler_phototransistor_output_optocoupler_sop_4_vishay_intertech_sfh6106_1x001t')
    if sfh6106 is not None:
        sfh6106['pins'] = _pin_map(['ANODE', 'CATHODE', 'COLLECTOR', 'EMITTER'])
        sfh6106['dimensions_mm'] = {'length': 6.645, 'width': 4.69, 'height': 3.555}
        sfh6106['ic_dimensions_mm'] = {'body_length': 6.645, 'body_width': 4.69,
                                      'body_length_min': 6.48, 'body_length_max': 6.81,
                                      'body_width_min': 4.55, 'body_width_max': 4.83,
                                      'overall_width_min': 9.52, 'overall_width_max': 10.03,
                                      'pin_pitch': 2.54}
        sfh6106['dimension_reference'] = {'document': 'Vishay SFH6106 document 83666 Rev. 1.9, SMD drawing',
                                          'pages': [7], 'notes': 'Nominal body dimensions are drawing range midpoints.'}
    for key, model in (
        ('electronic_ic_optocoupler_photodarlington_output_optocoupler_sop_4_toshiba_tlp127_tpl_u_f', 'TLP127'),
        ('electronic_ic_optocoupler_phototransistor_output_optocoupler_sop_4_toshiba_tlp124_bv_tpl_f', 'TLP124'),
    ):
        if key in extras_dict:
            part = extras_dict[key]
            pin_values = _pin_map(['ANODE', 'CATHODE', 'EMITTER', 'COLLECTOR'])
            part['pins'] = {f'pin_{n}': pin_values[f'pin_{i}'] for i, n in enumerate((1, 3, 4, 6), 1)}
            part['dimensions_mm'] = {'length': 4.4, 'width': 3.6, 'height': 2.5}
            part['ic_dimensions_mm'] = {'body_length': 4.4, 'body_width': 3.6,
                                        'body_width_min': 3.4, 'body_width_max': 3.8,
                                        'overall_width': 7.0, 'overall_width_min': 6.6,
                                        'overall_width_max': 7.4, 'pin_pitch': 2.54}
            part['dimension_reference'] = {'document': f'Toshiba {model} datasheet, 11-4C1 drawing',
                                           'pages': [1], 'notes': 'Body height nominal; body length given without tolerance.'}
    for code in ('0501', '0600'):
        key = f'electronic_ic_optocoupler_phototransistor_output_optocoupler_soic_8_broadcom_limited_hcpl_{code}_500e'
        if key in extras_dict:
            part = extras_dict[key]
            part['dimensions_mm'] = {'length': 5.080, 'width': 3.937, 'height': 3.175}
            part['ic_dimensions_mm'] = {'body_length': 5.080, 'body_width': 3.937,
                                        'body_length_min': 4.953, 'body_length_max': 5.207,
                                        'body_width_min': 3.810, 'body_width_max': 4.064,
                                        'overall_width': 5.994, 'overall_width_min': 5.791,
                                        'overall_width_max': 6.197, 'pin_pitch': 1.27,
                                        'pin_width': .406}
            part['dimension_reference'] = {'document': f'Broadcom HCPL-{code} datasheet, SO-8 package drawing',
                                           'pages': [6], 'notes': 'Nominal dimensions and manufacturer tolerances; total length including flash reaches 5.461 mm.'}
    fod817 = extras_dict.get('electronic_ic_optocoupler_phototransistor_output_optocoupler_sop_4_onsemi_fod817as')
    if fod817 is not None:
        fod817['dimensions_mm'] = {'length': 6.5, 'width': 4.6, 'height': 4.0}
        fod817['ic_dimensions_mm'] = {'body_length': 6.5, 'body_width': 4.6,
                                     'body_length_min': 6.0, 'body_length_max': 7.0,
                                     'body_width_min': 4.1, 'body_width_max': 5.1,
                                     'overall_width': 10.16, 'overall_width_min': 9.86,
                                     'overall_width_max': 10.46, 'pin_pitch': 2.54}
        fod817['dimension_reference'] = {'document': 'Fairchild FOD817 datasheet surface-mount drawing',
                                         'pages': [5], 'notes': 'Nominal body and lead-span midpoints; height is maximum.'}
    for current, dimensions in {
        'electronic_ic_logic_16_bit_bus_buffer_tri_state_tssop_48_onsemi_74lcx16244mtdx': {'length': 12.5, 'width': 6.1},
        'electronic_ic_logic_4_to_16_line_decoder_demultiplexer_latched_soic_24_300mil_texas_instruments_cd74hc4514m96': {'length': 15.4, 'width': 7.5},
        'electronic_ic_logic_power_logic_octal_shift_register_driver_soic_20_300mil_texas_instruments_tpic6b595dwr': {'length': 12.8, 'width': 7.5},
    }.items():
        if current in extras_dict:
            extras_dict[current]['dimensions_mm'] = dimensions

    ti_bus_switches = {
        'electronic_ic_logic_octal_fet_bus_switch_soic_20_300mil_texas_instruments_sn74cbt3244dwr':
            ['1OE_N', '1A1', '2B4', '1A2', '2B3', '1A3', '2B2', '1A4', '2B1', 'GND', '2A1', '1B4', '2A2', '1B3', '2A3', '1B2', '2A4', '1B1', '2OE_N', 'VCC'],
        'electronic_ic_logic_octal_fet_bus_switch_tssop_20_texas_instruments_sn74cbtlv3245apwr':
            ['NC', 'A1', 'A2', 'A3', 'A4', 'A5', 'A6', 'A7', 'A8', 'GND', 'B8', 'B7', 'B6', 'B5', 'B4', 'B3', 'B2', 'B1', 'OE_N', 'VCC'],
        'electronic_ic_logic_quad_2_channel_fet_multiplexer_ssop_16_4_4mm_texas_instruments_sn74cb3q3257dbqr':
            ['S', '1B1', '1B2', '1A', '2B1', '2B2', '2A', 'GND', '3A', '3B2', '3B1', '4A', '4B2', '4B1', 'OE_N', 'VCC'],
    }
    for current, names in ti_bus_switches.items():
        if current in extras_dict:
            extras_dict[current]['pins'] = _pin_map(names)
            if current.endswith('texas_instruments_sn74cb3q3257dbqr'):
                # TI DBQ0016A body; the legacy taxonomy's 4.4 mm is incorrect.
                extras_dict[current]['dimensions_mm'] = {'length': 4.9, 'width': 3.9}

    cd4067 = extras_dict.get('electronic_ic_logic_16_channel_analog_multiplexer_soic_24_300mil_texas_instruments_cd4067bm96')
    if cd4067 is not None:
        # TI SCHS052D figure 4-1 and DW mechanical data; INHIBIT is active high.
        cd4067['pins'] = _pin_map(['COMMON', '7', '6', '5', '4', '3', '2', '1', '0', 'A', 'B', 'VSS',
                                   'D', 'C', 'INHIBIT', '15', '14', '13', '12', '11', '10', '9', '8', 'VDD'])
        cd4067['dimensions_mm'] = {'length': 15.4, 'width': 7.5}

    logic_48_transceiver = [
        '1DIR', '1B1', '1B2', 'GND', '1B3', '1B4', 'VCC', '1B5', '1B6', 'GND', '1B7', '1B8',
        '2B1', '2B2', 'GND', '2B3', '2B4', 'VCC', '2B5', '2B6', 'GND', '2B7', '2B8', '2DIR',
        '2OE', '2A8', '2A7', 'GND', '2A6', '2A5', 'VCC', '2A4', '2A3', 'GND', '2A2', '2A1',
        '1A8', '1A7', 'GND', '1A6', '1A5', 'VCC', '1A4', '1A3', 'GND', '1A2', '1A1', '1OE',
    ]
    logic_48_parts = {
        'electronic_ic_logic_16_bit_bus_buffer_tri_state_ssop_48_300mil_texas_instruments_sn74abt162244dlrg4': (
            ['1OE', '1Y1', '1Y2', 'GND', '1Y3', '1Y4', 'VCC', '2Y1', '2Y2', 'GND', '2Y3', '2Y4',
             '3Y1', '3Y2', 'GND', '3Y3', '3Y4', 'VCC', '4Y1', '4Y2', 'GND', '4Y3', '4Y4', '4OE',
             '3OE', '4A4', '4A3', 'GND', '4A2', '4A1', 'VCC', '3A4', '3A3', 'GND', '3A2', '3A1',
             '2A4', '2A3', 'GND', '2A2', '2A1', 'VCC', '1A4', '1A3', 'GND', '1A2', '1A1', '2OE'], (15.88, 7.49)),
        'electronic_ic_logic_16_bit_bus_transceiver_tri_state_ssop_48_300mil_texas_instruments_sn74lvch16245adlr': (logic_48_transceiver, (15.88, 7.49)),
        'electronic_ic_logic_16_bit_bus_transceiver_tri_state_ssop_48_300mil_texas_instruments_sn74lvth16245adlr': (logic_48_transceiver, (15.88, 7.49)),
        'electronic_ic_logic_16_bit_d_type_flip_flop_tri_state_tssop_48_onsemi_74lcx16374mtdx': (
            ['OE1', 'O0', 'O1', 'GND', 'O2', 'O3', 'VCC', 'O4', 'O5', 'GND', 'O6', 'O7',
             'O8', 'O9', 'GND', 'O10', 'O11', 'VCC', 'O12', 'O13', 'GND', 'O14', 'O15', 'OE2',
             'CP2', 'I15', 'I14', 'GND', 'I13', 'I12', 'VCC', 'I11', 'I10', 'GND', 'I9', 'I8',
             'I7', 'I6', 'GND', 'I5', 'I4', 'VCC', 'I3', 'I2', 'GND', 'I1', 'I0', 'CP1'], (12.5, 6.1)),
    }
    for current, (names, dimensions) in logic_48_parts.items():
        if current in extras_dict:
            part = extras_dict[current]
            part['pins'] = _pin_map(names)
            if dimensions is not None:
                part['dimensions_mm'] = {'length': dimensions[0], 'width': dimensions[1]}

    ti_power_parts = {
        "electronic_ic_power_management_battery_charger_ic_qfn_20_ep_texas_instruments_bq24070rhlr": (
            ["VREF", "STAT1", "STAT2", "IN", "BAT", "BAT", "ISET2", "MODE", "CE", "ISET1", "VSS", "TS", "DPPM", "TMR", "OUT", "OUT", "OUT", "PG", "GND", "GND"], (4.5, 3.5)),
        "electronic_ic_power_management_buck_converter_soic_8_ep_texas_instruments_tps5430ddar": (
            ["BOOT", "NC", "NC", "VSENSE", "ENA", "GND", "VIN", "PH"], (4.9, 3.9)),
        "electronic_ic_power_management_buck_converter_vssop_10_texas_instruments_tps62000dgsr": (
            ["VIN", "FC", "GND", "PG", "FB", "ILIM", "SYNC", "EN", "L", "PGND"], (3.0, 3.0)),
        "electronic_ic_power_management_buck_converter_wson_8_ep_2x2_texas_instruments_tps62067dsgr": (
            ["PGND", "SW", "AGND", "FB", "EN", "PG", "AVIN", "PVIN"], (2.0, 2.0)),
        "electronic_ic_power_management_charge_pump_regulated_converter_htssop_20_ep_texas_instruments_tps60110pwpr": (
            ["GND", "SYNC", "ENABLE", "FB", "OUT", "C1+", "IN", "C1-", "PGND", "PGND", "PGND", "PGND", "C2-", "IN", "C2+", "OUT", "SKIP", "COM", "CLK", "GND"], (6.5, 4.4)),
    }
    for current, (names, dimensions) in ti_power_parts.items():
        if current in extras_dict:
            part = extras_dict[current]
            part["pins"] = _pin_map(names)
            if dimensions is not None:
                part["dimensions_mm"] = {"length": dimensions[0], "width": dimensions[1]}

    at25 = extras_dict.get('electronic_ic_memory_spi_nor_flash_32_mbit_soic_8_208mil_renesas_at25df321a_sh_t')
    if at25 is not None:
        at25['pins'] = _pin_map(['CS', 'SO/SOI', 'WP', 'GND', 'SI/SIO', 'SCK', 'HOLD', 'VCC'])
        at25['dimensions_mm'] = {'length': 5.24, 'width': 5.29}
        at25['dimension_reference'] = {
            'document': 'Atmel AT25DF321A datasheet 3686C, 8S2 drawing p. 56',
            'notes': 'Midpoints of body limits 5.13–5.35 by 5.18–5.40 mm; resin burrs excluded.',
        }

    murata_resonator = extras_dict.get(
        'electronic_crystal_sip_3_2_5mm_through_hole_ceramic_resonator_4_mhz_15_pf_30_ohm_esr_murata_electronics_cstls4m00g53_b0')
    if murata_resonator is not None:
        murata_resonator['pins'] = _pin_map(['RESONATOR', 'COMMON', 'RESONATOR'])
        murata_resonator['dimensions_mm'] = {'length': 8.0, 'width': 3.0}
        murata_resonator['dimension_reference'] = {
            'document': 'Murata CERALOCK catalogue P16E, CSTLS_G drawing, p. 30 (PDF p. 32)',
            'notes': 'Nominal family body, 8.0 ± 1.0 by 3.0 ± 1.0 mm; catalogue says typical specifications, obtain exact approval sheet for footprint.',
        }

    for suffix in ('ir2110strpbf', 'ir2112spbf', 'ir2113strpbf'):
        current = 'electronic_ic_driver_half_bridge_gate_driver_soic_16_infineon_' + suffix
        if current in extras_dict:
            part = extras_dict[current]
            part['pins'] = _pin_map(['LO', 'COM', 'VCC', 'NC', 'NC', 'VS', 'VB', 'HO',
                                     'NC', 'NC', 'VDD', 'HIN', 'SD', 'LIN', 'VSS', 'NC'])
            part['dimensions_mm'] = {'length': 10.3, 'width': 7.5}
            part['dimension_reference'] = {
                'document': 'International Rectifier SOIC-16W MS-013AA drawing',
                'notes': 'Body midpoint dimensions from 10.10–10.50 by 7.40–7.60 mm limits; mold protrusions excluded.',
            }

    bl1117 = extras_dict.get("electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_223_3_shanghai_belling_bl1117_33cx")
    if bl1117 is not None:
        bl1117["pins"] = _pin_map(["GND", "VOUT", "VIN"])

    at89 = extras_dict.get("electronic_ic_microcontroller_8_bit_8051_dip_20_microchip_at89c2051_24pu")
    if at89 is not None:
        at89["pins"] = _pin_map([
            "RST/VPP", "P3.0", "P3.1", "XTAL2", "XTAL1", "P3.2", "P3.3", "P3.4", "P3.5", "GND",
            "P3.7", "P1.0", "P1.1", "P1.2", "P1.3", "P1.4", "P1.5", "P1.6", "P1.7", "VCC",
        ])
        at89["dimensions_mm"] = {"length": 26.924, "width": 7.112}
        at89["dimension_reference"] = {
            "document": "Atmel AT89C2051 datasheet 0368H, 20P3 drawing, p. 17",
            "notes": "Maximum body dimensions shown for illustration; exclude up to 0.25 mm mold flash. Not nominal dimensions or an approved land pattern.",
        }

    for suffix in ("viper12adipe", "viper22adipe"):
        current = "electronic_ic_power_management_offline_switching_converter_dip_8_stmicroelectronics_" + suffix
        if current in extras_dict:
            part = extras_dict[current]
            part["pins"] = _pin_map(["SOURCE", "SOURCE", "FB", "VDD", "DRAIN", "DRAIN", "DRAIN", "DRAIN"])
            part["dimensions_mm"] = {"length": 9.27, "width": 6.35}
            part["dimension_reference"] = {
                "document": "ST VIPer12A-E / VIPer22A-E DIP-8 mechanical data",
                "notes": "Nominal 9.27 x 6.35 mm molded body; verify tolerances and lead geometry before PCB use.",
            }

    ch342 = extras_dict.get("electronic_ic_converter_usb_to_serial_converter_qfn_24_wch_ch342f")
    if ch342 is not None:
        ch342["pins"]["pin_0"] = {"number": "0", "name": "GND", "type": "gnd"}

    # Keep the generic dual MOSFET's package drawing explicit.  The identity
    # is intentionally generic, but its physical SC-70-6/SOT-363 outline is
    # not: 2.0 x 1.25 mm body, 0.65 mm pitch, six terminals.
    sot363_generic = extras_dict.get("electronic_transistor_sot_363_6_mosfet_n_channel_dual")
    if sot363_generic is not None:
        sot363_generic["dimensions_mm"] = {"length": 2.0, "width": 1.25, "height": 0.95}
        sot363_generic["package_drawing"] = _sot363()
        sot363_generic["transistor_dimensions_mm"] = {
            "body_length_nominal": 2.0,
            "body_length_minimum": 1.8,
            "body_length_maximum": 2.2,
            "body_width_nominal": 1.25,
            "body_width_minimum": 1.15,
            "body_width_maximum": 1.35,
            "overall_width_nominal": 2.1,
            "overall_width_minimum": 2.0,
            "overall_width_maximum": 2.2,
            "pin_pitch": 0.65,
        }
        sot363_generic["dimension_reference"] = {
            "document": "Nexperia SOT363 package outline",
            "notes": "SC-88/SOT-363: 2.0 mm nominal body length, 1.25 mm body width, 0.65 mm pitch, 2.1 mm nominal lead span.",
        }
        sot363_generic["datasheet_url"] = "https://assets.nexperia.com/documents/package-information/SOT363.pdf"

    # Package-accurate sensor bodies and the small sensor/module families.
    sensors = {
        "electronic_sensor_imu_lga_24_st_lsm9ds1tr": (3.5, 3.0, [
            "VDDIO", "SCL/SPC", "VDDIO", "SDA/SDI/SDO", "SDO_A/G", "SDO_M",
            "CS_A/G", "CS_M", "DRDY_M", "INT_M", "INT1_A/G", "INT2_A/G",
            "DEN_A/G", "RES", "RES", "RES", "RES", "RES", "GND", "GND",
            "CAP", "VDD", "VDD", "C1",
        ], _module(3.5, 3.0, [str(i) for i in range(1, 25)])),
        # 10 leads and exposed ground pad 11, ams CCS811 datasheet Figure 4.
        "electronic_sensor_air_quality_lga_20_ams_ccs811b_jopr": (4.0, 2.7, [
            "ADDR", "nRESET", "nINT", "PWM", "Sense", "VDD", "nWAKE",
            "AUX", "SDA", "SCL", "GND",
        ], None),
        "electronic_sensor_light_proximity_ch_6_liteon_ltr_507als_01": (2.65, 2.0, [str(i) for i in range(1, 9)], _module(2.65, 2.0, [str(i) for i in range(1, 9)], body=(1.8, 1.3))),
        "electronic_sensor_pressure_temperature_lga_10_bosch_bmp388": (2.0, 2.0, ["VDDIO", "SCK", "VSS", "SDI", "SDO", "CSB", "INT", "VSS", "VSS", "VDD"], _bmp388_lga10()),
        "electronic_sensor_accelerometer_lga_14_analog_devices_adxl345": (5.0, 3.0, ["VDD", "GND", "RESERVED", "GND", "GND", "VS", "CS", "INT1", "INT2", "NC", "RESERVED", "SDO_ALT_ADDRESS", "SDA_SDI_SDIO", "SCL_SCLK"], _adxl345_lga14()),
        "electronic_sensor_accelerometer_lga_14_analog_devices_adxl343": (5.0, 3.0, ["VDD", "GND", "RESERVED", "GND", "GND", "VS", "CS", "INT1", "INT2", "NC", "RESERVED", "SDO_ALT_ADDRESS", "SDA_SDI_SDIO", "SCL_SCLK"], _adxl345_lga14()),
        "electronic_sensor_accelerometer_lga_16_st_lis3dhtr": (3.0, 3.0, ["VDDIO", "NC", "NC", "SCL_SPC", "GND", "SDA_SDI_SDO", "SDO_SA0", "CS", "INT2", "RES", "INT1", "GND", "ADC3", "VDD", "ADC2", "ADC1"], _lis3dh_lga16()),
        # Bosch BST-BMV080-DS000-12 Table 11: sensor flex pin numbering.
        "electronic_sensor_particulate_matter_module_bosch_bmv080": (20.0, 5.5, [
            "VDDL", "VSSA", "VDDA", "CSB", "MOSI", "SCK", "PS",
            "VDDIO", "VSSD", "VDDD", "MISO", "IRQ", "NC",
        ], None),
    }
    for current, (length, width, pins, drawing) in sensors.items():
        if current in extras_dict:
            _set(extras_dict[current], dimensions={"length": length, "width": width}, pins=pins, drawing=drawing)
    cj_id = 'electronic_ic_power_management_voltage_reference_to_92_3_jiangsu_changjing_electronics_technology_co_ltd_cj431_ta'
    if cj_id in extras_dict:
        cj = extras_dict[cj_id]
        cj['file_copy'] = [dict(file_source=f'parts_source/{cj_id}/datasheet.pdf', file_destination='datasheet.pdf')]
        cj['dimension_reference'] = dict(document='CJ431 TO-92 p4, C2080 supplier link',
            notes='Maximum molded envelope. Verify manufacturer and lead forming before PCB use.')
        cj['dimensions_mm'] = dict(length=4.7, width=3.7, height=4.7)
    ir_id = 'electronic_ic_driver_three_phase_gate_driver_soic_28_infineon_ir2136strpbf'
    if ir_id in extras_dict:
        ir = extras_dict[ir_id]
        ir['dimensions_mm'] = dict(length=17.9, width=7.5, height=2.65)
        ir['dimension_reference'] = dict(
            document='IR2136S pp9-10,34,36, 28-lead wide SOIC, C2980',
            notes='Nominal molded body, maximum seated height. Overall span 10.00 to 10.65 mm. Leave unlabelled pins 17, 21 and 25 open.')
        ir['file_copy'] = [dict(file_source=f'parts_source/{ir_id}/datasheet.pdf', file_destination='datasheet.pdf')]
        ir['pins'] = _pin_map(('VCC ~HIN1 ~HIN2 ~HIN3 ~LIN1 ~LIN2 ~LIN3 ~FAULT ITRIP EN RCIN VSS COM '
                               'LO3 LO2 LO1 DNU VS3 HO3 VB3 DNU VS2 HO2 VB2 DNU VS1 HO1 VB1').split())
        for n in (17, 21, 25):
            ir['pins'][f'pin_{n}']['type'] = 'no_connect'
        for n in (13, 18, 20, 22, 24, 26, 28):
            ir['pins'][f'pin_{n}']['type'] = 'power'
    bmv080 = extras_dict.get('electronic_sensor_particulate_matter_module_bosch_bmv080')
    if bmv080 is not None:
        bmv080['dimensions_mm']['height'] = 3.005  # nominal, datasheet Table 7
        bmv080['pins']['pin_8']['type'] = 'power'
        bmv080.pop('package_drawing', None)
    ccs811 = extras_dict.get('electronic_sensor_air_quality_lga_20_ams_ccs811b_jopr')
    if ccs811 is not None:
        ccs811['dimensions_mm']['height'] = 1.1  # maximum, datasheet Figure 24
        ccs811.pop('package_drawing', None)
    ltr507 = extras_dict.get('electronic_sensor_light_proximity_ch_6_liteon_ltr_507als_01')
    if ltr507 is not None:
        # Placeholder drawing is not a manufacturer-verified optical package.
        ltr507.pop('package_drawing', None)
    for current, reference, url in [
        ("electronic_sensor_accelerometer_lga_14_analog_devices_adxl345", {"document": "Analog Devices ADXL345 datasheet, CC-14-1", "notes": "14-terminal LGA, 5.00 x 3.00 x 1.00 mm; top view has six pads on each long edge and one end pad at each short edge."}, "https://www.analog.com/media/en/technical-documentation/data-sheets/adxl345.pdf"),
        ("electronic_sensor_accelerometer_lga_14_analog_devices_adxl343", {"document": "Analog Devices ADXL343 datasheet, CC-14-1", "notes": "14-terminal LGA, 5.00 x 3.00 x 1.00 mm; pinout and land pattern follow the ADXL343 top-view pin table and CC-14-1 outline."}, "https://www.analog.com/media/en/technical-documentation/data-sheets/ADXL343.pdf"),
        ("electronic_sensor_accelerometer_lga_16_st_lis3dhtr", {"document": "ST LIS3DH datasheet, LGA-16 package information", "notes": "3.00 x 3.00 mm body, 1.00 mm maximum height, with 5/3/5/3 contacts around the package."}, "https://www.st.com/resource/en/datasheet/lis3dh.pdf"),
        ("electronic_sensor_pressure_temperature_lga_10_bosch_bmp388", {"document": "Bosch BMP388 datasheet, Figure 26 and landing pattern", "notes": "10-pin metal-lid LGA, 2.00 x 2.00 x 0.75 mm; pads are the Bosch 1.525 mm bottom-view array."}, "https://www.bosch-sensortec.com/media/boschsensortec/downloads/datasheets/bst-bmp388-ds001.pdf"),
        ("electronic_sensor_particulate_matter_module_bosch_bmv080", {"document": "Bosch BMV080 BST-BMV080-DS000-12, Table 7 and Tables 10-11", "notes": "Nominal 20.0 mm flex length, 4.4 mm width (5.5 mm at ZIF ears), and 3.005 mm total height. Thirteen sensor flex contacts; PCB connector numbering may differ."}, "https://www.bosch-sensortec.com/media/boschsensortec/downloads/datasheets/bst-bmv080-ds000.pdf"),
        ("electronic_sensor_air_quality_lga_20_ams_ccs811b_jopr", {"document": "ams CCS811 datasheet v1-00, Figures 4, 24, 25 and 27", "notes": "CCS811B-JOPR has ten leads plus exposed ground pad, 4.0 x 2.7 mm body and 1.1 mm maximum height. The legacy lga_20 identifier is incorrect."}, "https://cdn-shop.adafruit.com/product-files/3566/3566_datasheet.pdf"),
    ]:
        if current in extras_dict:
            extras_dict[current]["dimension_reference"] = reference
            extras_dict[current]["datasheet_url"] = url
    modules = {
        "electronic_sensor_gnss_module_quectel_l86_m33": (18.4, 18.4, 12, True),
        "electronic_sensor_gnss_module_u_blox_sam_m8q": (15.5, 15.5, 20, True),
        "electronic_sensor_gnss_module_u_blox_dan_f10n": (20.0, 20.0, 56, True),
        "electronic_sensor_gnss_module_u_blox_neo_f10n": (12.2, 16.0, 24, False),
    }
    for current, (length, width, count, antenna) in modules.items():
        if current in extras_dict:
            _set(extras_dict[current], dimensions={"length": length, "width": width}, pins=[str(i) for i in range(1, count + 1)], drawing=_module(length, width, [str(i) for i in range(1, count + 1)], antenna=antenna))
    l86 = extras_dict.get('electronic_sensor_gnss_module_quectel_l86_m33')
    if l86 is not None:
        l86['dimensions_mm']['height'] = 6.95
        l86['pins'] = _pin_map(['RXD1', 'TXD1', 'GND', 'VCC', 'V_BCKP', '1PPS',
                                'FORCE_ON', 'AADET_N', 'NC', 'RESET', 'EX_ANT', 'GND'])
        # The generic four-sided drawing does not represent the two-sided L86.
        l86.pop('package_drawing', None)
        l86['datasheet_url'] = 'https://www.quectel.com/content/uploads/2021/03/Quectel_L86_Hardware_Design_V1.3.pdf'
        l86['dimension_reference'] = {'document': 'Quectel L86 Hardware Design V1.3, sections 2.1, 3.1 and 7.4',
                                      'notes': 'L86-M33 is a 12-pin module, nominally 18.4 x 18.4 x 6.95 mm.'}
    sam = extras_dict.get('electronic_sensor_gnss_module_u_blox_sam_m8q')
    if sam is not None:
        sam['dimensions_mm']['height'] = 6.3
        sam['pins'] = _pin_map(['GND', 'VCC_IO', 'V_BCKP', 'GND', 'GND', 'GND',
            'TIMEPULSE', 'SAFEBOOT_N', 'SDA', 'GND', 'GND', 'SCL', 'TXD', 'RXD',
            'GND', 'GND', 'VCC', 'RESET_N', 'EXTINT0', 'GND'])
        sam.pop('package_drawing', None)
        sam['datasheet_url'] = 'https://cdn.sparkfun.com/assets/4/e/b/9/f/SAM-M8Q_DataSheet__UBX-16012619_.pdf'
        sam['dimension_reference'] = {'document': 'u-blox SAM-M8Q data sheet UBX-16012619 R04, sections 2 and 5',
                                      'notes': '20-pin module, nominal 15.5 x 15.5 x 6.3 mm; maximum body width 15.9 mm.'}
    neo = extras_dict.get('electronic_sensor_gnss_module_u_blox_neo_f10n')
    if neo is not None:
        neo['dimensions_mm']['height'] = 2.4
        neo['pins'] = _pin_map(['SAFEBOOT_N', 'RESERVED', 'TIMEPULSE', 'EXTINT',
            'RESERVED', 'RESERVED', 'RESERVED', 'RESET_N', 'VCC_RF', 'GND', 'RF_IN',
            'GND', 'GND', 'LNA_EN', 'RESERVED', 'RESERVED', 'RESERVED', 'RESERVED',
            'RESERVED', 'TXD', 'RXD', 'V_BCKP', 'VCC', 'GND'])
        neo.pop('package_drawing', None)
        neo['datasheet_url'] = 'https://raw.githubusercontent.com/sparkfun/SparkFun_u-blox_NEO-F10N/main/docs/assets/component_documentation/NEO-F10N_DataSheet_UBX-23002117.pdf'
        neo['dimension_reference'] = {'document': 'u-blox NEO-F10N data sheet UBX-23002117 R03, sections 3 and 6',
                                      'notes': '24-pin module, nominal 16.0 x 12.2 x 2.4 mm; account for residual tabs.'}
    dan = extras_dict.get('electronic_sensor_gnss_module_u_blox_dan_f10n')
    if dan is not None:
        dan['dimensions_mm']['height'] = 11.6
        dan['pins'] = _pin_map(['GND'] * 8 + ['RXD', 'TXD', 'RESERVED', 'RESERVED'] +
            ['GND'] * 3 + ['RESET_N', 'EXTINT', 'SAFEBOOT_N', 'GND', 'TIMEPULSE'] +
            ['GND'] * 3 + ['RESERVED', 'RESERVED'] + ['GND'] * 5 +
            ['VCC_RF', 'ANT_CTRL', 'GND', 'EXT_RF_IN', 'GND', 'RESERVED', 'GND',
             'GND', 'LNA_EN'] + ['GND'] * 5 + ['RESERVED', 'RESERVED'] + ['GND'] * 5 +
            ['VCC', 'VCC', 'GND', 'V_BCKP', 'GND'])
        dan.pop('package_drawing', None)
        dan['datasheet_url'] = 'https://www.u-blox.com/sites/default/files/documents/DAN-F10N_DataSheet_UBXDOC-963802114-13074.pdf'
        dan['dimension_reference'] = {'document': 'u-blox DAN-F10N UBXDOC-963802114-13074 R05 sections 3, 6 and integration manual UBXDOC-963802114-13252 R03 sections 1.3, 4.5',
                                      'notes': 'DAN-F10N-01B-00. Nominal 20 x 20 x 11.6 mm. Allow for residual tabs. The 21 mm courtyard does not include the RF clearance.'}
        for filename in ('datasheet.pdf', 'integration_manual.pdf'):
            copy = dict(file_source=f'parts_source/electronic_sensor_gnss_module_u_blox_dan_f10n/{filename}',
                        file_destination=filename)
            if copy not in dan.setdefault('file_copy', []):
                dan['file_copy'].append(copy)

    # Simple, physically legible two-terminal and protection parts.
    simple = {
        "electronic_diode_schottky_sod_323_infineon_bat20j": ({"length": 1.7, "width": 1.25}, ["K", "A"], _gullwing(["1", "2"], body=(1.7, 1.25), overall=(2.8, 1.8), pad_width=0.55)),
        "electronic_diode_switching_sod_323_onsemi_1n4148ws": ({"length": 1.7, "width": 1.25}, ["K", "A"], _gullwing(["1", "2"], body=(1.7, 1.25), overall=(2.8, 1.8), pad_width=0.55)),
        "electronic_diode_switching_sod_123_onsemi_1n4148w": ({"length": 2.6, "width": 1.6}, ["K", "A"], _gullwing(["1", "2"], body=(2.0, 1.3), overall=(2.6, 1.6), pad_width=0.55)),
        "electronic_diode_tvs_array_sot_143_nxp_prtr5v0u2x": ({"length": 3.0, "width": 1.3}, ["GND", "IO1", "IO2", "VCC"], _qfn(["1", "2", "3", "4"], body=(2.9, 1.3), overall=(3.8, 2.5))),
        "electronic_resistor_1210_0_1_ohm": ({"length": 3.2, "width": 2.5}, ["1", "2"], _chip_passive(3.2, 2.5)),
        "electronic_crystal_5032_surface_mount_2_pin_8_mhz_20_pf": ({"length": 5.0, "width": 3.2}, ["1", "2"], _two_pin_crystal(5.0, 3.2)),
        "electronic_crystal_3215_surface_mount_2_pin_32_768_khz_12_5_pf": ({"length": 3.2, "width": 1.5}, ["1", "2"], _two_pin_crystal(3.2, 1.5)),
        "electronic_potentiometer_trimmer_through_hole_10_kilo_ohm_bourns_tc33x_2_103e": ({"length": 3.8, "width": 3.6}, ["CCW", "WIPER", "CW"], _tc33x2_trimmer()),
        "electronic_potentiometer_trimmer_through_hole_1_mega_ohm_bourns_tc33x_2_105e": ({"length": 3.8, "width": 3.6}, ["CCW", "WIPER", "CW"], _tc33x2_trimmer()),
        "electronic_capacitor_0603_2200_pico_farad": ({"length": 1.6, "width": 0.8}, ["1", "2"], _gullwing(["1", "2"], body=(1.0, 0.8), overall=(1.8, 1.3), pad_width=0.5, pin_one=False)),
        # Standard 0603 inductors use the same rectangular body and gull-wing
        # contact geometry as 0603 chip resistors; they are non-polarized, so
        # do not add a misleading pin-one dot.
        "electronic_inductor_0603_30_ohm": ({"length": 1.6, "width": 0.8}, ["1", "2"], _gullwing(["1", "2"], body=(1.0, 0.8), overall=(1.8, 1.3), pad_width=0.5, pin_one=False)),
        "electronic_inductor_0603_470_ohm": ({"length": 1.6, "width": 0.8}, ["1", "2"], _gullwing(["1", "2"], body=(1.0, 0.8), overall=(1.8, 1.3), pad_width=0.5, pin_one=False)),
        "electronic_inductor_0603_10_micro_henry_taiyo_yuden_lbmf1608t100k": ({"length": 1.6, "width": 0.8, "height": 0.8}, ["1", "2"], None),
        "electronic_ferrite_bead_0603_220_ohm_2_2_amp_murata_blm18kg221sn1d": ({"length": 1.6, "width": 0.8}, ["1", "2"], _gullwing(["1", "2"], body=(1.0, 0.8), overall=(1.8, 1.3), pad_width=0.5, pin_one=False)),
        "electronic_fuse_0805_resettable_6_volt_0_5_amp_1_amp": ({"length": 2.0, "width": 1.25}, ["1", "2"], _gullwing(["1", "2"], body=(1.6, 1.0), overall=(2.3, 1.5), pad_width=0.55)),
        "electronic_fuse_1210_resettable_6_volt_2_amp_4_amp": ({"length": 3.2, "width": 2.5}, ["1", "2"], _gullwing(["1", "2"], body=(2.6, 1.9), overall=(3.6, 2.8), pad_width=0.75)),
        "electronic_fuse_0603_resettable_bourns_mf_fsmf": ({"length": 1.6, "width": 0.8}, ["1", "2"], _gullwing(["1", "2"], body=(1.0, 0.7), overall=(1.8, 1.2), pad_width=0.45, pin_one=False)),
        "electronic_switch_tactile_surface_mount_switronic_it_1109s": ({"length": 6.0, "width": 6.0}, ["1", "2", "3", "4"], _button(6.0, 6.0, 4)),
    }
    for current, (dimensions, pins, drawing) in simple.items():
        if current in extras_dict:
            _set(extras_dict[current], dimensions=dimensions, pins=pins, drawing=drawing)

    antenna = extras_dict.get('electronic_antenna_3216_surface_mount_ceramic_yageo_ant3216ll00r2400a')
    if antenna is not None:
        antenna.update({'manufacturer': 'Yageo', 'part_number_manufacturer': 'ANT3216LL00R2400A',
                        'dimensions_mm': {'length': 3.2, 'width': 1.6, 'height': 1.2},
                        'datasheet_url': 'https://www.datasheetarchive.com/datasheet/ANT3216LL00R2400A/Yageo?term=ant3216ll00r2400a&version=1',
                        'dimension_reference': {'document': 'Yageo ANT3216LL00R2400A product specification V0, pp3–4',
                            'notes': '3.20 x 1.60 x 1.20 mm, each +/-0.15 mm. S1 is the feed; S2 is a soldering point. Review evaluation-board layout and RF keepout.'}})
        antenna.pop('pins', None)
        antenna.pop('package_drawing', None)

    for model in ('slb9665', 'slb9670'):
        tpm = extras_dict.get('electronic_ic_trusted_platform_module_trusted_platform_module_qfn_32_5_mm_x_5_mm_infineon_' + model)
        if tpm is not None:
            # Old illustration had 0.625 mm pitch and a 2.1 mm exposed pad.
            tpm.pop('pins', None)
            tpm.pop('package_drawing', None)

    rfcmf = extras_dict.get('electronic_transformer_surface_mount_usb_coilcraft_rfcmf1220100m4t')
    if rfcmf is not None:
        rfcmf.update({'manufacturer': 'Walsin Technology Corporation',
                      'part_number_manufacturer': 'RFCMF1220100M4T',
                      'name_short': 'Walsin RFCMF1220100M4T USB common-mode filter',
                      'dimensions_mm': {'length': 2.0, 'width': 1.2, 'height': 1.0},
                      'datasheet_url': 'https://www.passivecomponent.com/wp-content/uploads/2018/10/RF-Filter.pdf',
                      'dimension_reference': {'document': 'Walsin RF Filter catalog, p71 (PDF p74)',
                          'notes': 'Common-mode filter, nominal 1.20 x 2.00 x 1.00 mm. Catalog does not specify a PCB land pattern or numbered terminals.'}})
        rfcmf.pop('pins', None)
        rfcmf.pop('package_drawing', None)

    mlt_id = 'electronic_buzzer_surface_mount_mu_rata_mlt_8530'
    mlt = extras_dict.get(mlt_id)
    if mlt is not None:
        # Project BOM identifies C94599 as Huaneng, not the legacy Murata ID.
        mlt.update({'manufacturer': 'Jiangsu Huaneng Elec',
                    'part_number_manufacturer': 'MLT-8530',
                    'part_number_jlcpcb': 'C94599', 'part_number_lcsc': 'C94599',
                    'product_url': 'https://jlcpcb.com/partdetail/C94599',
                    'name_readable_override': 'Huaneng MLT-8530 passive SMD buzzer',
                    'file_copy': [dict(file_source=f'parts_source/{mlt_id}/datasheet.pdf', file_destination='datasheet.pdf')],
                    'dimensions_mm': {'length': 8.5, 'width': 8.5, 'height': 3.0},
                    'pins': {'pin_1': dict(number='1', name='+', type='passive'),
                             'pin_2': dict(number='2', name='-', type='passive')},
                    'dimension_reference': {'document': 'Jiangsu Huaneng MLT-8530, 2017-05-22 pp2,4',
                                            'notes': 'Body 8.5 square, terminal envelope 8.7 square, height 3.0 mm. General tolerance +/-0.3 mm. Pin numbers assigned by KiCad polarity. Two isolated dummy lands.'}})
        mlt.pop('package_drawing', None)

    ml414h = extras_dict.get('electronic_battery_coin_cell_6_8_mm_maxell_ml414h')
    if ml414h is not None:
        # SparkFun's cited Seiko ML414H is 4.8 mm, not the 6.8 mm
        # recorded in the legacy ID; identify the purchased item first.
        for field in ('dimensions_mm', 'pins', 'package_drawing', 'manufacturer', 'part_number_manufacturer'):
            ml414h.pop(field, None)
        ml414h['name_short'] = 'ML414H rechargeable coin cell (identity under review)'
        ml414h['dimension_reference'] = {
            'document': 'https://media.digikey.com/PDF/Data%20Sheets/Seiko%20Instruments%20PDFs/ML414H_E.pdf',
            'notes': 'Seiko ML414H candidate is 4.8 mm diameter by 1.4 mm height, conflicting with legacy 6.8 mm Maxell identity. Verify actual order and terminal variant.'}

    rocket_usb = extras_dict.get('electronic_connector_micro_usb_surface_mount_9_pin_rocketscream_micro_usb')
    if rocket_usb is not None:
        for field in ('manufacturer', 'part_number_manufacturer', 'datasheet_url',
                      'dimensions_mm', 'connector_dimensions_mm', 'pins', 'package_drawing'):
            rocket_usb.pop(field, None)

    ufl = extras_dict.get('electronic_connector_u_fl_surface_mount_i_pex_u_fl_r_smt_1')
    if ufl is not None:
        # The ID combines I-PEX and a Hirose-like order code.  Do not attach
        # a hypothetical part's pin numbering or land geometry to the record.
        for field in ('dimensions_mm', 'pins', 'package_drawing'):
            ufl.pop(field, None)
        ufl['dimension_reference'] = {
            'document': 'https://www.i-pex.com/sites/default/files/downloads/pdf/CATALOG_MHF_I_E.pdf',
            'notes': 'I-PEX MHF I 20279-001E-03 is a candidate only; confirm the actual manufacturer and complete order code.',
        }

    lbmf = extras_dict.get('electronic_inductor_0603_10_micro_henry_taiyo_yuden_lbmf1608t100k')
    if lbmf is not None:
        lbmf.pop('package_drawing', None)
        lbmf['datasheet_url'] = 'https://media.digikey.com/pdf/Data%20Sheets/Taiyo%20Yuden%20PDFs%20URL%20links/LBMF1608T100K_SS.pdf'
        lbmf['dimension_reference'] = {'document': 'Taiyo Yuden LBMF1608T100K spec sheet, p1',
                                       'notes': 'Nominal 1.6 x 0.8 x 0.8 mm; each dimension +/- 0.2 mm. End termination length 0.45 +/- 0.15 mm.'}

    researched_metadata = {
        "electronic_buzzer_surface_mount_hydz_hyg9605b": {
            "manufacturer": "HYDZ",
            "part_number_manufacturer": "HYG-9605B 5V",
            "datasheet_url": "https://datasheet.lcsc.com/datasheet/pdf/7a99017a170c12c7fe13794ea56ac312.pdf?productCode=C7544819",
            "dimension_reference": {"document": "Xinghua Huayu HYG-9605B 5V approval specification v1.1, p2", "notes": "9.6 +/- 0.3 x 9.6 +/- 0.3 x 5.0 +/- 0.5 mm body. Opposing contacts are marked + and -; the drawing does not number them or specify PCB lands."},
        },
        "electronic_switch_tactile_surface_mount_switronic_it_1109s": {
            "manufacturer": "Switronic",
            "part_number_manufacturer": "IT-1109S",
            "datasheet_url": "https://cdn.promelec.ru/upload/items/2022/08/10/IT-1102W--IT1109_.pdf",
            "dimension_reference": {"document": "Switronic IT-1102W through IT-1109S datasheet, IT-1109S drawing", "notes": "4.5 x 4.5 mm body; 3.8 mm overall stem height. Four terminals; 1 and 2 are joined, as are 3 and 4."},
        },
    }
    for current, metadata in researched_metadata.items():
        if current in extras_dict:
            extras_dict[current].update(metadata)

    hydz = extras_dict.get('electronic_buzzer_surface_mount_hydz_hyg9605b')
    if hydz is not None:
        hydz['dimensions_mm'] = {'length': 9.6, 'width': 9.6, 'height': 5.0}
        # The previous drawing put both contacts on one edge and the source
        # labels polarity, not pin numbers. Do not emit unsupported geometry.
        hydz.pop('pins', None)
        hydz.pop('package_drawing', None)

    for current in (
        "electronic_potentiometer_trimmer_through_hole_10_kilo_ohm_bourns_tc33x_2_103e",
        "electronic_potentiometer_trimmer_through_hole_1_mega_ohm_bourns_tc33x_2_105e",
    ):
        part = extras_dict.get(current)
        if part is not None:
            # Preserve the established OOMP IDs for project compatibility,
            # while correcting the shared family metadata: TC33X-2 is
            # surface-mount, not through-hole.
            part["mounting"] = "surface_mount"
            part["form_factor"] = "tc33x_2"
            part["taxonomy_form_factor"] = "surface_mount_tc33x_2"
            # The old illustrative drawing put all three terminals on one
            # edge; the manufacturer's pin 2 is opposite pins 1 and 3.
            part.pop("package_drawing", None)
            part["dimension_reference"] = {
                "document": "Bourns TC33 datasheet, TC33X-2 outline and land pattern",
                "notes": "3 mm top-adjust trimmer, 3.8 x 3.6 mm body/land-pattern envelope, three J-lead terminals; shared for all resistance values.",
            }
            part["datasheet_url"] = "https://www.bourns.com/docs/Product-Datasheets/TC33.pdf"

    # The SOD-323 switching diode is backed by the manufacturer package
    # drawing rather than only by its taxonomy dimensions.
    diode_1n4148ws = extras_dict.get("electronic_diode_switching_sod_323_onsemi_1n4148ws")
    if diode_1n4148ws is not None:
        diode_1n4148ws["dimension_reference"] = {
            "document": "onsemi 1N4148WS datasheet and SOD-323FL package drawing",
            "notes": "1.70 x 1.25 mm nominal body; pin 1 cathode and pin 2 anode.",
        }
        diode_1n4148ws["datasheet_url"] = "https://www.onsemi.com/download/data-sheet/pdf/1n4148ws-d.pdf"

    # Switches: body, actuator and real terminal count are more informative
    # than the former blank rectangle, even where the exact fitted suffix is
    # intentionally still unresolved.
    switches = {
        "electronic_switch_tactile_surface_mount_pts810": (6.0, 6.0, 4),
        "electronic_switch_tactile_surface_mount_omron_b3fs_100xp": (8.0, 8.0, 4),
        "electronic_switch_tactile_surface_mount_switronic_it_1109s": (6.0, 6.0, 4),
        "electronic_switch_tactile_surface_mount_alps_alpine_skrpace010": (4.2, 3.2, 4),
    }
    for current, (length, width, count) in switches.items():
        if current not in extras_dict:
            continue
        drawing = _button(length, width, count)
        _set(extras_dict[current], dimensions={"length": length, "width": width}, pins=[str(i) for i in range(1, count + 1)], drawing=drawing)

    # Stable IDs include historical package, maker and pole-count guesses.
    # Soldered and SparkFun reference circuits establish connectivity only.
    for current, label in {
        'electronic_switch_navigation_surface_mount_7_5_mm': 'Five-way navigation switch 7.5 mm',
        'electronic_switch_navigation_surface_mount_9_9_mm': 'Five-way navigation switch 9.9 mm',
        'electronic_switch_roller_encoder_through_hole_roller_encoder_switch': 'Roller encoder with push switch',
        'electronic_connector_audio_jack_surface_mount_right_angle_trrs_3_5_mm_audio_jack_3_5_mm_trrs':
            '3.5 mm TRRS jack, surface mount, right angle',
        'electronic_switch_slide_surface_mount_dpdt_ck_dshp03ts_s': 'DSHP03TS-S three independent SPST switches',
        'electronic_ic_sensor_hall_effect_sot_23_5_silicon_labs_si7211_b_00_iv': 'Si7211-B-00-IV analog Hall sensor',
        'electronic_ic_sensor_hall_effect_sot_23_silicon_labs_si7201_b_06_iv': 'Si7201-B-06-IV digital Hall sensor',
        'electronic_sensor_light_proximity_ch_6_liteon_ltr_507als_01': 'LTR-507ALS-01 ambient light and proximity sensor',
    }.items():
        if current in extras_dict:
            part = extras_dict[current]
            part['name_readable_override'] = label
            for field in ('dimensions_mm', 'ic_dimensions_mm', 'package_drawing', 'pins'):
                part.pop(field, None)

    # Printed labels must not promote historical guesses from the ID to specifications.
    for current, override in {
        'electronic_switch_navigation_surface_mount_7_5_mm': dict(details=['Five-way | 7.5 mm']),
        'electronic_switch_navigation_surface_mount_9_9_mm': dict(details=['Five-way | 9.9 mm']),
        'electronic_switch_slide_surface_mount_dpdt_ck_dshp03ts_s': dict(primary='DSHP03TS-S', details=['3 independent SPST']),
        'electronic_ic_sensor_hall_effect_sot_23_5_silicon_labs_si7211_b_00_iv':
            dict(package='', primary='Si7211-B-00-IV', details=['Analog Hall sensor']),
        'electronic_ic_sensor_hall_effect_sot_23_silicon_labs_si7201_b_06_iv':
            dict(package='', primary='Si7201-B-06-IV', details=['Digital Hall sensor']),
        'electronic_sensor_light_proximity_ch_6_liteon_ltr_507als_01':
            dict(package='', primary='LTR-507ALS-01', details=['Light and proximity']),
        'electronic_connector_audio_jack_surface_mount_right_angle_trrs_3_5_mm_audio_jack_3_5_mm_trrs':
            dict(primary='3.5 mm TRRS', details=['SMD | Right angle']),
    }.items():
        if current in extras_dict:
            extras_dict[current]['label_drawer_overrides'] = override

    current = 'electronic_switch_tactile_through_hole_gt_tc026x_hxxx_lx'
    if current in extras_dict:
        part = extras_dict[current]
        part['manufacturer'] = 'G-Switch Electronic (HongKong) Co., Ltd.'
        # Preserve the published through_hole ID and label codes only.
        part['mounting_type'] = 'surface_mount'
        part['label_drawer_overrides'] = dict(package='SMD', primary='GT-TC026X', details=['Tactile switch', 'Check actuator suffix'])
        part['name_readable_override'] = 'G-Switch GT-TC026X-HXXX-LX surface-mount tactile switch'
        part['dimensions_mm'] = {'length': 3.35, 'width': 3.35}
        part['dimension_reference'] = {'document': 'G-Switch GT-TC026X-HXXX-LX drawing, rev X1, 2019-05-29',
                                       'notes': 'Surface-mount series; body 3.35 +/-0.1 mm square; height depends on suffix.'}
        part['pins'] = {f'pin_{n}': {'number': str(n), 'name': 'contact_A' if n in (1, 2) else 'contact_B', 'type': 'passive'} for n in (1, 2, 3, 4)}
        part['file_copy'] = [{'file_source': f'parts_source/{current}/g_switch_gt_tc026x_drawing.pdf', 'file_destination': 'datasheet.pdf'}]
        part.pop('package_drawing', None)

    current = 'electronic_switch_tactile_surface_mount_alps_alpine_skr_k'
    if current in extras_dict:
        part = extras_dict[current]
        # SKR_K is a footprint-family label, not an identified ordering code.
        # A known project using the footprint specifies a different manufacturer.
        part['datasheet_url'] = 'https://tech.alpsalpine.com/cms.media/product_catalog_ta_02_skrk_en_150c125452.pdf'
        part['file_copy'] = [{'file_source': f'parts_source/{current}/skrk_series.pdf', 'file_destination': 'datasheet.pdf'}]
        for field in ('dimensions_mm', 'dimension_reference', 'pins', 'package_drawing'):
            part.pop(field, None)

    current = 'electronic_sensor_pir_3_pin_am312'
    if current in extras_dict:
        # Reference module only. No numbered connector or mechanical interchangeability implied.
        extras_dict[current]['datasheet_url'] = 'https://cdn-shop.adafruit.com/product-files/4871/4871_C15784.pdf'
        extras_dict[current]['file_copy'] = [{'file_source': f'parts_source/{current}/hc_sr312_reference.pdf',
                                             'file_destination': 'hc_sr312_reference.pdf'}]

    current = 'electronic_switch_tactile_surface_mount_ck_pts636'
    if current in extras_dict:
        part = extras_dict[current]
        part['manufacturer'] = 'C&K'
        part['dimensions_mm'] = {'length': 6.0, 'width': 3.5}
        part['datasheet_url'] = 'https://www.datasheetarchive.com/datasheet/PTS636%20SK25F%20SMTR%20LFS/C%26K?term=PTS636&version=1'
        part['file_copy'] = [{'file_source': f'parts_source/{current}/ck_pts636_catalog.pdf', 'file_destination': 'datasheet.pdf'}]
        part['dimension_reference'] = {'document': 'C&K PTS636 series catalogue, 7 Oct 2020, pp1-5', 'notes': 'Series body 6.0 x 3.5 mm; lead style, ground terminals and height depend on full ordering code.'}
        part.pop('pins', None)
        part.pop('package_drawing', None)

    current = 'electronic_switch_tactile_surface_mount_alps_alpine_skrpace010'
    if current in extras_dict:
        part = extras_dict[current]
        part['manufacturer'] = 'Alps Alpine'
        part['part_number_manufacturer'] = 'SKRPACE010'
        part['datasheet_url'] = 'https://tech.alpsalpine.com/cms.media/product_catalog_ta_02_skrp_en_2cd80f610b.pdf'
        part['file_copy'] = [{'file_source': f'parts_source/{current}/datasheet.pdf', 'file_destination': 'datasheet.pdf'}]
        part['dimensions_mm'] = {'length': 4.2, 'width': 3.2, 'height': 2.5}
        part['dimension_reference'] = {
            'document': 'Alps Alpine SKRP catalogue, update 2510, pp1-2',
            'notes': 'Nominal body dimensions and recommended lands; obtain the formal assembly drawing for tolerances.',
        }
        part['pins'] = {
            f'pin_{number}': {'number': str(number), 'name': 'contact_A' if number in (1, 2) else 'contact_B', 'type': 'passive'}
            for number in (1, 2, 3, 4)
        }
        # The generic four-pad illustration is not an assembly drawing.
        part.pop('package_drawing', None)

    current = 'electronic_switch_tactile_surface_mount_switronic_it_1109s'
    if current in extras_dict:
        part = extras_dict[current]
        part['dimensions_mm'] = {'length': 4.5, 'width': 4.5, 'height': 3.8}
        part['pins'] = {
            f'pin_{number}': {'number': str(number), 'name': 'contact_A' if number in (1, 2) else 'contact_B', 'type': 'passive'}
            for number in (1, 2, 3, 4)
        }
        part['file_copy'] = [{'file_source': f'parts_source/{current}/datasheet.pdf', 'file_destination': 'datasheet.pdf'}]
        # The generic 6 mm tactile preview described a different family.
        part.pop('package_drawing', None)

    # Use installed KiCad masters where an exact device symbol exists.  The
    # OOMP renderer remains the deterministic fallback for previews, while
    # library generation and native KiCad views can use these real symbols.
    kicad_symbols = {
        # D package, pins 1-8 as in the two explicit timer records above.
        "electronic_ic_timer_555_timer_soic_8_texas_instruments_ne555dr": "Timer:NE555D",
        "electronic_ic_timer_555_timer_soic_8_texas_instruments_tlc555cd": "Timer:TLC555xD",
        "electronic_sensor_accelerometer_lga_14_analog_devices_adxl343": "Sensor_Motion:ADXL343",
        "electronic_battery_coin_cell_6_8_mm_maxell_ml414h": "Device:Battery_Cell",
        "electronic_fuse_0805_resettable_6_volt_0_5_amp_1_amp": "Device:Polyfuse",
        "electronic_fuse_1210_resettable_6_volt_2_amp_4_amp": "Device:Polyfuse",
        "electronic_diode_tvs_array_sot_143_nxp_prtr5v0u2x": "Power_Protection:PRTR5V0U2X",
        "electronic_connector_micro_sd_push_push_micro_sd_external_pin": "Connector:Micro_SD_Card_Det2",
        "electronic_connector_micro_sd_friction_fit_micro_sd_friction_fit": "Connector:Micro_SD_Card_Det2",
        "electronic_ic_amplifier_thermocouple_amplifier_msop_8_texas_instruments_ad8495armz": "Sensor_Temperature:AD8495",
        "electronic_ic_microcontroller_wifi_bluetooth_8_mb_flash_esp32_wroom_32e_espressif_esp32_wroom_32e_n8": "RF_Module:ESP32-WROOM-32E",
    }
    for current, symbol in kicad_symbols.items():
        part = extras_dict.get(current)
        if part is not None:
            part.setdefault("kicad", {})["symbol"] = symbol

    adxl343 = extras_dict.get("electronic_sensor_accelerometer_lga_14_analog_devices_adxl343")
    if adxl343 is not None:
        adxl343.setdefault("kicad", {}).update({
            "machine_solder": "Package_LGA:LGA-14_3x5mm_P0.8mm_LayoutBorder1x6y",
            "hand_solder": "Package_LGA:LGA-14_3x5mm_P0.8mm_LayoutBorder1x6y",
        })

    # Connectors are intentionally top-view oriented so their contact pattern
    # is visible in the main part image.
    connectors = {
        "electronic_connector_header_1_27_mm_pitch_surface_mount_10_pin_socket_header_female_5x2_1_27_mm_smd": (7.0, 5.5, 10),
        "electronic_connector_micro_sd_push_push_micro_sd_external_pin": (15.0, 11.0, 10),
        "electronic_connector_micro_sd_friction_fit_micro_sd_friction_fit": (15.0, 11.0, 10),
        "electronic_connector_jst_1_25_mm_pitch_surface_mount_6_pin_locking_jst_smd_1_25_mm_6_locking": (9.5, 4.5, 6),
        "electronic_connector_terminal_block_3_5_mm_pitch_through_hole_3_pin_screw_terminal_1x03_p3_5_mm": (11.0, 8.0, 3),
        "electronic_connector_gnss_header_2_mm_pitch_surface_mount_20_pin_plug_in_conn_02x10_gnss_plug_in_header": (20.0, 5.0, 20),
        "electronic_connector_rf_cable_assembly_ipx_to_sma_ipx_connector_with_sma": (30.0, 5.0, 2),
    }
    for current, (length, width, count) in connectors.items():
        if current not in extras_dict:
            continue
        if current.endswith("header_female_5x2_1_27_mm_smd"):
            pins = []
            for row, y in enumerate((-1.1, 1.1)):
                for column in range(5):
                    pins.append([str(row * 5 + column + 1), "bottom", -2.54 + column * 1.27, y, .7, .7])
            drawing = {"overall": [length, width], "body": [6.6, 4.4], "pins": pins, "pin_one": [-2.54, -1.1]}
        elif current.startswith("electronic_connector_micro_sd"):
            pins = [[str(index + 1), "bottom", -4.5 + index * 1.0, -width / 2 + .35, .55, .7] for index in range(count)]
            drawing = {"overall": [length, width], "body": [length - 1.0, width - 1.0], "pins": pins, "boxes": [[0, 0.7, length * .72, width * .36]], "pin_one": [-4.5, -width / 2 + .35]}
        elif current.startswith("electronic_connector_terminal_block"):
            pins = [[str(index + 1), "bottom", -3.5 + index * 3.5, -width / 2 + .45, 1.2, .8] for index in range(count)]
            drawing = {"overall": [length, width], "body": [length - .6, width - .6], "pins": pins, "circles": [[-3.5 + index * 3.5, 0, 1.0] for index in range(count)]}
        elif current.startswith("electronic_connector_rf_cable"):
            drawing = {"overall": [length, width], "body": [length * .45, width], "pins": [["1", "left", -length / 2 + .5, 0, 1.0, 1.0], ["2", "right", length / 2 - .5, 0, 1.0, 1.0]], "circles": [[length * .28, 0, width * .48]]}
        else:
            drawing = {"overall": [length, width], "body": [length - .5, width - .5], "pins": [[str(index + 1), "bottom", -length / 2 + 1.0 + index * (length - 2.0) / max(count - 1, 1), -width / 2 + .35, .6, .7] for index in range(count)]}
        if current.startswith("electronic_connector_micro_sd"):
            # Eight card contacts plus the two socket-switch contacts, matching
            # KiCad's Micro_SD_Card_Det2 symbol.
            pin_names = ["DAT2", "DAT3/CD", "CMD", "VDD", "CLK", "VSS", "DAT0", "DAT1", "CARD_DETECT", "CD_COMMON"]
        else:
            pin_names = [str(i) for i in range(1, count + 1)]
        _set(extras_dict[current], dimensions={"length": length, "width": width}, pins=pin_names, drawing=drawing)

    current = 'electronic_connector_header_1_27_mm_pitch_surface_mount_10_pin_socket_header_female_5x2_1_27_mm_smd'
    if current in extras_dict:
        # Its legacy ID does not establish a manufacturer, order code, body,
        # land pattern, or numbering. C2932670 describes a different 1x3
        # through-hole socket and cannot serve as evidence for this part.
        for field in ('dimensions_mm', 'header_dimensions_mm', 'dimension_reference', 'pins', 'package_drawing'):
            extras_dict[current].pop(field, None)
