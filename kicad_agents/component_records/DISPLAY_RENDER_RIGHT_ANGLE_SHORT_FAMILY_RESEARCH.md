# Generic 2.54 mm right-angle headers, short board tails

The generic short-tail records specify 3 mm board tails, 6 mm mating posts,
0.64 mm square pins and a 2.54 mm pitch. Their KiCad footprints select the
corresponding `PinHeader_1xNN_P2.54mm_Horizontal` models. The 40 source
records have the expected 2.54 × (2.54 × position count) mm carrier outline;
the 33-position record's 83.82000000000001 value is floating-point notation
for 83.82 mm. [HCTL C3012223](https://www.lcsc.com/product-detail/C3012223.html)
is the source's mechanical family reference, not a claim of manufacturer for
the generic parts.

KiCad STEP models for positions 1, 5, 20 and 40 were individually imported
and checked. Their carrier measures 2.54 mm across, their board tails extend
3 mm down, their mating pins extend 6 mm beyond the carrier, and their total
envelopes are 10.36 × (2.54 × positions) × 5.54 mm. Their black and metal
regions are separate. The inspected SHA-256 hashes are:

- 1: `9c032e99f2f5c73475de8b08171a988142b5b048207320f8133d9145a3243c3b`
- 5: `f25d9c44eb5290ddc494dd60f0ffa8c433b9d2e0745f0240d54d2c15a6fe0521`
- 20: `a611b031937589125e3264d4a63f9c35d88964525f26bfff829ece78e82d0d6f`
- 40: `c6131088b2124f67091cbee4adf2aa4e3b9f1be1c2ae8710d072033515a71e5f`

KiCad models exist for all 40 positions, but only these four and the separate
10-position pilot have been individually inspected so far. The models are
generic illustrations; production finish and mould marks are unspecified.
Long-tail right-angle headers require different geometry.
