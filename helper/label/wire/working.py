from helper.label.common import preview_example
from helper.label.layout import token
from helper.label.common import Label


def action(part):
    row = Label(part)
    row.hero = token(row.t[7]) or token(row.t[4])
    row.details = [row.join(token(row.t[5]), token(row.t[6])), token(row.t[8])]
    return row.finish()
