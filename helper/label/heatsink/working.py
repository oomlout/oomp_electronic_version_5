from helper.label.common import preview_example
from helper.label.layout import token
from helper.label.common import Label


def action(part):
    row = Label(part)
    row.hero = row.mpn or token(row.t[3])
    row.details = ["Dimensions mm"]
    return row.finish()
