# KiCad assets: electronic_sensor_accelerometer_lga_14_analog_devices_adxl345



## Review

- Analog Devices ADXL345 Rev. G datasheet pp6,35-36, cached tmp/terra_cad/sheets/ad_adxl345.pdf (https://www.analog.com/media/en/technical-documentation/data-sheets/adxl345.pdf), identifies the 14-terminal CC-14-1 3 x 5 mm LGA, gives the pin functions and recommends a PCB land pattern. The installed Sensor_Motion:ADXL343 symbol pin numbers and functions match the ADXL345, including passive reserved pins 3 and 11 and no-connect 10; the distinct device description and datasheet must be retained. However the candidate LGA-14_3x5mm_P0.8mm_LayoutBorder1x6y footprint uses 0.95 x 0.60 mm side pads centred at x +/-1.00 mm, while figure 59 specifies 1.145 x 0.55 mm side lands with outer span 3.34 mm and inner gap 1.05 mm. Obtain a verified compatible footprint or document approval of the land differences; also establish the maximum package envelope because the outline gives 3.00 and 5.00 mm basic dimensions. The known footprint is guarded; fallback is disabled.
- Official symbol master unavailable: not selected
- Official machine_solder footprint unavailable: not selected
- Official hand_solder footprint unavailable: not selected

Silkscreen code: `1V018V`. Source provenance: [manifest](manifest.yaml).

Derived from the [official KiCad libraries](https://www.kicad.org/libraries/license/).
