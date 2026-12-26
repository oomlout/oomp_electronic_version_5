"""Read one additive catalogue definition per folder. Only data fields are accepted."""
import math
import os
import re
import tempfile
from pathlib import Path

import yaml

from component_taxonomy import validate_ic_taxonomy
from oomp_populate_helper import build_oomp_id


ROOT = Path(__file__).resolve().parent
SOURCE = Path("config/zcode_part_details")
KICAD_STEP_URL = re.compile(
    r"https://gitlab\.com/kicad/libraries/kicad-packages3D/-/raw/"
    r"(?:\d+\.\d+\.\d+|[0-9a-f]{40})/([A-Za-z0-9_.+-]+\.3dshapes/[A-Za-z0-9_.+-]+\.step)"
)
TAXONOMY = {f"taxonomy_{level}" for level in range(1, 16)}
TEXT_FIELDS = {
    "name_readable_override", "part_number_manufacturer", "part_number_lcsc",
    "part_number_jlcpcb", "part_number_digikey", "part_number_mouser",
    "part_number_farnell", "part_number_sparkfun", "part_number_generic",
    "datasheet_url", "product_url", "datasheet_note", "procurement_notes", "diagram_evidence", "manufacturer",
}


REVIEWED_INTAKE_ORDERS = {
    "electronic_ic_converter_analog_to_digital_converter_wqfn_16_texas_instruments_ads7128irter":
        ("ADS7128IRTER", None, "Texas Instruments"),
    "electronic_diode_tvs_array_sot_886_nexperia_prtr5v0u2f_115":
        ("PRTR5V0U2F,115", "C478118", "Nexperia"),
}


def check_reviewed_intake(key, part):
    """Keep exact-order custom masters aligned with the additive definition."""
    if key not in REVIEWED_INTAKE_ORDERS:
        return
    from kicad_agents import cad_custom
    from working_oomp_populate_kicad_reviewed import reviewed_masters

    order, code, maker = REVIEWED_INTAKE_ORDERS[key]
    cad = part["kicad"]
    row = reviewed_masters()[key]
    if (part.get("part_number_manufacturer") != order or part.get("part_number_lcsc") != code
            or part.get("part_number_jlcpcb") != code or part.get("manufacturer", maker) != maker
            or cad["symbol"] != "OOMP_Custom:" + key or cad["machine_solder"] != cad["symbol"]
            or cad["hand_solder"] or cad.get("allow_project_fallback") is not False
            or any(cad[k] != row[k] for k in cad_custom.KINDS)
            or part.get("kicad_pin_remap") or part.get("kicad_step")
            or part["drawing_handoff"].get("assembly") != row["description"]):
        raise ValueError(f"{key}: check exact order, reviewed selections and assembly conditions")
    symbol = cad_custom.recipe(key)["symbol"]
    pins = part["pins"]
    expected = symbol["left"] + symbol["right"]
    if len(pins) != len(expected):
        raise ValueError(f"{key}: check contact count")
    for number, label, role in expected:
        pin = pins.get(f"pin_{number}", {})
        name = pin.get("name", "").replace("I/O", "IO").replace("/", "_")
        kind = pin.get("type")
        if name != label or {"gnd": "power_in", "signal": "passive"}.get(kind, kind) != role:
            raise ValueError(f"{key}: check pin {number} against reviewed symbol")
    part["kicad_assembly_note"] = row["description"]


