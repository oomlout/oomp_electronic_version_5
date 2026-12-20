from helper.dimension.preview import preview_example
from helper.dimension.primitives import (
    _get_package_pin_count,
)
from helper.dimension.drawing import (
    copy,
    opsvg,
)


def action(thing, width=22, height=10, pos=None):
    thing.setdefault("svg_components", [])
    return _add_crystal_outline(thing, width, height, pos)


def _add_crystal_outline(thing, width=24, height=14, pos=None):
    if pos is None:
        pos = [0, 0, 0]
    opsvg.se(
        thing,
        shape="rounded_rectangle",
        style="component.body",
        size=[width - 4, height - 4, 0],
        r=1.5,
        pos=copy.deepcopy(pos),
    )
    if _get_package_pin_count(thing) == 2:
        # Ceramic 2-pad crystals (3215/5032) have contacts on the two short
        # ends.  The former four-corner fallback was an oscillator drawing,
        # not a crystal drawing, and was especially misleading for 2-pin
        # parts without a populate override.
        pad_positions = [
            [-width / 2 + 2, 0],
            [width / 2 - 2, 0],
        ]
        pad_numbers = ["1", "2"]
        pad_size = [4, max(2.2, height * 0.62), 0]
    else:
        pad_positions = [
            [-width / 2 + 2, -height / 2 + 2],
            [-width / 2 + 2, height / 2 - 2],
            [width / 2 - 2, -height / 2 + 2],
            [width / 2 - 2, height / 2 - 2],
        ]
        pad_numbers = ["1", "4", "2", "3"]
        pad_size = [4, 3, 0]
    thing["diagram_pin_positions"] = []
    for pad_index in range(len(pad_positions)):
        pad_position = pad_positions[pad_index]
        pad_pos = copy.deepcopy(pos)
        pad_pos[0] += pad_position[0]
        pad_pos[1] += pad_position[1]
        opsvg.se(
            thing,
            shape="rect",
            style="component.pad",
            css_class="pad",
            size=pad_size,
            pos=pad_pos,
        )
        thing["diagram_pin_positions"].append(
            {
                "number": pad_numbers[pad_index],
                "side": "corner",
                "pos": copy.deepcopy(pad_pos),
                "size": copy.deepcopy(pad_size),
            }
        )
    crystal_pin_one_pos = copy.deepcopy(pos)
    crystal_pin_one_pos[0] += pad_positions[0][0]
    crystal_pin_one_pos[1] += pad_positions[0][1]
    thing["diagram_orientation_anchor"] = {
        "pos": crystal_pin_one_pos,
        "identifiers": ["1"],
    }
    return width, height
