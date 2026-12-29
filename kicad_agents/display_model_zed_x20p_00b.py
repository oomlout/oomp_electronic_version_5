"""ZED-X20P mechanical figure 5 matches the ZED outline and land array."""
from kicad_agents.display_model_zed_f9p_02b import BOUNDS, MATERIALS, INK, solids

PART = "electronic_module_gnss_rtk_u_blox_zed_x20p_00b"
PACKAGE = "zed_x20p_00b"
PAGE = 27
MARKING = dict(policy="verified_literal", text="ZED-X20P-00B",
               maximum_width_mm=11.45, maximum_height_mm=1.20,
               physical_aspect=True, offset_x_mm=-2.)
