"""ASV family STEP. Fixed rows per LCSC C1988904."""
from kicad_agents.display_model_abracon_asv_16 import BOUNDS, MATERIALS, PAGE, solids

PART = "electronic_oscillator_7050_surface_mount_4_pin_24_576_mhz_3_3_volt_hcmos_abracon_asv_24_576mhz_ej_t"
PACKAGE = "abracon_asv_24576"
MARKING = dict(policy="verified_literal", text="24.576\nASV", physical_aspect=True,
               maximum_width_mm=3.68, maximum_height_mm=2.08)
INK = ("plastic", [.81, .79, .76], .4)
