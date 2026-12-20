from helper.label.common import preview_example
from helper.label.layout import token
from helper.label.common import Label


def action(part):
    row = Label(part)
    row.hero = row.get("frequency") or row.val("_mhz", "_khz", "_hz") or row.mpn
    row.details = [
        row.join(
            row.rated("CL", "load_capacitance") or row.val("_pf"), row.val("_ohm_esr")
        ),
        row.join(row.val("_pin"), token(row.t[4])),
        row.package_detail,
    ]
    return row.finish()
