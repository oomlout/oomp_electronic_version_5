# TI SN75453BDR dual OR peripheral-driver CAD

TI [SLRS021E](https://www.ti.com/lit/ds/symlink/sn75451b.pdf), cached at `tmp/terra_cad/sheets/ti_sn75451b.pdf`, p. 3 specifies dual OR logic and pins 1 1A, 2 1B, 3 1Y, 4 GND, 5 2Y, 6 2A, 7 2B, 8 VCC. The outputs are open collector and require appropriate external loads or pull-ups. Page 18 identifies exact SN75453BDR as SOIC D. It is OR, unlike the SN75451B AND device.

The guarded symbol adapts the official 74LS32 OR graphic, preserves two OR gates, maps channel 2 and power pins to the device, and sets both outputs to open collector. Alternate gate styles are removed. This does not imply 74LS32 operating ratings: use the TI device datasheet.

The same D0008A package and its land comparison are documented in [TI_SN75451B_CAD_EVIDENCE.md](TI_SN75451B_CAD_EVIDENCE.md). TI pp. 28–29 specify 1.27 mm pitch and example 1.55 x 0.60 mm lands at +/-2.70 mm. KiCad's 1.95 x 0.60 mm lands at +/-2.475 mm cover the example heel and differ 0.025 mm at the toe, with 0.355 mm beyond the maximum 6.19 mm lead span. Courtyard +/-3.70 x +/-2.90 mm includes maximum body and end protrusions. Default silkscreen accepted; separate hand footprint optional and unavailable. Project fallback disabled.
