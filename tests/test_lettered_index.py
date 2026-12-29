"""Index pads on packages with alphabetic terminal IDs."""
import pytest
from kicad_agents import cad_custom as cad


def mark(pad, x, other="B"):
    return cad.pin_one_dot({"pad": pad, "layer": "F.Fab", "dot": [x, -1., .24]},
                           1, (-2., -2., 2., 2.), [("A", 1., -2.), (other, 0., -2.)], [])


def test_lettered_index():
    mark("A", 1.)


@pytest.mark.parametrize("pad,x,other", [
    ("B", 0., "B"), ("A", 0., "B"), ("A", .5, "B"),
    ("A", 1., "1"), ("A", 1., "A1"), ("A", 1., "A"),
])
def test_reject_wrong_or_ambiguous_index(pad, x, other):
    with pytest.raises(ValueError):
        mark(pad, x, other)
