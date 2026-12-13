# Semtech BZX55C DO-35 glass Zeners: model preparation

The family drawing in `parts_source/electronic_diode_zener_do_35_st_semtech_bzx55c13/datasheet.pdf` (SHA-256 `3ab833a5f9e705aac7850c8cfcd950b5c84b5ec6a32c6ca2dcc2c86bfd9ed70b`), Semtech Electronics BZX55C, 2 September 2013 revision 01, page 1, specifies a DO-35 glass case with body length at most 3.9 mm, diameter at most 1.9 mm, lead diameter at most 0.5 mm and at least 27.5 mm straight lead each side. It depicts a black cathode band, black part number and black ST brand. The separate DO-34 drawing on the same page is a different case.

`display_model_st_semtech_bzx55.py` prepares a 3.6 mm by 1.8 mm cylindrical body, 0.45 mm leads and 27.5 mm straight leads each side, all within the drawing limits. The total length is 58.6 mm. These values and the unshown colour and internal construction are illustrative, not measurements or claimed nominal values. The body rests on the mat with its cathode band at the negative end.

Each exact part still needs identity and drawing-table verification, correction of placeholder catalogue dimensions, individually reviewed text, a scale-checked mat and publication. No part is delivered solely by preparing this geometry.
