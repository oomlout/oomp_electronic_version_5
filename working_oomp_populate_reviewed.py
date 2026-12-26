"""Reviewed additions for exact catalogue entries, after supplier enrichment."""
import json
from pathlib import Path

CONFIG = Path(__file__).resolve().parent / "config"
CH340C = "electronic_ic_converter_usb_to_serial_converter_sop_16_wch_ch340c"
LIS3DH = "electronic_sensor_accelerometer_lga_16_st_lis3dhtr"

HEADER_COUNTS = {
    f"electronic_connector_header_2_54_mm_pitch_through_hole_{count}_pin": count
    for count in range(1, 41)
}
LED_IDS = {
    f"electronic_led_{size}{colour}{lens}"
    for size in ("0201", "0402", "0603", "0805", "1206", "3_mm", "5_mm", "10_mm")
    for colour in ("", "_red", "_green", "_blue", "_yellow", "_white")
    for lens in ("", "_clear", "_tint")
}


def passive_pins(names):
    return {
        f"pin_{number}": {"number": str(number), "name": name, "type": "passive"}
        for number, name in enumerate(names, 1)
    }


def frc_documentation(part):
    """Use the series drawing for construction and the exact listing for ratings."""
    mpn = part["part_number_manufacturer"]
    code = part["part_number_lcsc"]
    return {
        "electrical_note": (
            f"Ratings apply to {mpn} from [LCSC {code}](https://www.lcsc.com/product-detail/{code}.html). "
            "Check alternate parts separately."
        ),
        "datasheet_label": "FRC series datasheet",
        "datasheet_url": "https://datasheet.lcsc.com/lcsc/2111020930_FOJAN-FRC0603F3603TS_C2907029.pdf",
        "datasheet_note": (
            "FOJAN FRC general thick-film chip resistors, FJ-JS-3001 V2.0, part numbering and case dimensions. "
            "The family sheet is hosted under a different resistance (C2907029). "
            f"Use the listing for {mpn} ({code}) for this value and rating. See the "
            "[series review](../../kicad_agents/component_records/DISPLAY_RENDER_FOJAN_EVIDENCE.md)."
        ),
    }


def jst_header_documentation(part, family, page):
    from working_oomp_populate_connector_jst_cable_data import FAMILIES

    pitch, series, *_ = FAMILIES[family.lower()]
    mpn = part["part_number_manufacturer"]
    entry = "side entry" if mpn.startswith("S") else "top entry"
    mount = "surface mount" if mpn.endswith("-TB") else "through hole"
    url = f"https://www.jst-mfg.com/product/pdf/eng/e{family}.pdf"
    return {
        "product_url": f"https://www.jst-mfg.com/product/index.php?lang=2&series={series}",
        "datasheet_url": url,
        "datasheet_note": (
            f"JST {family} header table, page {page}. {mpn} has {len(part['pins'])} contacts "
            f"at {pitch:g} mm pitch, {entry}, {mount}. The product link is the manufacturer’s "
            "series page. Confirm plating and packing suffixes before ordering."
        ),
        "dimension_reference": dict(part["dimension_reference"], datasheet_url=url, pages=[page]),
    }


def apply_reviews(parts):
    reviews = json.loads((CONFIG / "component_reviews.json").read_bytes())
    for key, part in parts.items():
        if key in HEADER_COUNTS:
            count = HEADER_COUNTS[key]
            part["pins"] = passive_pins(f"Pin_{n}" for n in range(1, count + 1))
            part["pin_note"] = "The rectangular pad marks pin 1 at the KiCad footprint origin."
            if count > 1:
                part["pin_note"] += " Viewed from above before rotation, the numbers increase down the row at 2.54 mm pitch."
        elif key in LED_IDS:
            part["pins"] = passive_pins(["K", "A"])
            if "_mm" in key:
                part["pin_note"] = (
                    "Viewed from above before rotation, rectangular pad 1 is the cathode (K). "
                    "Round pad 2 is the anode (A), 2.54 mm to the right. "
                    "Check the selected LED manufacturer's polarity marking before assembly."
                )
            else:
                part["pin_note"] = (
                    "Viewed from above before footprint rotation, pad 1 on the left is the cathode (K) "
                    "and pad 2 on the right is the anode (A). Check the selected LED manufacturer's "
                    "polarity marking before assembly."
                )
        if key == LIS3DH and not part.get("part_number_manufacturer"):
            part.update(manufacturer="STMicroelectronics", part_number_manufacturer="LIS3DHTR",
                        manufacturers=[{"manufacturer": "STMicroelectronics", "part_number": "LIS3DHTR"}],
                        product_url="https://www.st.com/en/mems-and-sensors/lis3dh.html")
        review = reviews.get(key)
        if not review or any(part.get(field) != expected for field, expected in review["match"].items()):
            continue
        if any(part.get(field) and part[field] != review["fields"].get(field, part[field])
               for field in ("manufacturer", "part_number_manufacturer")):
            continue
        if "owner" in review and not part.get("oomp_datasheet_common_with"):
            part["oomp_datasheet_common_with"] = review["owner"]
        if "selection" in review and part.get("jlcpcb_selection"):
            part["jlcpcb_selection"].update(review["selection"])
        part.update(review.get("fields", {}))
        if review.get("series") == "FOJAN FRC":
            part.update(frc_documentation(part))
        if review.get("series") in ("JST SH", "JST PH", "JST XH"):
            part.update(jst_header_documentation(part, review["series"].split()[1], review["page"]))
        if key == CH340C:
            # WCH version 3B pp. 3–4. The library symbol leaves pin 8 unused.
            names = "GND TXD RXD V3 UD+ UD- NC OUT# CTS# DSR# RI# DCD# DTR# RTS# R232 VCC"
            types = ("power_in output input power_out bidirectional bidirectional no_connect "
                     "output input input input input output output input power_in")
            part["pins"] = {
                f"pin_{i}": {"number": str(i), "name": name, "type": kind}
                for i, (name, kind) in enumerate(zip(names.split(), types.split(), strict=True), 1)
            }
            part["pin_note"] = (
                "WCH version 3B, pages 3–4, identifies pin 7 as NC and pin 8 as OUT# "
                "(optional second DTR# on some batches). The KiCad symbol marks both NC. "
                "Leave unused outputs open. Verify the batch and symbol before using pin 8."
            )
