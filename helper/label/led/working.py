from helper.label.common import preview_example
from helper.label.layout import token
from helper.label.common import Label


def action(part):
    row = Label(part)
    row.hero = (
        (row.get("led_color") or token(row.t[4])).split("(", 1)[0].strip().upper()
    )
    row.details = [
        row.join(
            token(row.t[5]),
            row.rated("Vf", "forward_voltage"),
            row.rated("If", "forward_current"),
        ),
        row.rating(row.get("luminous_intensity")),
        row.package_detail,
    ]
    return row.finish()
