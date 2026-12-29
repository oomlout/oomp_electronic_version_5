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


def test_vacant_index_only_for_explicit_empty_grid_corner():
    pads = [("A2", -1.75, -2.25), ("B1", -2.25, -1.75), ("B2", -1.75, -1.75)]
    def check(contacts, pad="vacant_A1", x=-2.25):
        cad.pin_one_dot({"pad": pad, "layer": "F.Fab", "dot": [x, -2.25, .22]},
                        1, (-2.6, -2.75, 2.6, 2.75), contacts, [])

    check(pads)
    assert len(pads) == 3
    for invalid in (pads[:-1], pads + [("A1", -2.25, -2.25)],
                    pads[:-1] + [("B2", 0, 0)]):
        with pytest.raises(ValueError):
            check(invalid)
    with pytest.raises(ValueError):
        check(pads, pad="A1")
    with pytest.raises(ValueError):
        check(pads, x=-1.75)
