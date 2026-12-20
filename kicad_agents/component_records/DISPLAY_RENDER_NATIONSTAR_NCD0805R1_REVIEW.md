# NationStar NCD0805R1 drawing review

The exact part PDF already in the source folder, SHA-256
`3a6caf350b15816633bfee4b063cc7ad5a3f337d32b0366817f95e4b7b77eb76`,
identifies NCD0805R1 on page 1. Page 2 was visually inspected at high
resolution. The drawing gives a 2.0 × 1.2 mm plan, a 0.6 mm base and a
0.5 mm lens above the base, implying approximately 1.1 mm overall height;
the stated default tolerance is ±0.1 mm. The lens tapers from 1.4 to
1.2 mm in the drawn side view. Two green regions appear at the cathode end.

The source record instead claims 2.0 × 1.25 × 0.8 mm from this drawing;
1.25 mm falls within the stated width tolerance but 0.8 mm is not the
nominal overall height shown. The previous hold note incorrectly treated
0.6 mm base thickness as the total height. Correct the source record and
its generated dimensional outputs, then make and review a matching
illustrative model; do not silently scale this part to the old source height.
