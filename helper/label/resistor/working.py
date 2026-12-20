from helper.label.common import preview_example
from helper.label.layout import quantity
from helper.label.layout import token
from helper.label.common import Label


def action(part):
    row = Label(part)
    row.hero = quantity(row.get("resistance") or row.val("_ohm"))
    row.details = [
        row.join(
            row.get("tolerance"), row.rating(row.get("power_per_element", "power"))
        ),
        row.package_detail,
    ]
    if row.kind == "resistor_array":
        row.details.insert(
            0,
            row.join(
                (
                    f"{row.e['elements']} resistors"
                    if row.e.get("elements")
                    else token(row.t[3])
                ),
                row.val("_pin"),
            ),
        )
    if row.kind == "potentiometer":
        row.details.insert(0, token(row.t[3]).upper())
    if row.kind == "ntc_thermistor":
        row.details.insert(0, row.val("_a", "_amp", "_milliamp"))
    return row.finish()
