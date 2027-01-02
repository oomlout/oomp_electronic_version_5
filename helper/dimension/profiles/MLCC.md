# Ceramic chip capacitor drawings

The 19 rules in `config/drawing_mlcc_series.yaml` match manufacturer, case
and complete order code. They apply to the mechanical envelope and end bands.
No marking, PCB land or drill follows from these rules. Measurements are in mm.
The ranked inventory projected 184 Fenghua and 73 Samsung matches before
drawing generation. Treat these as estimates.

## Reading the saved evidence

All paths below are relative to the repository. Pages count from the first PDF page.

* Fenghua General Type, `parts_source/electronic_capacitor_0402_100_pico_farad/datasheet.pdf`.
  Decode the order on p. 4. Select the case row using dielectric, capacitance
  and voltage on pp. 6–7 or 9–13. Read L, W, T and WB from p. 5. In 1206
  a reviewed 470 nF or 680 nF FB is 1.25 thick while 4.7 µF FC is 1.60.
  An ambiguous FB*/FC cell requires the order-specific drawing.
* Samsung, November 2015, `parts_source/electronic_capacitor_0402_100_nano_farad/datasheet.pdf`.
  Use the code key on pp. 4–5, the standard sizes on p. 6 and the medium
  voltage table on p. 36. Preserve asymmetric BW limits.
* Samsung CL05A106MQ5NUNC and CL10A105KO8NNNC have order-specific dimensions.
  Use p. 1 sections A and B of
  `parts_source/electronic_capacitor_0402_10_micro_farad/datasheet.pdf`
  and `parts_source/electronic_capacitor_0603_1_micro_farad_16_volt/datasheet.pdf`
  respectively. Keep their order matches exact.

## Adding an order

1. Verify the case and order including special size, termination and voltage codes.
   Obtain an updated order table or individual drawing for Fenghua F dielectric,
   unlisted capacitance rows, Samsung CL21 thickness A or other undocumented codes.
   Resolve Samsung CL05B104KO5NNNC's stored 0.55 against 0.50 ±0.05 before inclusion.
2. Record the repository-relative source and page. Extend a full-order pattern
   only when the tolerances and termination geometry match exactly. Retain
   explicit geometry holds and investigate conflicting stored dimensions.
3. Add positive and nearby rejected orders to `tests/test_profiles_mlcc.py`.
   Run `python -B -m pytest -q tests/test_profiles_mlcc.py`. Review only
   explicitly approved sample IDs in isolation before any rollout.
