# MDD KBPC5010 package and footprint review

The local MDD KBPC50005–KBPC5010 Rev 2024A3 drawing, page 1
(SHA-256 `3ce6e295106811d1ac5750e9dedf456cda77e71a10a4aba24e81efc8b02cc445`),
identifies KBPC5010 and specifies MDD / KBPC5010 marking. It shows a
28–30 mm square KBPC-25 body, up to 11.5 mm thick, four flat tabs projecting
10.2–12.2 mm, and a 5.35 ± 0.25 mm mounting hole. The drawing does not
give a minimum body thickness, so the catalogue's 7.3 mm height is not
itself ruled out; it also does not establish that the KiCad model's height
matches this specific part.

The drawing shows the unusual perpendicular terminal and the staggered
layout, but its separate bridge schematic does not explicitly map those
electrical terminals to the mechanical view. The selected KiCad footprint
places the four pad centres at (0, 0), (16.6, -1.5), (16.6, 16.6) and
(2.3, 16.6) mm; its perpendicular pad 1 is connected to plus by the selected
symbol. These centre spacings are consistent with the drawing's 16.1–17.1,
17.6–18.6 and 13.8–14.8 mm callouts. Geometric agreement alone does not
prove that MDD assigns plus to that tab or determine the other polarities.

Before placing polarity markings, obtain an MDD product image or another
authoritative physical pinout for KBPC5010 and establish the viewed side.
The exact thickness and detailed model-to-drawing match also remain to be
checked. Until then, no display render is approved.
