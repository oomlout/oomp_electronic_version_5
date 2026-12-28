# Edison daughterboard connector

The selected order is **Hirose DF40HC(3.0)-70DS-0.4V(51)**, for a 3 mm board gap. Use this choice only when the spacer height is confirmed. The historical factory BOM remains unknown.

## Identifying the socket

The [SparkFun stack guide](https://learn.sparkfun.com/tutorials/general-guide-to-sparkfun-blocks-for-intel-edison/all) locates a socket on the application board and a plug on the Edison or pass-through side. The [original 9DOF board](https://github.com/sparkfun/Edison_9DOF_Block/blob/master/Hardware/9dof_block.brd) has U2 EDISON_DAUGHTER on layer 1 before mirroring and U3 DF40C-70DP on layer 16 before mirroring. Only U2 appears in this rank.

The [9DOF schematic library](https://github.com/sparkfun/Edison_9DOF_Block/blob/master/Hardware/9dof_block.sch) includes both MOUNTING_HOLES and SOCKET device variants. Applying the following transform to DF40-XC-(X.X)-70DS-0.4V(51) matched **70 of 70** pad numbers, centres and local pad dimensions against EDISON_DAUGHTER in the board file.

```text
daughter_x = 3.30 - socket_y
daughter_y = 12.37 + socket_x
rotation   = 90 degrees counterclockwise in Eagle
```

The 15 uploaded references share this pattern. Pin 1 lies at (1.98, 19.17) and pin 2 at (4.62, 19.17) mm in the extracted coordinates. These comparisons use the browser-visible upstream files and the uploaded evidence. The corresponding historical source hashes remain unchecked locally.

## Stack height and land pattern

The [SparkFun COM-13187 kit listing](https://rlx.sk/en/development-tools/4926-intel-edison-hardware-pack-sparkfun-com-13187.html) specifies M2 × 3 mm standoffs. Hirose p. 6 gives HRS 684-4138-2 51 for this 3 mm stack without reinforcing fittings. The socket alone is 2.9 mm high. Other spacers require another selection.

The original 1.14 mm pads at ±1.32 and Hirose 0.70 mm pads at ±1.54 both reach 1.89 mm from centre. Check solder mask, paste and clearances when reusing the historical copper. The Edison mounting holes belong to the board. The mating DF40C-70DP-0.4V(51) already has a separate catalogue entry.
