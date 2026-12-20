# 4UCON 1406 terminal blocks: drawing review

The manufacturer drawing endpoint provides drawings for 17570, 19935, 17581, 17582 and 19936: `http://www.4uconnector.com/online/Itemadrawing.asp?fldseries=17570&seriesno_a=14` (substitute the relevant part number). The downloaded copies are in the temporary backfill research area, not the parts folders. Each drawing uses a shared family illustration with a position-count formula; the catalogue identifies the respective 4, 5, 6, 7 and 8 positions.

The manufacturer drawing specifies blue polyamide housing, 5.0 mm pitch, 7.6 mm body depth, 10.0 mm body height, 3.5 mm lead length, and 5.0 mm times position count for body length, with 0.5 mm extra at each end in the depicted overall width. It depicts the screw and wire-protector arrangement. For 17570 the catalogue's package drawing says body 19.5 x 10.2 mm and overall 20.5 x 10.8 mm; its `dimensions_mm` field says 10 x 5 mm. The currently selected Phoenix PT-1,5-4-5.0-H model is a different manufacturer's model and needs a measured comparison against this drawing; don't assume it is an accurate visual match. Confirm geometry and appearance or construct a model from the 4UCON drawing before publishing.

The selected four-position Phoenix STEP measures 20.57 x 9.00 x 15.00 mm overall, including leads. The 17570 drawing instead implies a 20 mm nominal housing, up to 21 mm including the illustrated end projections, 7.6 mm depth and 13.5 mm overall body-plus-lead height. The selected model's 9 mm depth and 15 mm height do not match the manufacturer drawing. A matching model must be sourced or constructed; scaling the Phoenix model would not establish its screw and wire-entry geometry.

The 4UCON model uses the drawing's 7.6 mm depth, 10.0 mm housing height, 5.0 mm centres, 1.0 mm lead diameter, 3.5 mm lead projection and 3.0 mm wire openings. The pin row is 4.2 mm from the rear face and the housing has 0.5 mm end projections. Overall widths with end projections are 21, 26, 31, 36 and 41 mm. Blue polyamide and cross-slotted screws follow the drawing. The shade, metal finish, recesses and wire-protector details are illustrative. No logo, numbering or case ink is visible on the drawing.

| Positions | Drawing | PDF SHA-256 |
| --- | --- | --- |
| 4 | [17570](http://www.4uconnector.com/online/Itemadrawing.asp?fldseries=17570&seriesno_a=14) | `aff58d8f0ddef7bc75912e6fd6043205d96ae62cd6ef38d25e91d473e8c99207` |
| 5 | [19935](http://www.4uconnector.com/online/Itemadrawing.asp?fldseries=19935&seriesno_a=14) | `b8ebd14224df6bb4070a4e2cd5acc493dd93eb8ac1058d33d20817d50e648199` |
| 6 | [17581](http://www.4uconnector.com/online/Itemadrawing.asp?fldseries=17581&seriesno_a=14) | `736ef7b9d7534e0fbc296871eee4f06f2d9233a00556df80dd6f5216df7170b1` |
| 7 | [17582](http://www.4uconnector.com/online/Itemadrawing.asp?fldseries=17582&seriesno_a=14) | `1cdee49f54d8e837ddc5e6819f1b54895c2c39eb77bd8e92f6940e4746c305b7` |
| 8 | [19936](http://www.4uconnector.com/online/Itemadrawing.asp?fldseries=19936&seriesno_a=14) | `0458f3e40206158a6ca84f3c10fa48aec7b3ba8e68dbf9e26992861a69ebfed8` |