def read_definition(path):
    with path.open(encoding="utf-8-sig") as stream:
        part = yaml.safe_load(stream)
    if not isinstance(part, dict):
        raise ValueError("working.yaml must be a mapping")
    allowed = TAXONOMY | TEXT_FIELDS | {"dimensions_mm", "electrical", "pins", "kicad", "kicad_step", "drawing_handoff", "package_marking", "kicad_pin_remap", "kicad_land_pattern", "helpers"}
    if "helpers" in part:
        from helper._framework.discovery import registry
        overrides = part["helpers"]
        if not isinstance(overrides, dict) or overrides.keys() - {"label", "dimension"}:
            raise ValueError("helpers must map label or dimension to a local helper ID")
        for category in overrides:
            registry().select(category, part)
    for field, value in part.items():
        if field not in allowed:
            raise ValueError(f"unsupported part field {field!r}")
        if field in TAXONOMY and not (isinstance(value, str) and re.fullmatch(r"[a-z0-9_]+", value)):
            raise ValueError(f"{field} needs a quoted, lowercase taxonomy token")
        if field in TEXT_FIELDS and not isinstance(value, str):
            raise ValueError(f"{field} must be text")
    part.setdefault("taxonomy_1", "electronic")
    if part["taxonomy_1"] != "electronic" or not part.get("taxonomy_2"):
        raise ValueError("supply an electronics family in taxonomy_2")
    validate_ic_taxonomy(part)
    if build_oomp_id(part) != path.parent.name:
        raise ValueError("folder must match the canonical ID derived from taxonomy")
    electrical = part.get("electrical", {})
    if not isinstance(electrical, dict) or any(
        not isinstance(key, str) or not re.fullmatch(r"[a-z][a-z0-9_]*", key)
        or type(value) not in (str, bool, int, float)
        or (isinstance(value, float) and not math.isfinite(value))
        for key, value in electrical.items()
    ):
        raise ValueError("electrical must map property names to scalar ratings or flags")
    dimensions = part.get("dimensions_mm", {})
    if not isinstance(dimensions, dict) or any(
        not isinstance(key, str) or type(value) not in (int, float) or not math.isfinite(value) or value <= 0
        for key, value in dimensions.items()
    ):
        raise ValueError("dimensions_mm must map measurement names to positive millimetres")
    handoff = part.get("drawing_handoff")
    if not isinstance(handoff, dict) or not handoff or not all(
        isinstance(k, str) and isinstance(v, str) and v.strip() for k, v in handoff.items()
    ):
        raise ValueError("drawing_handoff must contain named, non-empty evidence notes")
    pins = part.get("pins", {})
    if not isinstance(pins, dict):
        raise ValueError("pins must be a mapping")
    for key, pin in pins.items():
        if not isinstance(pin, dict) or not pin.get("name") or not str(pin.get("number", "")) or key != f"pin_{pin['number']}":
            raise ValueError(f"invalid numbered pin {key!r}")
    selections = part.get("kicad", {})
    remap = part.get("kicad_pin_remap")
    if remap is not None:
        if (not isinstance(remap, dict) or set(remap) != {"numbers", "evidence"}
                or not isinstance(remap["evidence"], str) or not remap["evidence"].strip()
                or not isinstance(remap["numbers"], dict) or not remap["numbers"]
                or any(not isinstance(k, str) or not isinstance(v, str) or not k or not v
                       for k, v in remap["numbers"].items())
                or set(remap["numbers"]) != set(remap["numbers"].values())
                or set(remap["numbers"].values()) != {str(p["number"]) for p in pins.values()}):
            raise ValueError("kicad_pin_remap requires evidence and a complete pin-number permutation")
    if not isinstance(selections, dict) or any(
        k not in {"symbol", "machine_solder", "hand_solder"}
        or not isinstance(v, str) or (v and not re.fullmatch(r"[^:/\\]+:[^:/\\]+", v))
        for k, v in selections.items()
    ):
        raise ValueError("use KiCad library IDs for symbol, machine_solder or hand_solder")
    if "kicad_land_pattern" in part:
        kemet = (part["kicad_land_pattern"] == "kemet_c1006_x5r_1210_ge_22uf"
                 and part.get("part_number_manufacturer") == "C1210C107M9PACTU"
                 and selections.get("machine_solder") == "Capacitor_SMD:C_1210_3225Metric"
                 and selections.get("hand_solder", "") in (
                     "", "Capacitor_SMD:C_1210_3225Metric_Pad1.33x2.70mm_HandSolder"))
        kemet_0603 = (part["kicad_land_pattern"] == "kemet_c1006_x5r_0603_density_b"
                      and part.get("part_number_manufacturer") in {"C0603C394K9PACTU", "C0603C684K9PACTU"}
                      and selections.get("machine_solder") == "Capacitor_SMD:C_0603_1608Metric")
        kemet_0603 = kemet_0603 or (part["kicad_land_pattern"] == "kemet_c1003_c0g_0603_density_b"
                      and part.get("part_number_manufacturer") == "C0603C111J5GACTU"
                      and selections.get("machine_solder") == "Capacitor_SMD:C_0603_1608Metric")
        diodes = ((part["kicad_land_pattern"], part.get("part_number_manufacturer")) in {
                    ("diodes_ds36196_sot23", "DMG2305UX-7"),
                    ("diodes_ds35415_sot23", "DMG2307L-7"),
                    ("diodes_ds31735_sot23", "DMG3415U-7"),
                  }
                  and selections.get("machine_solder") == "Package_TO_SOT_SMD:SOT-23")
        worldsemi = (part["kicad_land_pattern"] == "worldsemi_ws2812b_mini_v6"
                     and path.parent.name == "electronic_led_3535_rgb_ws2812b_worldsemi_ws2812b_mini_v6"
                     and part.get("part_number_manufacturer") == "WS2812B-Mini-V6"
                     and selections.get("machine_solder") == "LED_SMD:LED_WS2812B-Mini_PLCC4_3.5x3.5mm"
                     and not selections.get("hand_solder"))
        ec15 = (part["kicad_land_pattern"] == "opsco_sk6805_ec15"
                and path.parent.name == "electronic_led_1515_rgb_sk6805_opsco_sk6805_ec15"
                and part.get("part_number_manufacturer") == "SK6805-EC15"
                and selections.get("symbol") == "LED:SK6805"
                and selections.get("machine_solder") == "LED_SMD:LED_SK6805_PLCC4_2.4x2.7mm_P1.3mm"
                and not selections.get("hand_solder") and not part.get("kicad_step")
                and (remap or {}).get("numbers") == {"1": "3", "2": "4", "3": "1", "4": "2"}
                and [pins[f"pin_{i}"]["name"] for i in range(1, 5)] == ["DIN", "VDD", "DOUT", "GND"])
        if not (kemet or kemet_0603 or diodes or worldsemi or ec15):
            raise ValueError("unsupported or inconsistent manufacturer land pattern")
        if ec15:
            part["kicad_symbol_metadata"] = {
                "Datasheet": "https://github.com/oomlout/oomp_electronic_version_5/blob/main/parts/"
                             + path.parent.name + "/data/datasheet.pdf",
                "Description": "OPSCO SK6805-EC15 RGB LED with integrated controller, 1.5 x 1.5 mm",
            }
    # These masters supply pin geometry only. Never publish their device-specific
    # datasheet and description as procurement information for the intake part.
    template_orders = {
        "Regulator_Linear:TPS76333": {"MIC5225-1.8YM5-TR", "MIC5225-3.3YM5-TR", "MIC5225-5.0YM5-TR", "AP2127K-1.8TRG1"},
        "LED:APA102": {"APA102C"},
        "4xxx:4050": {"74HC4050D,653", "74HC4050PW,118"},
        "Memory_EEPROM:24LC32": {"CAT24C32WI-GT3"},
        "Memory_Flash:AT25SF081-SSHD-X": {"GD25Q16CTIG", "GD25Q16CSIGR", "GD25Q16CEIGR", "GD25Q64CSIGR"},
        "Sensor_Audio:SPH0641LU4H-1": {"SPH0641LM4H-1"},
        "74xx:74HC245": {"74AHCT245PW,118", "74AHCT245BQ,115", "SN74AHCT245DBR"},
        "74xx:74AHCT125": {"74VHCT125PW,118"},
        "Regulator_Linear:SPX3819M5-L-3-3": {"RT9193-33GB"},
        "Timer_RTC:DS3231M": {"DS3231SN#T&R"},
        "Memory_Flash:W25Q32JVSS": {"W25Q32FVSSIG"},
        "Amplifier_Operational:MCP6001-OT": {"MCP6021T-E/OT"},
        "4xxx:4066": {"74LVC4066D,112"},
        "74xGxx:74AHC1G04": {"74HC1G04GW,125"},
        "74xGxx:74AHC1G125": {"74HCT1G125GV-Q100H"},
        "Regulator_Switching:AP3012": {"FAN5331SX"},
        "Power_Protection:SP0505BAHT": {"SMF05CT1G"},
    }
    if part.get("part_number_manufacturer") in template_orders.get(selections.get("symbol"), ()):
        part["kicad_symbol_metadata"] = {
            "Datasheet": "https://github.com/oomlout/oomp_electronic_version_5/blob/main/parts/"
                         + path.parent.name + "/data/datasheet.pdf",
            "Description": part.get("name_readable_override") or part["part_number_manufacturer"],
        }
    if part.get("part_number_manufacturer") == "SK6805-EC15" and selections.get("machine_solder") and (
            part.get("kicad_land_pattern") != "opsco_sk6805_ec15"):
        raise ValueError("SK6805-EC15 requires its reviewed land pattern")
    # Only explicitly verified masters may be selected for a YAML part.
    part["kicad"] = dict.fromkeys(("symbol", "machine_solder", "hand_solder"), "")
    part["kicad"].update(selections, allow_project_fallback=False)
    check_reviewed_intake(path.parent.name, part)
    if part.get('diagram_evidence'):
        array = (part['taxonomy_2'] == 'resistor_array' and part.get('taxonomy_3') == '4_x_0603_convex'
                 and part.get('manufacturer') == 'YAGEO'
                 and str(part.get('part_number_manufacturer', '')).startswith('YC164-')
                 and selections.get('symbol') == 'Device:R_Pack04'
                 and selections.get('machine_solder') == 'Resistor_SMD:R_Array_Convex_4x0603'
                 and set(pins) == {f'pin_{n}' for n in range(1, 9)}
                 and all(pin.get('type') == 'passive' for pin in pins.values())
                 and dimensions.get('length') == 3.2 and dimensions.get('width') == 1.6)
        mlcc = (part['taxonomy_2'] == 'capacitor' and
                (part.get('taxonomy_3'), selections.get('machine_solder')) in {
                    ('1210', 'Capacitor_SMD:C_1210_3225Metric'),
                    ('0805', 'Capacitor_SMD:C_0805_2012Metric'),
                    ('0603', 'Capacitor_SMD:C_0603_1608Metric'),
                    ('0402', 'Capacitor_SMD:C_0402_1005Metric')}
                and selections.get('symbol') in {'Device:C', 'Device:C_Small'}
                and electrical.get('polarized') is False and set(pins) == {'pin_1', 'pin_2'}
                and all(pin.get('type') == 'passive' for pin in pins.values()))
        chip_resistor = (part['taxonomy_2'] == 'resistor' and
                         (part.get('taxonomy_3'), selections.get('machine_solder')) in {
                             ('1206', 'Resistor_SMD:R_1206_3216Metric'),
                             ('0805', 'Resistor_SMD:R_0805_2012Metric'),
                             ('0603', 'Resistor_SMD:R_0603_1608Metric'),
                             ('0402', 'Resistor_SMD:R_0402_1005Metric')}
                         and selections.get('symbol') in {'Device:R', 'Device:R_Small'}
                         and set(pins) == {'pin_1', 'pin_2'}
                         and all(pin.get('type') == 'passive' for pin in pins.values()))
        ncp1117 = (part.get('part_number_manufacturer') == 'NCP1117ST50T3G'
                   and part.get('manufacturer') == 'onsemi'
                   and part.get('taxonomy_2') == 'ic' and part.get('taxonomy_5') == 'sot_223_3'
                   and selections.get('symbol') == 'Regulator_Linear:NCP1117-5.0_SOT223'
                   and selections.get('machine_solder') == 'Package_TO_SOT_SMD:SOT-223-3_TabPin2'
                   and {k: v.get('name') for k, v in pins.items()} == {
                       'pin_1': 'GND', 'pin_2': 'OUT', 'pin_3': 'IN'}
                   and all(dimensions.get(k) == v for k, v in {
                       'length': 6.5, 'width': 3.5, 'overall_width_across_leads': 7.0,
                       'lead_pitch': 2.3, 'maximum_height': 1.8}.items()))
        mcp73831 = (part.get('part_number_manufacturer') == 'MCP73831T-2ACI/OT'
                    and part.get('manufacturer') == 'Microchip Technology'
                    and part.get('taxonomy_2') == 'ic' and part.get('taxonomy_5') == 'sot_23_5'
                    and selections.get('symbol') == 'Battery_Management:MCP73831-2-OT'
                    and selections.get('machine_solder') == 'Package_TO_SOT_SMD:SOT-23-5'
                    and {k: v.get('name') for k, v in pins.items()} == {
                        'pin_1': 'STAT', 'pin_2': 'VSS', 'pin_3': 'VBAT', 'pin_4': 'VDD', 'pin_5': 'PROG'}
                    and all(dimensions.get(k) == v for k, v in {
                        'length': 2.9, 'width': 1.6, 'overall_width_across_leads': 2.8,
                        'lead_pitch': .95, 'maximum_height': 1.45}.items()))
        diodes_sot23 = (part.get('part_number_manufacturer') in {'DMG2305UX-7', 'DMG2307L-7', 'DMG3415U-7'}
                        and part.get('manufacturer') == 'Diodes Incorporated'
                        and part.get('taxonomy_2') == 'transistor' and part.get('taxonomy_3') == 'sot_23'
                        and selections.get('symbol') == 'Transistor_FET:Q_PMOS_GSD'
                        and selections.get('machine_solder') == 'Package_TO_SOT_SMD:SOT-23'
                        and {k: v.get('name') for k, v in pins.items()} == {'pin_1': 'G', 'pin_2': 'S', 'pin_3': 'D'}
                        and all(dimensions.get(k) == v for k, v in {
                            'length': 2.9, 'width': 1.3, 'overall_width_across_leads': 2.4,
                            'lead_pitch': .915}.items()))
        mic5225 = (part.get('part_number_manufacturer') in {'MIC5225-1.8YM5-TR', 'MIC5225-3.3YM5-TR', 'MIC5225-5.0YM5-TR'}
                   and part.get('manufacturer') == 'Microchip Technology'
                   and part.get('taxonomy_2') == 'ic' and part.get('taxonomy_5') == 'sot_23_5'
                   and selections.get('symbol') == 'Regulator_Linear:TPS76333'
                   and selections.get('machine_solder') == 'Package_TO_SOT_SMD:SOT-23-5'
                   and {k: v.get('name') for k, v in pins.items()} == {
                       'pin_1': 'IN', 'pin_2': 'GND', 'pin_3': 'EN', 'pin_4': 'NC', 'pin_5': 'OUT'}
                   and all(dimensions.get(k) == v for k, v in {
                       'length': 2.9, 'width': 1.6, 'overall_width_across_leads': 2.8,
                       'lead_pitch': .95, 'maximum_height': 1.45}.items()))
        outlined = ncp1117 or mcp73831 or mic5225 or diodes_sot23
        if (not (array or mlcc or chip_resistor or outlined) or not selections.get('symbol') or not selections.get('machine_solder')
                or (not outlined and not all(k in dimensions for k in ('length', 'width', 'height')))):
            raise ValueError('diagram_evidence requires a supported package with verified pins, dimensions, symbol and footprint')
        if ncp1117:
            # onsemi NCP1117/D p. 17, case 318H: nominal body, span, pitch,
            # lead and tab widths. The tab is electrically pin 2 (pp. 1–2).
            part['package_drawing'] = {
                'overall': [6.5, 7.0], 'body': [6.5, 3.5],
                'pins': [['1', 'bottom', -2.3, -2.625, .74, 1.75],
                         ['2', 'bottom', 0, -2.625, .74, 1.75],
                         ['3', 'bottom', 2.3, -2.625, .74, 1.75],
                         ['2', 'top', 0, 2.625, 3.0, 1.75]],
            }
        if mcp73831 or mic5225:
            # Microchip DS20001984H pp. 22–23: basic body, span and pitch.
            # Micrel M9999-072908-A p. 9 uses the same envelope, pitch and numbering.
            # Draw mid-range lead widths (.25–.50 or .20–.51 mm).
            lead = .375 if mic5225 else .355
            part['package_drawing'] = {
                'overall': [2.9, 2.8], 'body': [2.9, 1.6],
                'pins': [['1', 'bottom', -.95, -1.1, lead, .6],
                         ['2', 'bottom', 0, -1.1, lead, .6],
                         ['3', 'bottom', .95, -1.1, lead, .6],
                         ['4', 'top', .95, 1.1, lead, .6],
                         ['5', 'top', -.95, 1.1, lead, .6]],
            }
        if diodes_sot23:
            # Diodes datasheets: nominal body, span, pitch and 0.40 mm lead width.
            # Onsemi SOT-23-3 case 318 establishes the package numbering orientation.
            part['package_drawing'] = {
                'overall': [2.9, 2.4], 'body': [2.9, 1.3],
                'pins': [['1', 'bottom', -.915, -.925, .4, .55],
                         ['2', 'bottom', .915, -.925, .4, .55],
                         ['3', 'top', 0, .925, .4, .55]],
            }
    if "kicad_step" in part:
        step = part["kicad_step"]
        if (not isinstance(step, dict) or set(step) != {"url", "sha256"}
                or not KICAD_STEP_URL.fullmatch(str(step["url"]))
                or not re.fullmatch(r"[0-9a-f]{64}", str(step["sha256"]))
                or not selections.get("machine_solder")):
            raise ValueError("kicad_step requires a versioned official STEP URL, SHA-256 and machine_solder footprint")
    if "package_marking" in part:
        marking = part["package_marking"]
        common = {"text", "evidence_note", "template_part_id"}
        valid_fields = (common | {"datasheet_page"}, common | {"datasheet_page", "evidence_pdf"}, common | {"photo_url"})
        unmarked_mlcc = (isinstance(marking, dict) and marking.get("text") == ""
                         and part["taxonomy_2"] == "capacitor" and part.get("taxonomy_3") in {"0402", "0603", "0805", "1210"})
        unmarked_resistor = (isinstance(marking, dict) and marking.get("text") == ""
                             and part["taxonomy_2"] == "resistor" and part.get("taxonomy_3") == "0402"
                             and "datasheet_page" in marking)
        unmarked = unmarked_mlcc or unmarked_resistor
        if (not isinstance(marking, dict) or set(marking) - {"underline", "underline_character"} not in valid_fields
                or not isinstance(marking["text"], str)
                or (not unmarked and not re.fullmatch(r"[A-Za-z0-9 .+-]{1,20}", marking["text"]))
                or ("datasheet_page" in marking and (type(marking["datasheet_page"]) is not int or marking["datasheet_page"] < 1))
                or ("evidence_pdf" in marking and (not isinstance(marking["evidence_pdf"], str)
                    or not re.fullmatch(r"[A-Za-z0-9_-]+\.pdf", marking["evidence_pdf"])))
                or ("photo_url" in marking and (not isinstance(marking["photo_url"], str)
                    or not re.fullmatch(r"https://[^\s]+", marking["photo_url"])))
                or not isinstance(marking["evidence_note"], str) or not marking["evidence_note"].strip()
                or not isinstance(marking["template_part_id"], str)
                or not re.fullmatch(r"electronic_[a-z0-9_]+", marking["template_part_id"])):
            raise ValueError("package_marking needs text, evidence_note, template_part_id and either a positive datasheet_page or HTTPS photo_url")
        if unmarked and ("underline" in marking or "underline_character" in marking):
            raise ValueError("An unmarked illustration cannot have underlined characters")
        if "underline" in marking and type(marking["underline"]) is not bool:
            raise ValueError("package_marking underline must be a boolean")
        if "underline_character" in marking:
            index = marking["underline_character"]
            if type(index) is not int or not 0 <= index < len(marking["text"]) or marking.get("underline"):
                raise ValueError("underline_character needs one valid zero-based index without a full underline")
        if not selections.get("machine_solder"):
            raise ValueError("package_marking requires a verified footprint")
        if "evidence_pdf" in marking:
            evidence_pdf = path.with_name(marking["evidence_pdf"])
            if (not evidence_pdf.is_file() or evidence_pdf.resolve().parent != path.parent.resolve()
                    or evidence_pdf.read_bytes()[:5] != b"%PDF-"):
                raise ValueError("package_marking evidence_pdf must be a local PDF beside the definition")
    pdf = path.with_name("datsheet.pdf")
    if pdf.is_file():
        with pdf.open("rb") as stream:
            if stream.read(5) != b"%PDF-":
                raise ValueError("datsheet.pdf is not a PDF")
    part["zcode_part_source"] = (SOURCE / path.parent.name / path.name).as_posix()
    return part


