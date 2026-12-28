# Rank 184 · Adafruit alphanumeric backpack D1 and D3

The board value CUS530 is unresolved. **Do not alias it automatically.** The [standalone backpack photograph](https://cdn-shop.adafruit.com/970x728/1910-07.jpg) and [white kit photograph](https://cdn-shop.adafruit.com/970x728/2157-10.jpg) are the same file. SHA-256 is `75edc60d5cf977793536aa33812f3d1a7e8ba3800c9a073cee5ed2cc77438fdd`. Count this as one observation.

With the cathode stripe at the left, the two devices appear to say **7A**. The relevant areas in the 970 × 728 source are near (290, 307) and (661, 318). The small glyphs are not proof of the original manufacturer. The [Toshiba sheet](datasheet.json) verifies that 7A is the marking for CUS05S40. The order suffix comes from Farnell 4415808. Do not print the second row of production characters.

The legacy footprint is called SOD-323F. Toshiba shows formed USC leads on p. 5 and recommends 2.30 mm land spacing on p. 3. Both board sites use 2.00 mm. Verify terminal overlap, polarity and circuit margins before considering any substitution. Never equate this part with the 30 V CUS520 at rank 083.
