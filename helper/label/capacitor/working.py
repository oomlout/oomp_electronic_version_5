from helper.label.common import preview_example
from helper.label.layout import quantity
from helper.label.common import Label


def action(part):
    row = Label(part)
    row.hero = quantity(row.get("capacitance") or row.val("_farad"))
    row.details = [
        row.join(
            row.get("rated_voltage", "voltage") or row.val("_volt"),
            row.get("dielectric"),
            row.get("tolerance"),
        ),
        row.package_detail,
    ]
    if row.e.get("polarized") is True:
        row.details.insert(1, "POLARIZED")
    return row.finish()
