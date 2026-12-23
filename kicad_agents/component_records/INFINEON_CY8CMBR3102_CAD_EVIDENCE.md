# CY8CMBR3102 touch controller review

The source taxonomy names Infineon/Cypress `CY8CMBR3102` and SOIC-8, but
the manufacturer list and manufacturer order number are empty. Cypress
[datasheet 001-85330 Rev. Q](https://www.infineon.com/assets/row/public/documents/30/49/infineon-cy8cmbr3002-cy8cmbr3102-cy8cmbr3106s-cy8cmbr3108-cy8cmbr3110-cy8cmbr3116-datasheet-en.pdf)
(cached as `tmp/terra_cad/sheets/cy8cmbr3102.pdf`) lists `CY8CMBR3102-SX1I`
in table 22, with optional tape and reel, but this is not a purchasing record.
Confirm the exact sourced part before assigning it to the record. The similarly
named CY8CMBR3002 has a different interface and pin assignment.

PDF page 15 table 5 gives 1 I2C SCL, 2 CMOD, 3 VCC, 4 VDD, 5 VSS,
6 CS1/PS1/GPO0/SH, 7 CS0/PS0 and 8 I2C SDA. VCC is the internal regulator
output in one supply configuration and is shorted to VDD in the low-voltage
configuration. Pin 7 also acts as reset during boot and must not be grounded
at power-up. Pin 6 supports digital and analog output as well as sensor input.
The installed `Sensor_Touch:CY8CMBR3102` master has the correct base numbered
functions but labels 6 and 7 only CS1 and CS0. It types pin 6 passive and SCL
input although the datasheet lists SCL DIO; review alternate functions and
electrical types before publishing the symbol. Preserve the supply-mode and
reset constraints in accompanying part guidance.

PDF page 37 figure 25 drawing 51-85066-I gives a 4.800–4.978 mm body length,
3.810–3.987 mm body width, 1.270 mm lead pitch, 0.350–0.487 mm lead width,
and 5.842–6.197 mm overall span. The installed
`Package_SO:SOIC-8_3.9x4.9mm_P1.27mm` candidate has eight 1.95 × 0.60 mm
lands at 1.27 mm pitch, centres ±2.475 mm. Its courtyard reaches ±2.70 mm at
the body ends and ±3.70 mm on the lead sides, with stepped corners. Review
placement tolerance and the entire land and maximum body/lead envelope before
release; the datasheet drawing here is an outline, not a recommended land
pattern. Owner acceptance of default silk applies: the proximity of ink to
the body is not a blocker. A separate hand-solder footprint is optional.

The existing `recheck` decision and part guard keep all candidates out of
generated libraries and disable project fallback pending identity and actual
symbol/footprint review.
