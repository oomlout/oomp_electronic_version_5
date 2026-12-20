from helper.label.common import preview_example
from helper.label.layout import token
from helper.label.common import Label


def action(part):
    row = Label(part)
    row.hero = row.val("_pixel") or row.mpn or token(row.t[3]).upper()
    row.details = [
        row.join(token(row.t[4]), token(row.t[6]).upper(), token(row.t[7]).upper()),
        row.rated("Logic", "logic_supply_range", "logic_supply_typical"),
    ]
    return row.finish()
