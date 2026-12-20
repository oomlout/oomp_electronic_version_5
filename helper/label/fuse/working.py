from helper.label.common import preview_example
from helper.label.layout import token
from helper.label.common import Label


def action(part):
    row = Label(part)
    row.hero = row.get("current_rating") or row.mpn or token(row.t[3])
    row.details = [
        row.join(token(row.t[4]).upper(), row.rated("Rated", "voltage_rating")),
        row.package_detail,
    ]
    return row.finish()
