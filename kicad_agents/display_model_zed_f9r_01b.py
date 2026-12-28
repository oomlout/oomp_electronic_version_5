"""ZED-F9R-01B. Shared 54+48 ZED LGA, pin 1 lower left."""
from kicad_agents.display_model_zed_f9p_02b import BOUNDS, INK, MATERIALS, solids

PART = "electronic_module_gnss_rtk_u_blox_zed_f9r_01b"
PACKAGE = "zed_f9r_01b"
PAGE = 2
MARKING = dict(policy="illustrative_literal", text="ZED-F9R-01B",
               maximum_width_mm=9.05, maximum_height_mm=1.12, physical_aspect=True,
               offset_x_mm=-3.15, offset_y_mm=1.65)
