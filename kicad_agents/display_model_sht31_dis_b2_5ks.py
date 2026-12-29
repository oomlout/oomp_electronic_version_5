"""Sensirion SHT31-DIS. Shared SHT3x-DIS geometry and fixed text from Fig. 13."""
from kicad_agents.display_model_sht30_dis_b2_5ks import BOUNDS, INK, MATERIALS, solids

PART = "electronic_ic_sensor_humidity_temperature_dfn_8_sensirion_sht31_dis_b2_5ks"
PACKAGE = "sht31_dis_b2_5ks"
PAGE = 16
MARKING = dict(policy="verified_literal", text="SHT31\nDI", physical_aspect=True,
               maximum_width_mm=1.45, maximum_height_mm=.72,
               text_regions_mm=[["SHT31", .105, .933, 1.44, .252], ["DI", -.595, -.94, .49, .25]])
