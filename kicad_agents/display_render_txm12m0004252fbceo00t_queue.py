"""Reviewed order, marking evidence, dimensions and source model for TXM12M0004252FBCEO00T."""
from kicad_agents.display_crystal_seam import reviewed

PART = "electronic_crystal_2520_surface_mount_4_pin_12_mhz_12_pf_120_ohm_esr_yajingxin_txm12m0004252fbceo00t"


def prepare(recipes):
    return reviewed(recipes, PART, "de4d1de4b26de2ebbb5b40b415a0d77f6f8f6d5db03d31535d854c9d87d32ff2")
