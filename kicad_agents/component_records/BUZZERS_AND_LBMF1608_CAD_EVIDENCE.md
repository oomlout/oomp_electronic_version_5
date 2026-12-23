# Buzzer and LBMF1608 CAD review

Default official KiCad silkscreen is accepted. These records remain guarded with project fallback disabled until the manufacturer evidence and physical mapping below are resolved.

## Xinghua Huayu HYG-9605B 5V

The source record identifies HYDZ HYG-9605B 5V. The [Xinghua Huayu approval specification v1.1](../../parts_source/electronic_buzzer_surface_mount_hydz_hyg9605b/datasheet.pdf), page 2, describes a 4–7 V DC, 5 V rated magnetic buzzer with 2.7 ± 0.3 kHz oscillation. Its appearance drawing shows opposing, polarity-marked terminals; the body is 9.6 ± 0.3 mm square and 5.0 ± 0.5 mm high. It shows 1.5 ± 0.1 mm terminal width and a 1.7 mm dimension from the centreline toward the terminal in the underside view, but does not provide a PCB land pattern or numerical pin assignment. The sound port is on the opposite face. Page 4 explicitly permits manual soldering at 350 °C within five seconds and gives a reflow profile; a separate hand-solder footprint is optional.

Obtain a manufacturer-recommended or defensibly engineered PCB land pattern and establish the polarity-to-pad numbering and symbol mapping. Check maximum body and terminal dimensions, placement and the unobstructed sound port before selecting a footprint. Do not restore the retired drawing that placed both terminals on one edge.

## Huaneng MLT-8530

The originating badge BOM identifies LCSC C94599; supplier research identified that item as Jiangsu Huaneng MLT-8530, not the Murata name encoded in the legacy taxonomy. Confirm the supplier-to-manufacturer identity and obtain the manufacturer drawing. The originating project footprint has four 2.3 mm square lands at x/y ±3.55 mm, labelled +, −, DUMMY1 and DUMMY2; that project evidence alone does not establish terminal tolerances, dummy contact treatment or a recommended PCB pattern. Verify polarity, dummy pads, maximum body and courtyard, and any required sound-port clearance against the manufacturer evidence before choosing masters. The supplier-linked drawing previously returned HTTP 403. The legacy preview with only two lands is not authoritative.

## Taiyo Yuden LBMF1608T100K

The [Taiyo Yuden reference spec sheet](../../parts_source/electronic_inductor_0603_10_micro_henry_taiyo_yuden_lbmf1608t100k/datasheet.pdf), page 1, identifies LBMF1608T100K as a two-terminal 10 µH ±10% wire-wound 0603 inductor, 1.6 ±0.2 × 0.8 ±0.2 × 0.8 ±0.2 mm with 0.45 ±0.15 mm termination length. The source record's manufacturer list is empty, so confirm the purchased part. The sheet specifies reflow, does not give a PCB land recommendation and asks for the product specification before final selection.

The installed `Inductor_SMD:L_0603_1608Metric` has two 0.875 × 0.95 mm lands at x = ±0.7875 mm and a courtyard reaching y = ±0.73 mm. The maximum body width is 1.00 mm, leaving 0.23 mm to that courtyard centreline; assess assembly placement margin and toleranced terminal contact, adjusting the courtyard if required. Establish compatible lands from the full manufacturer specification or a documented engineering analysis. A separate hand-solder footprint is optional; the sheet does not establish a manual solder profile.
