# KiCad assets: electronic_sensor_pressure_temperature_lga_10_bosch_bmp388



## Review

- Bosch BMP388 datasheet rev. 1.7 pp46,49, cached tmp/terra_cad/sheets/b_bmp388.pdf (https://www.bosch-sensortec.com/media/boschsensortec/downloads/datasheets/bst-bmp388-ds001.pdf), gives pins 1 VDDIO, 2 SCK, 3 VSS, 4 SDI, 5 SDO, 6 CSB, 7 INT, 8 VSS, 9 VSS, 10 VDD, and a 2.00 +/- 0.05 mm square 10-pin LGA. Bosch suggests its bottom-view package pattern for lands: six 0.275 x 0.250 mm and four 0.250 x 0.275 mm, with 0.5 mm pitch and 1.525 mm opposite-row centre spacing. The installed ST HLGA-10 candidate has 0.425 x 0.35 mm lands; the Rohm MLGA-10 candidate has 0.45 mm pitch and 0.58 x 0.25 mm lands. Neither is established as equivalent to Bosch recommendation. Find a verified footprint and confirm a symbol covers both SPI and I2C functions; installed LPS22HH symbol uses the matching physical pin functions but its SDA/SA0 labels omit their SPI roles. Both candidate footprints are guarded; fallback is disabled.
- Official symbol master unavailable: not selected
- Official machine_solder footprint unavailable: not selected
- Official hand_solder footprint unavailable: not selected

Silkscreen code: `4I2AVN`. Source provenance: [manifest](manifest.yaml).

Derived from the [official KiCad libraries](https://www.kicad.org/libraries/license/).
