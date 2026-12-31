"""Regression checks for manufacturer SOT-23 ranges and unscaled STEP footprints."""
from pathlib import Path
import runpy
import sys
from types import SimpleNamespace

import pytest


@pytest.fixture
def check(monkeypatch):
    # Isolate the geometry helper from catalogue files and the current batch.
    root = Path(__file__).resolve().parents[1]
    monkeypatch.setitem(sys.modules, "check_scenes", SimpleNamespace(ROOT=root, catalogue_record=None))
    return runpy.run_path(str(root / "queue/301_600/step_recipe.py"))["check_sot23_bounds"]


# Vishay 71196, drawing 5479 Rev K. STEP height is reduced to 1.12 mm.
LIMITS = dict(overall_width_across_leads_min=2.10, overall_width_across_leads_max=2.64,
              body_length_min=2.80, body_length_max=3.04,
              minimum_height=.89, maximum_height=1.12, height=1.12)
NATIVE = (2.5, 3.0)
DRAWN = (*NATIVE, 1.12)


def test_sot23_valid_envelope(check):
    check(LIMITS, NATIVE, DRAWN)
    check(dict(overall_width_across_leads_max=2.50, body_length_max=3.00,
               maximum_height=1.20, height=1.20), NATIVE, (*NATIVE, 1.20))


@pytest.mark.parametrize("field, bad", [
    ("body_length_min", 3.01), ("body_length_max", 2.99),
    ("overall_width_across_leads_min", 2.51), ("overall_width_across_leads_max", 2.49),
    ("minimum_height", 1.13), ("maximum_height", 1.11), ("height", 1.00),
    ("body_length_min", 0.0), ("body_length_max", float("inf")),
])
def test_sot23_limits_enforced(check, field, bad):
    with pytest.raises(ValueError):
        check({**LIMITS, field: bad}, NATIVE, DRAWN)


@pytest.mark.parametrize("field", ["body_length_min", "overall_width_across_leads_min"])
def test_sot23_no_inferred_minima(check, field):
    dims = LIMITS.copy()
    dims.pop(field)
    with pytest.raises(ValueError):
        check(dims, NATIVE, DRAWN)


def test_sot23_rescaling_still_forbidden_in_plane(check):
    with pytest.raises(ValueError):
        check(LIMITS, NATIVE, (2.45, 3., 1.12))
