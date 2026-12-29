"""Review the SAM-M8Q metal, stencil and courtyard without changing any library."""
from collections import Counter
from math import isclose
from kicad_agents.kicad_library_agent import Masters, sx
from kicad_agents.ranked_intake import load_jobs, ROOT


def pair(item, name):
    return tuple(map(float, sx.child(item, name)[1:3]))


def compare(footprint, board):
    pads = sx.children(footprint, "pad")
    lands = {int(p[1]): p for p in pads if p[1]}
    paste = [p for p in pads if not p[1]]
    if len(pads) != 100 or len(paste) != 80 or set(lands) != set(range(1, 21)):
        raise ValueError("Expected 20 lands and 80 paste windows")
    actual = {int(p[0]): (p[4]["x"], p[4]["y"]) for p in board["pads"]}
    windows = Counter()
    for p in paste:
        if list(sx.child(p, "layers")[1:]) != ["F.Paste"]:
            raise ValueError("Unexpected extra copper")
        windows[pair(p, "at"), pair(p, "size")] += 1
    for n, p in lands.items():
        side, index = divmod(n-1, 5)
        v = round(1.9*(index-2), 3)
        def centre(r):
            return ((-r, v), (v, r), (r, -v), (-v, -r))[side]
        def orient(long, short):
            return (short, long) if side % 2 else (long, short)
        if (pair(p, "at") != centre(6.6) or pair(p, "size") != orient(1.8, 1.5)
                or actual[n] != centre(7.125) or "F.Cu" not in sx.child(p, "layers")
                or "F.Paste" in sx.child(p, "layers")):
            raise ValueError(f"Recheck orientation and land {n}")
        x, y = centre(6.6)
        dx, dy = orient(.5, .425)
        for i in (-1, 1):
            for j in (-1, 1):
                windows[(round(x+i*dx, 4), round(y+j*dy, 4)), orient(.72, .58)] -= 1
    if any(windows.values()):
        raise ValueError("Check paste window positions")
    lines = [line for line in sx.children(footprint, "fp_line") if sx.value(line, "layer") == "F.CrtYd"]
    corners = {(x, y) for x in (-8., 8.) for y in (-8., 8.)}
    if len(lines) != 4 or {pair(line, "start") for line in lines} != corners:
        raise ValueError("Review the installed courtyard again")
    # Proposed review clearance, independent of the installed library.
    limit = max(15.9/2, 6.6 + .9) + .50
    if not isclose(limit, 8.45):
        raise ValueError("Review mechanical envelope")
    return limit


if __name__ == "__main__":
    doc = sx.parse(Masters().footprint_path("RF_GPS:ublox_SAM-M8Q").read_text(encoding="utf8"))
    (_, board), = load_jobs(ROOT / "queue/601_1100")[853][2]
    print(f"20 lands, 80 paste windows. Proposed courtyard ±{compare(doc, board):.2f} mm. Symbol only.")
