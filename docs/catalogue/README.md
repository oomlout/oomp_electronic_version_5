# The OOMP Electronics cover

[Back to the catalogue](../../README.md) · [Blender scene](electronics.blend) · [Full-size image](electronics.png) · [Scene builder](../../tools/catalogue_cover.py)

![Three catalogue components on a blue circuit board](electronics.png)

This is a display board built in Blender 5.3. The three components share a millimetre scale. The pads and tracks are decorative, and the scene has no electrical netlist. Use the component records to check package dimensions, polarity and markings.

| Reference | Component | Detail in the render | Geometry and marking sources |
| --- | --- | --- | --- |
| U1 | [Microchip ATmega328P-AU](../../parts/electronic_ic_microcontroller_8_bit_avr_tqfp_32_7_mm_x_7_mm_microchip_atmega328p_au/README.md) | 32 leads at 0.8 mm pitch. The MEGA328P marking is illustrative. | [2025 KiCAD, TQFP-32](../../parts/electronic_ic_microcontroller_8_bit_avr_tqfp_32_7_mm_x_7_mm_microchip_atmega328p_au/data/display_render/manifest.json) |
| C1 | [10 µF, 16 V tantalum](../../parts/electronic_capacitor_3528_avx_b_tantalum_10_micro_farad_16_volt_avx_tajb106k016rnej/README.md) | The band marks the positive end. The Kemet B-case model is scaled to the display height for this AVX part. | [2017 kicad StepUp, EIA 3528](../../parts/electronic_capacitor_3528_avx_b_tantalum_10_micro_farad_16_volt_avx_tajb106k016rnej/data/display_render/manifest.json) |
| R1 | [10 kΩ, 1206](../../parts/electronic_resistor_1206_10000_ohm/README.md) | The code 1002 means 100 × 10² Ω. | [2018 kicad StepUp, 1206](../../parts/electronic_resistor_1206_10000_ohm/data/display_render/manifest.json) |

The three KiCad models were converted to meshes and given catalogue materials and markings. The models and adaptations retain [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) with the [KiCad library exception](https://www.kicad.org/libraries/license/). The linked manifests include source paths, checksums and original model headers.

## Render again

Open `electronics.blend` and press **F12**. The scene includes the meshes, six packed textures, outlined lettering, three area lights and an orthographic camera. Cycles renders a 2400 × 960 image with up to 96 samples per pixel.

To rebuild from the component records on Windows, use the [display-render environment](../../kicad_agents/DISPLAY_RENDER_AGENT.md), matching KiCad STEP libraries, Arial Bold and Consolas Bold. Run from the repository root with Blender on PATH or set `OOMP_BLENDER` to the executable.

```powershell
.\tmp\display_render_env\Scripts\python.exe tools\catalogue_cover.py
```

The builder checks the model and marking inputs through the existing package preparation code, writes temporary files under `tmp/readme_hero/` and replaces the scene and image in this directory. Make All leaves the cover alone.
