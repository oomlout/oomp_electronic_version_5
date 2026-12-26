# KiCad assets: electronic_ic_trusted_platform_module_trusted_platform_module_qfn_32_5_mm_x_5_mm_infineon_slb9670

- [Symbol](electronic_ic_trusted_platform_module_trusted_platform_module_qfn_32_5_mm_x_5_mm_infineon_slb9670.kicad_sym) — `OOMP_Custom:electronic_ic_trusted_platform_module_trusted_platform_module_qfn_32_5_mm_x_5_mm_infineon_slb9670`
- [Machine Solder](machine_solder/electronic_ic_trusted_platform_module_trusted_platform_module_qfn_32_5_mm_x_5_mm_infineon_slb9670.kicad_mod) — `OOMP_Custom:electronic_ic_trusted_platform_module_trusted_platform_module_qfn_32_5_mm_x_5_mm_infineon_slb9670`

## Review

- Official hand_solder footprint unavailable: not selected

PG-VQFN-32-13 VQ/XQ 2.0 only. Confirm temperature suffix. Connect all supply pins, ground EP33 externally and bypass each VDD. SPI mode 0. Tie 14 to VDD. Pins 1/16 optional supply ties. Float 29/30. PIRQ needs a pull-up. Infineon 4.10 inner span gives +/-2.40 centres for 0.70 x 0.25 perimeter lands. EP3.6 square, 0.25 isolation, 0.50 pitch, NSMD +0.05, minimum nominal mask web 0.15. KiCad QFN-32-1EP_5x5mm_P0.5mm_EP3.6x3.6mm EP stencil only, 3x3 windows of 0.97 R0.2425 on 1.20 pitch, 0.23 web, 61.83% coverage. No vias. Confirm mask, stencil thickness, paste transfer, via fill and thermal design with assembler.

Silkscreen code: `78F54`. Source provenance: [manifest](manifest.yaml).

Derived from the [official KiCad libraries](https://www.kicad.org/libraries/license/).
