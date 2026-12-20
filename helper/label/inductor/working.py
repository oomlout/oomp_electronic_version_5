from helper.label.common import preview_example
from helper.label.layout import quantity
from helper.label.common import Label


def action(part):
    row = Label(part)
    row.hero = quantity(
        row.get("inductance", "impedance_at_100_mhz") or row.val("_henry", "_ohm")
    )
    row.details = [
        row.join(
            (
                "@ 100 MHz"
                if row.kind == "ferrite_bead" and row.e.get("impedance_at_100_mhz")
                else ""
            ),
            row.get("maximum_rated_current", "max_dc_current")
            or row.val("_milliamp", "_amp"),
            row.get("inductance_tolerance", "impedance_tolerance"),
        ),
        row.rated("DCR", "maximum_dc_resistance", "max_dc_resistance"),
    ]
    return row.finish()