def load_definitions(legacy_options, exact_id=None, root=None):
    root = ROOT if root is None else Path(root)
    source = root / SOURCE
    if exact_id is not None:
        if not re.fullmatch(r"[a-z0-9_]+", exact_id):
            raise ValueError("invalid exact part ID")
        path = source / exact_id / "working.yaml"
        paths = [path] if path.is_file() else []
    else:
        paths = sorted(source.glob("*/working.yaml"))
    if not paths:
        return []
    legacy_ids = {build_oomp_id(dict(option)) for option in legacy_options}
    definitions = []
    for path in paths:
        try:
            part = read_definition(path)
            part_id = path.parent.name
            if part_id in legacy_ids:
                raise ValueError("already defined in the catalogue population")
            for tree in ("parts", "parts_source"):
                directory = root / tree / part_id
                if directory.exists():
                    output = directory / "working.yaml"
                    existing = yaml.safe_load(output.read_bytes()) if output.is_file() else None
                    if not isinstance(existing, dict) or existing.get("zcode_part_source") != part["zcode_part_source"]:
                        raise ValueError(f"existing {tree}/{part_id} belongs to another source")
            definitions.append(part)
        except (ValueError, yaml.YAMLError) as error:
            raise ValueError(f"{path}: {error}") from error
    return definitions


