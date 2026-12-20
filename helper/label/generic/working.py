from helper.label.common import preview_example
from helper.label.layout import token
from helper.label.common import Label


def action(part):
    row = Label(part)
    row.details = [
        row.join(*(token(row.t[i]) for i in range(4, 9) if row.t[i])),
        row.join(
            row.get("frequency"), row.get("voltage", "rated_voltage", "supply_voltage")
        ),
        row.package_detail,
    ]
    return row.finish()
