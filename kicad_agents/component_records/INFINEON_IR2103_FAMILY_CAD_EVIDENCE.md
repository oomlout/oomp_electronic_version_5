# Infineon IR2103 / IRS2103 gate-driver CAD evidence

The International Rectifier IR2103(S) sheet `tmp/terra_cad/sheets/j52.pdf`, page 4, and IRS2103(S)PbF sheet `tmp/terra_cad/sheets/j58.pdf`, page 4, each show the 8-pin SOIC assignment 1 VCC, 2 HIN, 3 inverted LIN, 4 COM, 5 LO, 6 VS, 7 HO, 8 VB. The HIN path is in phase and the LIN path is out of phase. These independently checked functions and pin numbers match KiCad `Driver_FET:IR2103` and `Driver_FET:IRS2103` respectively. The IRS2103 ordering table confirms its exact tape-and-reel suffix; IR2103's exact suffix was subsequently confirmed using the manufacturer product-page review recorded below.

The symbols were initially approved separately; their high-side supply VB and return VS are passive in the master to accommodate a floating bootstrap circuit. Observe the manufacturer high-voltage and bootstrap layout guidance. For the initially reviewed candidates the footprint was held: the manufacturer's 4.00 x 5.00 mm maximum body excludes side protrusions up to 0.25 mm and end protrusions up to 0.15 mm. The stock SOIC-8 courtyard narrows to x ±2.20 mm at the ends while the conservative side envelope reaches ±2.25 mm. The approved correction is documented below. Default official silkscreen is accepted. Project fallback is disabled.

## Additional family members

The following manufacturer SOIC lead diagrams were checked against the distinct KiCad masters. A # indicates an active-low input. Pin 5 of IR2111 is shown unassigned in the lead diagram.

- IR2101STRPBF: `j51.pdf` page 5, 1 VCC; 2 HIN; 3 LIN; 4 COM; 5 LO; 6 VS; 7 HO; 8 VB; `Driver_FET:IR2101`. Source: https://www.infineon.com/dgdl/ir2101.pdf?fileId=5546d462533600a4015355c7a755166c.
- IR2104STRPBF: `j53.pdf` page 4, 1 VCC; 2 IN; 3 SD#; 4 COM; 5 LO; 6 VS; 7 HO; 8 VB; `Driver_FET:IR2104`. Source: https://www.infineon.com/dgdl/ir2104.pdf?fileId=5546d462533600a4015355c7c1c31671.
- IR2108STRPBF: `j54.pdf` page 5, 1 VCC; 2 HIN; 3 LIN#; 4 COM; 5 LO; 6 VS; 7 HO; 8 VB; `Driver_FET:IR2108`. Source: https://www.infineon.com/dgdl/ir2108.pdf?fileId=5546d462533600a4015355c7dc321676.
- IR2109STRPBF: `j55.pdf` page 6, 1 VCC; 2 IN; 3 SD#; 4 COM; 5 LO; 6 VS; 7 HO; 8 VB; `Driver_FET:IR2109`. Source: https://www.infineon.com/dgdl/ir2109.pdf?fileId=5546d462533600a4015355c7e85b1679.
- IR2111SPBF: `j56.pdf` page 4, 1 VCC; 2 IN; 3 COM; 4 LO; 5 NC; 6 VS; 7 HO; 8 VB; `Driver_FET:IR2111`. Source: https://www.infineon.com/dgdl/ir2111.pdf?fileId=5546d462533600a4015355c810e51682.
- IR2184STRPBF: `j57.pdf` page 5, 1 IN; 2 SD#; 3 COM; 4 LO; 5 VCC; 6 VS; 7 HO; 8 VB; `Driver_FET:IR2184`. Source: https://www.infineon.com/dgdl/ir2184.pdf?fileId=5546d462533600a4015355c955e616d4.

Exact ordering suffix and footprint outcomes are documented below; layout checks remain specific to the board design.

## IRS2103STRPbF completed footprint

The IRS2103 manufacturer datasheet p. 14 explicitly lists IRS2103STRPbF as 8-lead SOIC tape-and-reel. Page 12 supplies the MS-012AA recommended footprint: 1.78 x 0.72 mm lands, 1.27 mm pitch and 6.46 mm overall land span. A guarded transform of the official SOIC-8 master applies those exact land dimensions (row centers x ±2.34 mm); pad numbers and pitch are retained. Its rectangular courtyard x ±3.70, y ±3.00 mm covers the maximum 4.00 x 5.00 mm body plus conservative 0.25 mm side and 0.15 mm end protrusions with at least 0.25 mm margin, as well as the lands. The existing KiCad default silkscreen is accepted. No separate hand-solder master is available. Design-specific bootstrap routing and high-voltage clearances remain the board designer's responsibility. This completes IRS2103STRPbF; other family decisions are documented individually below.

## IR2111SPbF completed footprint

The IR2111(S) datasheet p. 15 explicitly lists IR2111SPbF as the 8-lead SOIC lead-free part. Its p. 4 lead assignment has 1 VCC, 2 IN, 3 COM, 4 LO, 5 unassigned, 6 VS, 7 HO and 8 VB. Page 14 specifies MS-012AA with the same 1.78 x 0.72 mm lands, 1.27 mm pitch, 6.46 mm overall span and maximum outline as the IRS2103 drawing. The guarded recommended-land transform and conservative courtyard therefore apply to this exact part. Default silk is accepted; high-voltage and bootstrap layout requirements remain design-specific.

## Follow-up identity evidence for IR2101 and IR2109

The existing browser-reviewed display records `DISPLAY_RENDER_INFINEON_IR2101_PARTIAL_EVIDENCE.md` and `DISPLAY_RENDER_INFINEON_GATE_SOIC8_EVIDENCE.md` state that Infineon's [IR2101S product page](https://www.infineon.com/part/IR2101S) and [IR2109S product page](https://www.infineon.com/part/IR2109S) identify the exact respective IR2101STRPBF and IR2109STRPBF orderables in SOIC 8N. The IR2101 datasheet p. 13 and IR2109 datasheet p. 23 each show the same MS-012AA 1.78 x 0.72 mm lands, 1.27 mm pitch and 6.46 mm span already implemented for IRS2103. Their separately checked pinouts above and the guarded manufacturer-land transform are now approved; no separate hand-solder footprint is selected. Default silk is accepted, while high-voltage and bootstrap layout checks remain board-specific.

## IR2103, IR2104, IR2108 and IR2184 completed footprints

The browser-reviewed `DISPLAY_RENDER_INFINEON_SOIC8_PARTIAL_BATCH01_EVIDENCE.md` and `DISPLAY_RENDER_INFINEON_SOIC8_PARTIAL_BATCH02_EVIDENCE.md` record Infineon product-page confirmation of the exact IR2103STRPBF, IR2104STRPBF, IR2108STRPBF and IR2184STRPBF SOIC 8N orderables. Their respective datasheets `j52.pdf` p. 12, `j53.pdf` p. 13, `j54.pdf` p. 21 and `j57.pdf` p. 22 independently show MS-012AA and the same 1.78 x 0.72 mm recommended lands, 1.27 mm pitch, 6.46 mm span and maximum package/protrusion envelope. Their distinct manufacturer pin assignments are recorded above. The guarded recommended-land transform and conservative courtyard are approved for each; separate hand-solder footprints are optional and unavailable. Default silk is accepted; high-voltage and bootstrap layout remain design-specific.
