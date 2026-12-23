# NXP SJA1000T/N1,118 SO28 display evidence

NXP's [product table](https://www.nxp.com/products/interfaces/can-transceivers/legacy-can/stand-alone-can-controller%3ASJA1000T) identifies exact SJA1000T/N1,118 in SO28 SOT136-1; its [package page](https://www.nxp.com/packages/SOT136-1) identifies 17.9 × 7.5 × 2.65 mm body and 1.27 mm pitch. The exact top marking was not established; `SJA1000T` is an illustrative family identifier. Manufacturer logo, suffix, date and lot details are omitted and typeface, orientation and placement are illustrative.

For CAD, the [Philips SJA1000 datasheet](https://www.nxp.com/docs/en/data-sheet/SJA1000.pdf), locally cached as `tmp/terra_cad/sheets/nxp_SJA1000.pdf`, gives the SO28 pinout and both bus modes on pages 5–6 and the SOT136-1 drawing on page 64. The reviewed generated symbol contains all 28 individually numbered pins, including three supply and three ground pins, the bidirectional AD bus and open-drain active-low interrupt. Pin 5 is labelled `~{RD}/E` because it is active-low read in Intel mode and active-high enable in Motorola mode; pin 6 is `~{WR}/RD_WR` because the Motorola function is a read/write direction signal. Configurable TX0/TX1 use passive electrical types to avoid claiming a single output topology. The source pin metadata also records both pin 6 functions.

The drawing specifies 17.7–18.1 × 7.4–7.6 mm body excluding 0.15 mm maximum protrusions per side, 10.00–10.65 mm lead span, 0.36–0.49 mm lead width and 1.27 mm pitch. The selected `Package_SO:SOIC-28W_7.5x17.9mm_P1.27mm` has 2.05 × 0.60 mm pads at x ±4.65 mm, spanning 3.625–5.675 mm on each side. The corrected courtyard is ±5.95 × ±9.5 mm, including the maximum body with protrusions and 0.25 mm margin, and the retained pads. Stock silkscreen is accepted. A separate hand-solder footprint is optional and omitted.

Catalogue source lists 10 × 5 mm without width reference, height or footprint, conflicting with the manufacturer's body size. KiCad generic SOIC-28W model has 10.3 × 17.9 × 2.75 mm overall bounds and is vertically scaled to 2.65 mm as a display approximation. The manufacturer value describes body height, so this scaling does not establish exact geometry. The model is not a verified mechanical model or PCB footprint.

| Part ID | Orderable | Illustrative marking | Source |
| --- | --- | --- | --- |
| `electronic_ic_interface_can_controller_soic_28_nxp_semiconductors_sja1000t_n1_118` | SJA1000T/N1,118 | `SJA1000T` | [NXP product](https://www.nxp.com/products/interfaces/can-transceivers/legacy-can/stand-alone-can-controller%3ASJA1000T) |
