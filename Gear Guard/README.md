# Acrylic gear guard

Open **v2 Chassis Modular - Guarded.SLDASM** at the root of the checkout to see the guard on the **4H steerable** chassis. To edit the guard on its own, open **Gear Guard/Acrylic Gear Guard.SLDASM**. Keep its `Parts` folder beside the assembly.

![Guard installed on the chassis with the selector hatch closed and open](preview.png)

## Panels and mounting

The roof and bonded walls are 5 mm clear cast acrylic. A single flat front panel slopes 20° from vertical. It bonds to the roof and both side panels and leaves the steering tie rod accessible from the front. The left and right axle cutouts each use one semicircle, with radii of 28.5 mm and 37 mm respectively.

Four 85 mm hollow printed standoffs support the roof. The mounting screws use the chassis’s M3 × 0.5 × 25 mm socket-head specification. The guarded assembly contains four Ø3.4 mm through-holes in the 10 mm base plate. The drilling feature is scoped to that plate at assembly level. The two hinge mates live in the standalone guard.

With the drivetrain stopped, swing the top cover outward 90° to reach both selector sleeves through the shared 80 × 32 mm opening. Close the cover before running the drivetrain.

## CAD verification

The installed assembly was reopened from a separate checkout of `v2_phase_3` at `d6eef1e`. SOLIDWORKS resolved all 281 component instances locally with zero load errors or warnings. The guard has 49 instances, including 14 wall panels, and uses 22 distinct part files.

At the saved pose, there were zero solid intersections within the guard or between the guard and the 208 chassis part instances. The shortest distance between the front panel and the front differential ring gear was 3.599 mm.

The steering sweep checked 71 positions from −35° to +35° in 1° steps. The 11 moving steering parts cleared the guard throughout the sampled sweep. A Ø16 mm probe reached the tie rod at its midpoint and 30 mm to either side in all 71 positions. The middle 60 mm of the rod remained at least 4.21 mm forward of the panel at grip height.

The hatch cleared the walls from closed to 90° in 15° steps. With the hatch open, a Ø16 mm probe reached the range sleeve in H, N and L across 15 mm of travel, and the drive sleeve in 2WD and 4WD across 6 mm of travel. The test used read-only copies of the latest M3 and M4 modules in their installed positions with the surrounding chassis geometry present.

With the wheels installed, a Ø16 mm straight probe was sampled on an 8 mm grid toward the front differential. All 60 frontal and 140 lateral paths that intersected a gear in isolation were blocked by the assembled vehicle before gear contact.

The 22 parts and both assemblies use native SOLIDWORKS 2024 format. These checks ran in SOLIDWORKS 2026 SP4.1. The standalone guard requested a rebuild when opened on its own. Rebuilding it returned zero active feature errors and preserved all component placements. Opening and rebuilding the assembly in SOLIDWORKS 2024 remains a reviewer check.
