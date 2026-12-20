from helper.label.common import preview_example
from helper.label.layout import token
from helper.label.common import Label


def action(part):
    row = Label(part)
    row.hero = token(row.t[3]).upper()
    row.details = [
        row.join(
            row.get("circuit"),
            f"{row.e['positions']} pos" if row.e.get("positions") else "",
        ),
        row.join(row.get("current_rating"), row.get("voltage_rating")),
        row.package_detail,
    ]
    return row.finish()
