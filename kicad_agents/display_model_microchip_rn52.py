"""Microchip RN52 DS70005120A p. 3. No fixed lettering verified."""
PART = "electronic_module_bluetooth_class_2_audio_microchip_rn52_i_rm"
PACKAGE = "microchip_rn52"
PAGE = 3
BOUNDS = [26., 13.5, 2.7]
MATERIALS = {
    "coating": ("plastic", [.019, .111, .061], .4),
    "termination": ("metal", [.69, .68, .64], .33),
    "gold": ("metal", [.89, .56, .17], .27),
}


def solids():
    # Align the long axis with the catalogue length.
    for role, shape in _upright():
        yield role, shape.rotate((0, 0, 0), (0, 0, 1), -90)


def _upright():
    from kicad_agents.ranked_reference_models import box, cylinder
    board = box(13.5, 26, .78, z=.02)
    shield = box(12, 20.7, 1.90, y=-1.95, z=.80, r=.21)
    yield "termination", shield.edges(">Z").fillet(.17).val()
    for i in range(6):
        yield "gold", box(.79, 1, .02, -3.5+i*1.4, 7.7, 0, .32).val()
    # Castellations along three edges. The feed trace is an illustration.
    for side in (-1, 1):
        for i in range(17):
            x, y = side*6.75, 8.2-i*1.2
            land = box(.59, .76, .8, x-side*.295, y)
            board = board.cut(land)
            yield "gold", land.cut(cylinder(.24, 1, x, y, -.1)).val()
    for x in (-5.9, -4.2, -3., -1.8, -.6, .6, 1.8, 3., 4.2, 5.9):
        land = box(.76, .56, .8, x, -12.72)
        board = board.cut(land)
        yield "gold", land.cut(cylinder(.24, 1, x, -13, -.1)).val()
    yield "coating", board.val()
    for i in range(12):
        x = -5.8+i*1.05
        yield "gold", box(.095, 2.95, .02, x, 11., .8).val()
        if i < 11:
            yield "gold", box(.955, .095, .02, x+.525, 12.4275 if i%2==0 else 9.5725, .8).val()
    yield "gold", box(.095, 1.125, .02, -5.8, 8.9625, .8).val()
