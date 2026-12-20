from helper.label.common import preview_example
from helper.label.layout import token
from helper.label.common import Label


def action(part):
    row = Label(part)
    row.hero = token(row.t[4])
    row.details = [token(row.t[3]).upper(), token(row.t[5])]
    return row.finish()
