from helper.label.common import preview_example
import re
from helper.label.layout import token
from helper.label.common import Label


def action(part):
    row = Label(part)
    row.hero = row.val("_pin", "_pin_dual_row") or row.mpn or token(row.t[3]).upper()
    if not row.val("_pin", "_pin_dual_row") and part.get("pins"):
        row.hero = f"{len(part['pins'])} pin"
    row.package = token(row.t[3]).upper()
    row.details = [
        row.join(" x ".join(token(v) for v in row.t[4].split("_x_")),
                 token(row.t[5]), token(row.t[7])),
        row.rated("Rated", "current_rating"),
    ]
    row.mpn = re.split("(?i)(?=\\d+(?:\\.\\d+)?\\s*mm pitch|Straight IDC)", row.mpn)[
        0
    ].strip()
    return row.finish()
