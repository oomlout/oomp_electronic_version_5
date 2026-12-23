# WCH CH343G CAD evidence

The taxonomy identifies WCH CH343G SOP-16 but the manufacturer and purchased MPN fields are empty. Confirm the actual purchased order code. WCH's CH343 manual version 2, page 2, lists CH343G in SOP-16, 3.9 mm body width and 1.27 mm pitch, and provides the 16-pin table. The cached manufacturer manual is `parts_source/electronic_ic_converter_usb_to_serial_converter_qfn_16_3_mm_x_3_mm_wch_ch343p/datasheet.pdf`; this family manual covers CH343G as well as CH343P.

The installed `Interface_USB:CH343G` numbered pins match that table. Two deliberate changes preserve the functions in the WCH manual: V3 pin 4 is passive because it supplies the internal regulator output in 5 V operation but takes external power when VDD5 is below 3.6 V; pin 10 is bidirectional and named DTR#/TNOW because a startup pull-down selects its subsequent output function. See pages 2–4 for supply arrangements and mode selection. WCH says the USB UD+ and UD- signals connect directly to USB, without series resistors. Follow the manufacturer's operating limits and decoupling instructions.

The symbol is approved alone. Obtain the exact package tolerances and assembly/land evidence, compare peripheral lands and maximum-body courtyard, and confirm sourcing before selecting a footprint. The former default silk objection is waived. Fallback is disabled.