def add_definition(text, root=None):
    """Publish a complete new definition where the next population run discovers it."""
    from working_oomp_populate import legacy_options

    root = ROOT if root is None else Path(root)
    part = yaml.safe_load(text)
    if not isinstance(part, dict):
        raise ValueError("working.yaml must be a mapping")
    part.setdefault("taxonomy_1", "electronic")
    part_id = build_oomp_id(part)
    if not re.fullmatch(r"[a-z0-9_]+", part_id):
        raise ValueError("invalid taxonomy for a canonical part ID")
    source = root / SOURCE
    source.mkdir(parents=True, exist_ok=True)
    folder = source / part_id
    if any(path.exists() for path in (root / "parts" / part_id, root / "parts_source" / part_id)):
        raise FileExistsError(f"Catalogue folder already exists for {part_id}")
    if folder.exists():
        if folder.is_symlink() or not folder.is_dir() or any(
            child.is_symlink() or not ((child.name == "research" and child.is_dir())
                                       or (child.name == "datsheet.pdf" and child.is_file()))
            for child in folder.iterdir()
        ):
            raise FileExistsError(f"Catalogue folder already exists for {part_id}")
    if any(build_oomp_id(option) == part_id for option in legacy_options()):
        raise ValueError(f"{part_id} is already defined in the catalogue population")
    # Stage one level below the scanner's */working.yaml glob. A concurrent
    # build sees either no definition or the entire validated folder.
    with tempfile.TemporaryDirectory(dir=source) as staging:
        pending = Path(staging) / part_id
        pending.mkdir()
        definition = pending / "working.yaml"
        definition.write_text(text, encoding="utf-8")
        if (folder / 'datsheet.pdf').is_file():
            (pending / 'datsheet.pdf').write_bytes((folder / 'datsheet.pdf').read_bytes())
        read_definition(definition)
        if folder.exists():
            # A research folder and verified datasheet may be prepared before the definition.
            # Linking publishes the validated file atomically and never overwrites.
            if folder.is_symlink() or any(
                child.is_symlink() or not ((child.name == "research" and child.is_dir())
                                           or (child.name == "datsheet.pdf" and child.is_file()))
                for child in folder.iterdir()
            ):
                raise FileExistsError(f"Catalogue folder already exists for {part_id}")
            os.link(definition, folder / "working.yaml")
        else:
            pending.rename(folder)
    return folder / "working.yaml"


if __name__ == "__main__":
    import argparse
    import sys

    parser = argparse.ArgumentParser(description="Add one new part from YAML on standard input.")
    parser.add_argument("command", choices=["add"])
    parser.parse_args()
    try:
        print(add_definition(sys.stdin.buffer.read().decode("utf-8-sig")))
    except (ValueError, OSError, yaml.YAMLError) as error:
        parser.exit(1, f"{error}\n")
