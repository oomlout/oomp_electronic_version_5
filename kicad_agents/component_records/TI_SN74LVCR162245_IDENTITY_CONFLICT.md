# SN74LVCR162245DGGR function conflicts with catalogue taxonomy

The exact orderable `SN74LVCR162245DGGR` appears in the ordering table in [TI SCES047E](https://www.ti.com/lit/ds/symlink/sn74lvcr162245.pdf), local `tmp/terra_cad/sheets/ti_sn74lvcr162245.pdf`, pp. 1 and 7. TI explicitly calls the device an **asynchronous** 16-bit bus transceiver. Its DGG pinout has DIR and active-low OE controls, no clock pins and no data registers; the device has bus-hold input circuitry and 26-ohm series output resistors. These resistors do not make it a registered transceiver.

## Resolution on 26 December 2026

The catalogue now uses `ic_function: 16_bit_asynchronous_bus_transceiver` and the correct readable name. The historical `16_bit_registered_bus_transceiver` path remains solely for compatibility with printed codes, references and the immutable review history. The purchasing fields remain SN74LVCR162245DGGR and C7039. Use TI SCES047E pp. 1–3 and 13–15 for the 48 contacts and DGG0048A land pattern. See the [reviewed symbol and footprint](../../parts/electronic_ic_logic_16_bit_registered_bus_transceiver_tssop_48_texas_instruments_sn74lvcr162245dggr/data/kicad/README.md). Project fallback remains disabled.
