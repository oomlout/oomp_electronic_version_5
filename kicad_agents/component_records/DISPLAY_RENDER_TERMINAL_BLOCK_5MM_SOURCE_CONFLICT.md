# 5 mm terminal-block source dimensions need reconciliation

The generic 2- and 3-position screw-terminal records both list
`dimensions_mm: {length: 10.0, width: 5.0}`, although their package drawings
list bodies of 9.5 × 10.2 mm and 14.5 × 10.2 mm respectively. Both records
refer to a DORABO 3.5 mm-pitch example, while their research notes describe a
5.0 mm-pitch 4UCON 1406-style part. The named 4UCON 19866 record repeats the
10 × 5 mm dimensions and the 9.5 × 10.2 mm drawing.

These records do not establish an unambiguous physical envelope for a
dimension-checked render. Check the applicable 4UCON drawing or a verified
generic 5 mm-pitch example, and distinguish body dimensions from pitch, before
selecting or resizing models. Do not silently substitute the 3.5 mm example.
