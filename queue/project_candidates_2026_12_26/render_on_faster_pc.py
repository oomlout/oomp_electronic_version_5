"""Run the fixed six specialist parts through the external catalogue worker."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from kicad_agents.render_missing import main

PARTS = (
    'electronic_ic_power_management_buck_converter_adjustable_v_dfn3020_13_diodes_incorporated_ap63357dv_7',
    'electronic_ic_power_management_battery_fuel_gauge_wlcsp_9_onsemi_lc709203fxe_01mh',
    'electronic_ic_sensor_infrared_thermal_array_smd_14_panasonic_amg8833',
    'electronic_ic_sensor_air_quality_lga_9_sciosense_ens160_bglm',
    'electronic_ic_sensor_barometric_pressure_lcc_8_bosch_sensortec_bmp085',
    'electronic_sensor_microphone_digital_i2s_bottom_port_lga_6_invensense_ics_43434',
)


if __name__ == '__main__':
    raise SystemExit(main(PARTS))
