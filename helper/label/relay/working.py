from helper.label.common import preview_example
from helper.label.layout import token
from helper.label.common import Label


def action(part):
    row = Label(part)
    row.hero = (
        row.get("coil_voltage") + " COIL"
        if row.get("coil_voltage")
        else row.val("_volt_coil") or row.mpn
    )
    row.details = [
        token(row.t[5]).upper() or row.get("contact_form"),
        row.rated("Contacts", "contact_rating"),
    ]
    return row.finish()
