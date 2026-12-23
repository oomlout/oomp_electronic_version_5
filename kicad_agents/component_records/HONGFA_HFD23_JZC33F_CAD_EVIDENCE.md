# Hongfa HFD23 and JZC-33F relay CAD review

Both source records include manufacturer part numbers and their associated Hongfa series data sheets. Their review decisions remain `recheck`, with project fallback disabled. Default official KiCad silkscreen is accepted.

## HFD23/012-1ZS

The [Hongfa HFD23 data sheet](../../parts_source/electronic_relay_through_hole_12_volt_coil_spdt_hongfa_hfd23_012_1zs/datasheet.pdf), page 3, shows the six-terminal 1Z changeover relay as a **bottom view**. The two terminals at one end are internally common, the middle pair is the coil, and the opposite pair are the switched contacts. Confirm which is normally open and normally closed against the drawn contact in its unenergized state and preserve both internally connected physical terminals when mapping the symbol and footprint. The drawing gives six recommended 1.0 +0.1/−0 mm holes, 2.54 mm grid, 12.5 ±0.3 × 7.5 ±0.3 mm body and ±0.1 mm layout tolerance.

The installed `Relay_THT:Relay_SPDT_HsinDa_Y14` has a similar six-pad pattern but 0.762 mm nominal drills; establish finished-hole compatibility before use. The installed `Relay_THT:Relay_SPDT_Omron_G5V-1` has six 1 mm nominal drills on a similar grid, but its courtyard is 12.80 × 7.90 mm while the HFD23 maximum body is 12.80 × 7.80 mm. This leaves essentially no lengthwise margin and about 0.05 mm per side in width before placement tolerance; establish an adequate courtyard. Neither symbol-to-pad numbering nor minimum finished holes is yet verified for the HFD23. Inspect actual footprint numbering and explicitly map coil, common, NO and NC using the manufacturer's bottom view before approval.

## JZC-33F/012-HS3(555)

The [Hongfa JZC-33F series sheet](../../parts_source/electronic_relay_through_hole_12_volt_coil_spst_no_hongfa_jzc_33f_012_hs3_555/datasheet.pdf), page 2, depicts the 1A normally open version with four nominal 1.3 mm holes, a 20.5 × 10.6 mm body, 7.6 mm coil pitch, and 10.2 mm then 7.6 mm spacing along the contact row. Its ordering key describes 12 V, H (1 Form A), and S (sealed), but does not explain the purchased part's `3(555)` suffix or specify body and hole tolerances. The diagram does not label the view direction; verify orientation against a definitive manufacturer drawing or the physical component before assigning numbers.

The installed `Relay_THT:Relay_SPST_Omron-G5Q-1A` has four 1.3 mm nominal drills at 7.62, 10.16 and 17.78 mm positions and a 21.65 × 11.50 mm courtyard. The small differences from the example dimensions do not by themselves establish incompatibility. Obtain the exact ordering specification and tolerances, verify finished holes and physical coil/contact mapping, and demonstrate body and assembly clearance. Check switched-load creepage and clearance for the intended circuit and board fabrication.
