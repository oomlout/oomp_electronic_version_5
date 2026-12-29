"""8 MHz B2 order, frequency and family text from C83312 product image."""
from kicad_agents.display_model_abracon_abm3b import MATERIALS, solids

PART = "electronic_crystal_5032_surface_mount_4_pin_8_mhz_18_pf_200_ohm_esr_abracon_abm3b_8_000mhz_b2_t"
PACKAGE = "abm3b"
BOUNDS = [5., 3.2, 1.1]
PAGE = 2
MARKING = dict(policy="verified_literal", text="8.000\nABM3B",
               maximum_width_mm=2.9, maximum_height_mm=1.50)
