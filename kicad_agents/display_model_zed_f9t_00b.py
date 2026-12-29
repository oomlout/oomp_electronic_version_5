"""ZED-F9T-00B. ZED 54+48 land array, readable label with pin 1 at lower left."""
from kicad_agents.display_model_zed_f9p_02b import BOUNDS, INK, MATERIALS, solids

PART = "electronic_module_gnss_timing_u_blox_zed_f9t_00b"
PACKAGE = "zed_f9t_00b"
PAGE = 17
MARKING = dict(policy="verified_literal", text="ZED-F9T-00B", physical_aspect=True,
               maximum_width_mm=9.05, maximum_height_mm=1.12,
               offset_x_mm=-3.15, offset_y_mm=1.65)
