# UTC 78L05G-AB3-R SOT-89 CAD review

Identity: UTC (Unisonic Tech) 78L05G-AB3-R, JLC C71136; distributor capture `kicad_agents/jlc_house_parts/browser_staging/C71136.json`. Manufacturer UTC 78LXX datasheet QW-R101-001.R, cached `tmp/terra_cad/sheets/j509.pdf`; [manufacturer-authored source](https://datasheet.lcsc.com/datasheet/pdf/24955d8a86386c685cabea257ea319d6.pdf?productCode=C380213).

The ordering table on page 1 specifies the -AB3-R SOT-89 as pin 1 output, pin 2 ground and pin 3 input. The -AB3-C-R option has a different pinout and is not this part. The datasheet specifies a fixed positive 5 V output and 100 mA. `Regulator_Linear:L78L05_SOT89` has the same numbered functions and power pin electrical types; its vendor-specific description and datasheet are replaced. The symbol is approved independently, without a footprint.

The cached UTC document does not provide a package outline, land recommendation or tab connectivity. The installed SOT-89 footprint electrically joins the tab to pin 2; do not approve it until exact UTC package and tab connection are documented and compatible lands and courtyard are demonstrated. Default silk is acceptable. Fallback remains disabled. Physical signoff is separate.
