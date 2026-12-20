# Generic SMD LED cathode convention: preparation

The intake guide specifies an illustrative green bar across the underside at
the cathode end, plus an underside view or pin-1 callout when the main view
hides it. This is a catalogue convention, not an assertion about a particular
manufacturer's part. The installed KiCad 10.99 LED footprints were checked:

| Package | Pad 1 X (mm) | Pad 2 X (mm) |
| --- | ---: | ---: |
| 0201 | -0.3200 | 0.3200 |
| 0402 | -0.4850 | 0.4850 |
| 0603 | -0.7875 | 0.7875 |
| 0805 | -0.9375 | 0.9375 |
| 1206 | -1.4000 | 1.4000 |

All five place pad 1 (the generic cathode) at negative X. The installed KiCad
STEP models' coloured underside region is not the short bar prescribed by the
new convention. A new illustration must replace that region with the bar,
preserve the rest of the model and document any material assumptions. Check
the resulting underside and the mat, and show an underside view or callout on
the page. Do not modify or replace existing renders.

This record establishes the generic orientation and source-model boundaries;
it does not itself approve a render. Each pilot must be visually reviewed and
validated before delivery.
