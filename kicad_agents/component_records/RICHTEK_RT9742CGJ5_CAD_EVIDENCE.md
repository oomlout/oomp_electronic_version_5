# Richtek RT9742CGJ5 TSOT-23-5 CAD review

The existing [Richtek DS9742-10 datasheet](https://www.richtek.com/assets/product_file/RT9742/DS9742-10.pdf)
is cached at `parts_source/electronic_ic_power_management_high_side_power_switch_with_flag_tsot_23_5_richtek_rt9742cgj5/datasheet.pdf`.
Its page 2 identifies exact RT9742CGJ5 as the 2 A, active-high-enable,
discharge-enabled TSOT-23-5 version. Page 1 specifies 1 VOUT, 2 GND,
3 FLG, 4 EN and 5 VIN; page 4 identifies FLG as open drain. The KiCad
AP2171W symbol has these five functions and electrical types. The other
RT9742 versions can use different enable polarities or pinouts and are not
covered by this decision. Manufacturer is inferred from the exact code,
catalogue ID and manufacturer's own sheet; the separate source manufacturer
field is empty, as noted in the earlier display review.

Page 17 specifies body 1.397–1.803 × 2.692–3.099 mm, lead span
2.591–3.000 mm, lead width 0.300–0.559 mm, lead foot 0.300–0.610 mm,
and pitch 0.838–1.041 mm. With nominal 0.95 mm pad pitch, the maximum
pitch deviation is 0.112 mm; 0.80 mm-wide pads cover a 0.559 mm lead plus
twice that deviation, leaving 0.15 mm between adjacent pads. Existing
1.325 mm pad lengths extend from 0.475 to 1.800 mm from centre, covering
the stated maximum and minimum lead-tip spans and foot lengths. The
±2.05 × ±1.80 mm courtyard covers the maximum stated body and lands with
at least 0.25 mm margin. These are derived compatible lands, not a Richtek
recommended PCB layout. Default silk is accepted; separate hand solder is
optional. Physical sign-off and board-fabricator clearance rules remain
separate.
