"""Reviewed order, marking evidence, dimensions and source model for R2016-40.000-10-F-1010-TR-NS1."""
from kicad_agents.display_crystal_seam import reviewed

PART = "electronic_crystal_2016_surface_mount_4_pin_40_mhz_10_pf_40_ohm_esr_raltron_r2016_40_000_10_f_1010_tr_ns1"


def prepare(recipes):
    return reviewed(recipes, PART, "83819025b73ca1618e2eab89baa571fcf5d86ca8a44e3c2ba1eb173ec4099139")
