# KiCad assets: electronic_sensor_imu_lga_24_st_lsm9ds1tr



## Review

- ST LSM9DS1 DocID025715 Rev 3 pp1,11,69-70, cached tmp/terra_cad/sheets/st_lsm9ds1.pdf (https://www.st.com/resource/en/datasheet/lsm9ds1.pdf), identifies LSM9DS1TR as the tape-and-reel 24-lead LGA and specifies pins 5 and 6 as SPI data outputs or I2C address-select inputs, and pins 14-18 as reserved connected to GND. The official Sensor_Motion:LSM9DS1 symbol represents pins 5 and 6 as outputs, which misrepresents their I2C use in ERC; verify a symbol with suitable electrical types and preserve the reserved-ground requirement. The installed Package_LGA:LGA-24L_3x3.5mm_P0.43mm has the matching package layout and numbered pads, but the datasheet refers to separate land-pattern recommendations; obtain and verify them before release. The known symbol is guarded and fallback is disabled.
- Official symbol master unavailable: not selected
- Official machine_solder footprint unavailable: not selected
- Official hand_solder footprint unavailable: not selected

Silkscreen code: `5WG6WW`. Source provenance: [manifest](manifest.yaml).

Derived from the [official KiCad libraries](https://www.kicad.org/libraries/license/).
