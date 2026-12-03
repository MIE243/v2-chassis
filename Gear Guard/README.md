# Acrylic gear guard

Open **v2 Chassis Modular - Guarded.SLDASM** from the repository root to review the installation. It loads the existing chassis in Mo’s **4H steerable** configuration. Open **Acrylic Gear Guard.SLDASM** in this folder to work on the guard alone. Keep the `Parts` folder beside it.

![Installed acrylic gear guard with the selector hatch closed and open](preview.png)

The clear roof and bonded wall panels are 5 mm cast acrylic. Four identical 85 mm hollow printed standoffs support the roof. The fasteners use the chassis’s M3 × 0.5 × 25 mm socket-head screw specification. The guarded assembly contains the four Ø3.4 mm through-holes for drilling the 10 mm base. Open this assembly to view the drilling feature. Its scope is the base plate only.

The recessed front wall leaves the steering tie rod accessible. With the drivetrain stopped, swing the top cover outward by 90° to reach the range and front-drive sleeves through their shared 80 × 32 mm opening. Close the cover before running the drivetrain.

## Review checks

- The guard contains 53 component instances and 26 distinct part files. Both pivot mates belong to the guard assembly.
- The guarded assembly references the original modular chassis and the standalone guard. Both are flexible at the top level.
- On chassis revision `ec180a7`, the final guard had zero solid intersections with the 208 active chassis part instances or within the guard at the saved pose. Four local reliefs clear the front-frame and rear-frame screws.
- The CAD sweep on `ec180a7` tested 15 steering positions in 5° increments across a 70° left-arm arc. The middle 60 mm of the tie rod stayed at least 10.94 mm forward of the front fascia. The initial integration on `2e018e5` also drove the left arm −3° and +3° and measured movement of the right arm and both tie-rod ends.
- With the hatch open 90°, a Ø16 mm cylinder reached the range sleeve in H, N and L over 15 mm of travel and the drive sleeve in 2WD and 4WD over 6 mm of travel. These five reaches were checked on the initial integrated assembly and repeated on `ec180a7` using read-only copies of its M3 and M4 modules with the same installed guard and surrounding chassis geometry.
- All 28 added native CAD files were exported in SOLIDWORKS 2024 format. Verification used SOLIDWORKS 2026 SP4.1. An open and rebuild in SOLIDWORKS 2024 remains a reviewer check.
- In a clean checkout of `ec180a7` with the guard installed, SOLIDWORKS resolved all 285 installed instances locally and reported zero load errors or warnings for the guarded assembly. The standalone guard opened with all 53 instances. The installed range box included Mo’s four updated hub-driven planetary mates.
