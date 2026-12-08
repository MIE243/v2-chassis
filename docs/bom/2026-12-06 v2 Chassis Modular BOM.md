# v2 Chassis BOM (Modular assembly)

Generated on 2026-12-06 from `v2 Chassis Modular.SLDASM` (configuration **Default**), read directly from the assembly in SolidWorks 2024 (32.5.0) at commit `27836c2` (branch `covers_merge`). Purchased-part prices updated on 2026-12-07 with real McMaster-Carr and Pololu prices. The quantities are the assembly's own component counts. Descriptions, materials and masses come from each part's custom properties and Mass Properties.

- **226 parts** in total (66 distinct line items) across modules M0–M6.
- **Left out:** construction-only parts with no physical part behind them, namely `Belt1-5` (the Belt/Chain feature's sketch part), `v2_ChainPath`, `v2_TransferCase_Layout` (×2) and `v2_TransferCase_Carrier_Carrier` (reference axes only, zero volume). Sub-assemblies (M1 Structure, v2_Steering, v2_FrontDiff, v2_Chain, …) are flattened into the module that holds them.
- **Shift states:** the top-level Default puts M3 in H, M4 in 4WD and M5 in Locked. The counts are for those configurations; the other shift states were not counted separately.

## How costs were estimated
- **3D-printed parts:** solid CAD volume × **$0.025 / cm³** for PETG (≈ $25/kg filament, ≈ 0.75 g printed per cm³ of solid, +25 % for failures and supports), the same rate as the 11-16 rough BOM. TPU tyres use $0.035 / cm³. The mass column is the solid mass SolidWorks reports from the assigned material.
- **Purchased parts:** real prices for every purchased part: the McMaster-Carr part numbers (checked on mcmaster.com on 2026-12-07) and the Pololu motor (#3230, pololu.com). Both sites price in US dollars, converted at **1.40 CAD per USD**. The screws are modelled with SolidWorks Toolbox parts; the McMaster part numbers bought in their place are in the item names. The per-module tables and the headline total use per-piece prices; the [buy list](#consolidated-buy-list) gives the whole-pack order cost. The CSV has a *Price source* column for every line.
- **Acrylic covers:** all four nest on one 6 × 12 in sheet of 1/16 in clear cast acrylic (McMaster 8560K178, D-48), so each cover carries a quarter of the sheet cost. Laser cutting and bending (makerspace) are not costed.
- **Motor:** Pololu #3230 (75:1, 12 V MP, 25D × 54L, no encoder): 100 rpm no-load gives 50 rpm at the wheels in high range (report specs D2/M3: ≤ 60 rpm) and its 8.5 kg·cm (0.83 N·m) stall torque meets the 2.5 N·m input limit (I1). The HP #3206 (130 rpm → 65 rpm wheels) was rejected.
- **Chain:** the CAD models 40 separate McMaster links, but the chain is bought as 1 ft of #25 chain plus one connecting link. The two chain lines carry that cost, spread over the 40 links.

## Cost summary

The headline cost is the **cost per vehicle at per-piece prices**: each part is charged only for the pieces the car uses (a pack price divided by the pack quantity, times the quantity used). The cost of actually ordering everything, in whole packs, is given below it and in the [buy list](#consolidated-buy-list).

| Module | Parts | Est. cost (CAD) |
| --- | --- | --- |
| M0 Chassis (anchor frame) | 13 | $13.85 |
| M0 Stand (display / test stand) | 1 | $9.42 |
| M1 Front axle + steering | 53 | $58.43 |
| M2 Motor | 1 | $41.93 |
| M3 Range box (planetary) | 18 | $15.56 |
| M4 Front drive (mode clutch + chain) | 70 | $54.57 |
| M5 Centre diff + lock | 30 | $42.57 |
| M6 Rear axle | 40 | $56.69 |
| **Total per vehicle** | **226** | **$293.02** |

| Cost per vehicle (per-piece prices) | Est. cost (CAD) |
| --- | --- |
| 3D printing: PETG, 2.27 kg solid (1790 cm³) | $44.77 |
| 3D printing: TPU tyres, 258 g solid (213 cm³) | $7.46 |
| Purchased parts and acrylic, per piece used | $240.79 |
| **Total per vehicle** | **$293.02** |

**$293.02 per vehicle is $6.98 under the $300 target.** The margin is thin: about US$172 of it is priced in US dollars, so each 0.01 change in the exchange rate moves the total by about $1.72 (at 1.42 CAD/USD it would be over). Without the +25 % print allowance it would be $282.57. Swapping the eleven McMaster 608 bearings for generic sealed 608-2RS bearings would add a large margin.

| Order cost (whole packs, buy list) | Est. cost (CAD) |
| --- | --- |
| 3D printing (PETG + TPU) | $52.21 |
| Purchased parts and stock, in whole packs | $281.31 |
| **Total to order one vehicle** | **$333.52** |

The order cost is $40.50 higher because packs leave pieces over (for example 2 packs of 25 inserts for the 37 needed, a 100-pack of M3 nuts for one nut). It excludes shipping, import duties and tax. The 11-16 rough BOM estimated $308.70, but it counted items that are not in the CAD (see [Not modelled](#not-modelled-yet)).

## Bill of materials by module

### M0 Chassis (anchor frame)

Assembly `Modules/M0_Chassis.SLDASM`, configuration as used by the top level: **Default**.

| ID | Item | Qty | Part file | Dwg | Material | Mass ea. (g) | Source / fabrication | Line cost (CAD) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| M0-01 | Chassis frame M0 (anchor) | 1 | `Full Chassis Structure` | D-39 | PETG | 471.2 | 3D printed (FDM PETG) | $9.27 |
| M0-02 | Heat-set insert, M5 × 0.8, brass (McMaster 94459A775) | 12 | `94459A775_Heat-Set Inserts for Plastic` |  | Brass |  | Purchased (McMaster-Carr) | $4.58 |
| | **Subtotal** | **13** | | | | | | **$13.85** |

### M0 Stand (display / test stand)

Assembly `Modules/M0_Stand.SLDASM`, configuration as used by the top level: **Default**.

| ID | Item | Qty | Part file | Dwg | Material | Mass ea. (g) | Source / fabrication | Line cost (CAD) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ST-01 | Display and test stand | 1 | `Car Stand` | D-47 | PETG | 478.4 | 3D printed (FDM PETG) | $9.42 |
| | **Subtotal** | **1** | | | | | | **$9.42** |

### M1 Front axle + steering

Assembly `Modules/M1_FrontAxle.SLDASM`, configuration as used by the top level: **Default**.

| ID | Item | Qty | Part file | Dwg | Material | Mass ea. (g) | Source / fabrication | Line cost (CAD) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| M1-01 | Axle diff pinion, straight bevel | 1 | `v2_FD_Pinion` | D-23 | PETG | 9.5 | 3D printed (FDM PETG) | $0.19 |
| M1-02 | Axle diff ring gear, straight bevel | 1 | `v2_FD_Ring` | D-24 | PETG | 40.6 | 3D printed (FDM PETG) | $0.80 |
| M1-03 | Axle diff side gear, straight bevel | 2 | `v2_AX_Side` | D-25 | PETG | 4.0 | 3D printed (FDM PETG) | $0.16 |
| M1-04 | Axle diff spider gear, straight bevel | 2 | `v2_AX_Spider` | D-26 | PETG | 1.7 | 3D printed (FDM PETG) | $0.07 |
| M1-05 | Axle diff cross pin | 1 | `Front and Rear Differential Pins` | D-27 | PETG | 3.0 | 3D printed (FDM PETG) | $0.06 |
| M1-06 | Front driveshaft, J5 slot | 1 | `v2_FrontDiff_Axle` | D-28 | PETG | 4.5 | 3D printed (FDM PETG) | $0.09 |
| M1-07 | Front half-shaft with U-joint, left | 1 | `v2_FrontLeft_Axle` | D-30 | PETG | 6.4 | 3D printed (FDM PETG) | $0.13 |
| M1-08 | Front half-shaft with U-joint, right | 1 | `v2_FrontRight_Axle` | D-30 (mirror) | PETG | 2.8 | 3D printed (FDM PETG) | $0.06 |
| M1-09 | Steering arm, left | 1 | `v2_Left_Steering_Arm` | D-31 | PETG | 18.8 | 3D printed (FDM PETG) | $0.37 |
| M1-10 | Steering arm, right | 1 | `v2_Right_Steering_Arm` | D-31 (mirror) | PETG | 18.8 | 3D printed (FDM PETG) | $0.37 |
| M1-11 | Steering knuckle holder, left | 1 | `v2_Left_Arm_Holder` | D-32 | PETG | 15.8 | 3D printed (FDM PETG) | $0.31 |
| M1-12 | Steering knuckle holder, right | 1 | `v2_Right_Arm_Holder` | D-32 (mirror) | PETG | 15.9 | 3D printed (FDM PETG) | $0.31 |
| M1-13 | Steering king pin | 2 | `v2_Steering_Pin` | D-33 | PETG | 1.2 | 3D printed (FDM PETG) | $0.05 |
| M1-14 | Steering tie rod | 1 | `v2_Steering_TieArm` | D-34 | PETG | 10.9 | 3D printed (FDM PETG) | $0.22 |
| M1-15 | Tie-rod end joint | 2 | `Steering Ackermann Joint` | D-35 | PETG | 1.1 | 3D printed (FDM PETG) | $0.04 |
| M1-16 | Front wheel, left | 1 | `v2_FrontLeft_Wheel` | D-36 | PETG | 60.0 | 3D printed (FDM PETG) | $1.18 |
| M1-17 | Front wheel, right | 1 | `v2_FrontRight_Wheel` | D-36 (mirror) | PETG | 60.0 | 3D printed (FDM PETG) | $1.18 |
| M1-18 | Tyre, TPU | 2 | `Wheel Cover` | D-38 | TPU 95A | 64.4 | 3D printed (FDM TPU 95A) | $3.73 |
| M1-19 | Module frame M1, front axle | 1 | `M1 Module Frame` | D-40 | PETG | 85.8 | 3D printed (FDM PETG) | $1.69 |
| M1-20 | Bearing housing, 8 mm shaft | 3 | `8mm Ball Bearing Housing` | D-45 | PETG | 8.3 | 3D printed (FDM PETG) | $0.49 |
| M1-21 | Acrylic cover M1, front axle | 1 | `M1 Acrylic Cover` | D-48 | Acrylic (Medium-high impact) | 15.7 | Laser cut, 1/16 in clear acrylic, bent (D-48 nest) | $1.47 |
| M1-22 | 608 ball bearing, 8 × 22 × 7 (McMaster 5972K91 or generic 608-2RS) | 3 | `5972K91_Steel Ball Bearing` |  | Steel |  | Purchased (McMaster-Carr / generic) | $25.79 |
| M1-23 | Nylon unthreaded spacer for M5 (McMaster 93657A263) | 4 | `93657A263_Nylon Unthreaded Spacer` |  | Nylon |  | Purchased (McMaster-Carr) | $11.37 |
| M1-24 | Heat-set insert, M5 × 0.8, brass (McMaster 94459A775) | 7 | `94459A775_Heat-Set Inserts for Plastic` |  | Brass |  | Purchased (McMaster-Carr) | $2.67 |
| M1-25 | Nylon-insert locknut M3 × 0.5, 18-8 stainless (McMaster 93625A100) | 1 | `Prevailing Torque Hex Nut AM` |  | 18-8 stainless |  | Purchased (McMaster-Carr) | $0.10 |
| M1-26 | SHCS M3 × 0.5 × 25, partially threaded, zinc-flake alloy steel cl. 12.9 (McMaster 91274A111) | 1 | `Socket Head Cap Screw AM` |  | Alloy steel, zinc-flake |  | Purchased (McMaster-Carr) | $0.31 |
| M1-27 | SHCS M5 × 0.8 × 12, black-oxide 18-8 stainless (McMaster 90348A019) | 5 | `Socket Head Cap Screw AM` |  | 18-8 stainless |  | Purchased (McMaster-Carr) | $1.59 |
| M1-28 | SHCS M5 × 0.8 × 65, partially threaded, 18-8 stainless (McMaster 91292A811) | 4 | `Socket Head Cap Screw AM M5x0.8x65` |  | 18-8 stainless |  | Purchased (McMaster-Carr) | $3.63 |
| | **Subtotal** | **53** | | | | | | **$58.43** |

### M2 Motor

Assembly `Modules/M2_Motor.SLDASM`, configuration as used by the top level: **Default**.

| ID | Item | Qty | Part file | Dwg | Material | Mass ea. (g) | Source / fabrication | Line cost (CAD) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| M2-01 | Pololu 25D metal gearmotor, 75:1, 12 V MP (#3230) | 1 | `25d-metal-gearmotor-75-99` |  | Purchased |  | Purchased (Pololu) | $41.93 |
| | **Subtotal** | **1** | | | | | | **$41.93** |

### M3 Range box (planetary)

Assembly `Modules/M3_RangeBox.SLDASM`, configuration as used by the top level: **H**.

| ID | Item | Qty | Part file | Dwg | Material | Mass ea. (g) | Source / fabrication | Line cost (CAD) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| M3-01 | Sun gear, 29T m1.25 | 1 | `Gear_m1.25_N29` | D-01 | PETG | 11.9 | 3D printed (FDM PETG) | $0.23 |
| M3-02 | Planet gear, 13T m1.25 | 3 | `Gear_m1.25_N13` | D-02 | PETG | 2.0 | 3D printed (FDM PETG) | $0.12 |
| M3-03 | Ring gear, internal 55T m1.25 | 1 | `Ring_m1.25_N55` | D-03 | PETG | 32.8 | 3D printed (FDM PETG) | $0.65 |
| M3-04 | Input dog (H range) | 1 | `v2_InDog` | D-05 | PETG | 6.4 | 3D printed (FDM PETG) | $0.13 |
| M3-05 | Low-range dog on carrier | 1 | `v2_LoDog` | D-06 | PETG | 43.9 | 3D printed (FDM PETG) | $0.86 |
| M3-06 | Range hub and mainshaft stub, 17T dog | 1 | `v2_RangeHub` | D-07 | PETG | 8.8 | 3D printed (FDM PETG) | $0.17 |
| M3-07 | Range shift sleeve, internal 17T | 1 | `v2_RangeSleeve` | D-08 | PETG | 88.1 | 3D printed (FDM PETG) | $1.73 |
| M3-08 | Module frame M3, range box | 1 | `M3 Structure` | D-41 | PETG | 44.7 | 3D printed (FDM PETG) | $0.88 |
| M3-09 | Bearing housing, 8 mm shaft | 1 | `8mm Ball Bearing Housing` | D-45 | PETG | 8.3 | 3D printed (FDM PETG) | $0.16 |
| M3-10 | 608 ball bearing, 8 × 22 × 7 (McMaster 5972K91 or generic 608-2RS) | 1 | `5972K91_Steel Ball Bearing` |  | Steel |  | Purchased (McMaster-Carr / generic) | $8.60 |
| M3-11 | Heat-set insert, M5 × 0.8, brass (McMaster 94459A775) | 2 | `94459A775_Heat-Set Inserts for Plastic` |  | Brass |  | Purchased (McMaster-Carr) | $0.76 |
| M3-12 | SHCS M5 × 0.8 × 12, black-oxide 18-8 stainless (McMaster 90348A019) | 4 | `Socket Head Cap Screw AM` |  | 18-8 stainless |  | Purchased (McMaster-Carr) | $1.27 |
| | **Subtotal** | **18** | | | | | | **$15.56** |

### M4 Front drive (mode clutch + chain)

Assembly `Modules/M4_FrontDrive.SLDASM`, configuration as used by the top level: **4WD**.

| ID | Item | Qty | Part file | Dwg | Material | Mass ea. (g) | Source / fabrication | Line cost (CAD) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| M4-01 | Mode hub, 20T dog on 14 mm tube (J3 slots) | 1 | `v2_ModeHub` | D-09 | PETG | 7.2 | 3D printed (FDM PETG) | $0.14 |
| M4-02 | Front dog on drive sprocket, 20T | 1 | `Dog_m1.25_N20` | D-10 | PETG | 1.7 | 3D printed (FDM PETG) | $0.03 |
| M4-03 | Mode shift sleeve (2WD/4WD), internal 20T | 1 | `Sleeve_m1.25_N20` | D-11 | PETG | 33.3 | 3D printed (FDM PETG) | $0.66 |
| M4-04 | Drive sprocket, #25 chain | 1 | `v2_Sprocket_Drive` | D-12 | PETG | 3.8 | 3D printed (FDM PETG) | $0.07 |
| M4-05 | Front output sprocket, #25 chain (J5) | 1 | `v2_Sprocket_Front` | D-13 | PETG | 12.8 | 3D printed (FDM PETG) | $0.25 |
| M4-06 | Mainshaft, 8 mm (J1, J2 slots) | 1 | `v2_M2M4_Shaft` | D-14 | PETG | 2.5 | 3D printed (FDM PETG) | $0.05 |
| M4-07 | Module frame M4, front drive | 1 | `M4 Structure` | D-42 | PETG | 81.3 | 3D printed (FDM PETG) | $1.60 |
| M4-08 | Bearing housing, 8 mm shaft | 3 | `8mm Ball Bearing Housing` | D-45 | PETG | 8.3 | 3D printed (FDM PETG) | $0.49 |
| M4-09 | Acrylic cover M4, front drive | 1 | `M4 Acrylic Cover` | D-48 | Acrylic (Medium-high impact) | 10.5 | Laser cut, 1/16 in clear acrylic, bent (D-48 nest) | $1.47 |
| M4-10 | 608 ball bearing, 8 × 22 × 7 (McMaster 5972K91 or generic 608-2RS) | 3 | `5972K91_Steel Ball Bearing` |  | Steel |  | Purchased (McMaster-Carr / generic) | $25.79 |
| M4-11 | ANSI #25 roller chain, roller link (McMaster 6261K106) | 20 | `6261K106_Adding Link for ANSI Number 25 Single Strand Roller Chain` |  | Steel |  | Purchased (McMaster-Carr) | $6.17 |
| M4-12 | ANSI #25 roller chain, pin link (McMaster 6261K108) | 20 | `6261K108_Connecting Link for ANSI Number 25 Single Strand Roller Chain` |  | Steel |  | Purchased (McMaster-Carr) | $6.17 |
| M4-13 | Nylon unthreaded spacer for M5 (McMaster 93657A263) | 2 | `93657A263_Nylon Unthreaded Spacer` |  | Nylon |  | Purchased (McMaster-Carr) | $5.68 |
| M4-14 | Heat-set insert, M5 × 0.8, brass (McMaster 94459A775) | 6 | `94459A775_Heat-Set Inserts for Plastic` |  | Brass |  | Purchased (McMaster-Carr) | $2.29 |
| M4-15 | SHCS M5 × 0.8 × 12, black-oxide 18-8 stainless (McMaster 90348A019) | 6 | `Socket Head Cap Screw AM` |  | 18-8 stainless |  | Purchased (McMaster-Carr) | $1.90 |
| M4-16 | SHCS M5 × 0.8 × 65, partially threaded, 18-8 stainless (McMaster 91292A811) | 2 | `Socket Head Cap Screw AM M5x0.8x65` |  | 18-8 stainless |  | Purchased (McMaster-Carr) | $1.81 |
| | **Subtotal** | **70** | | | | | | **$54.57** |

### M5 Centre diff + lock

Assembly `Modules/M5_CentreDiff.SLDASM`, configuration as used by the top level: **Locked**.

| ID | Item | Qty | Part file | Dwg | Material | Mass ea. (g) | Source / fabrication | Line cost (CAD) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| M5-01 | Centre diff side gear, rear output | 1 | `v2_CD_Side` | D-15 | PETG | 12.6 | 3D printed (FDM PETG) | $0.25 |
| M5-02 | Centre diff side gear, front output (J3 lugs) | 1 | `v2_CD_SideF` | D-16 | PETG | 15.5 | 3D printed (FDM PETG) | $0.30 |
| M5-03 | Centre diff spider gear | 2 | `v2_CD_Spider` | D-17 | PETG | 5.6 | 3D printed (FDM PETG) | $0.22 |
| M5-04 | Centre diff carrier (J2 tongue) | 1 | `v2_CD_Carrier` | D-18 | PETG | 24.5 | 3D printed (FDM PETG) | $0.48 |
| M5-05 | Centre diff lock dog | 1 | `v2_LockDog` | D-19 | PETG | 2.3 | 3D printed (FDM PETG) | $0.05 |
| M5-06 | Lock hub, rear output (J4 slot) | 1 | `v2_LockHub` | D-20 | PETG | 7.7 | 3D printed (FDM PETG) | $0.15 |
| M5-07 | Sleeve gear, involute flank | 1 | `v2_LockCollar` | D-21 | PETG | 33.3 | 3D printed (FDM PETG) | $0.66 |
| M5-08 | Centre diff cross pin | 2 | `Center Diff Attachment Pin` | D-22 | PETG | 1.8 | 3D printed (FDM PETG) | $0.07 |
| M5-09 | Module frame M5, centre diff | 1 | `M5 Structure` | D-43 | PETG | 49.0 | 3D printed (FDM PETG) | $0.96 |
| M5-10 | Bearing housing, 8 mm shaft | 1 | `8mm Ball Bearing Housing` | D-45 | PETG | 8.3 | 3D printed (FDM PETG) | $0.16 |
| M5-11 | Bearing housing, 15 mm | 1 | `15mm Ball Bearing Housing` | D-46 | PETG | 14.3 | 3D printed (FDM PETG) | $0.28 |
| M5-12 | Acrylic cover M5, centre diff | 1 | `M5 Acrylic Cover` | D-48 | Acrylic (Medium-high impact) | 15.3 | Laser cut, 1/16 in clear acrylic, bent (D-48 nest) | $1.47 |
| M5-13 | 6202 ball bearing, 15 × 35 × 11 (McMaster 5972K314) | 1 | `5972K314_Steel Ball Bearing` |  | Steel |  | Purchased (McMaster-Carr / generic) | $11.76 |
| M5-14 | 608 ball bearing, 8 × 22 × 7 (McMaster 5972K91 or generic 608-2RS) | 1 | `5972K91_Steel Ball Bearing` |  | Steel |  | Purchased (McMaster-Carr / generic) | $8.60 |
| M5-15 | Nylon unthreaded spacer for M5 (McMaster 93657A263) | 4 | `93657A263_Nylon Unthreaded Spacer` |  | Nylon |  | Purchased (McMaster-Carr) | $11.37 |
| M5-16 | Heat-set insert, M5 × 0.8, brass (McMaster 94459A775) | 4 | `94459A775_Heat-Set Inserts for Plastic` |  | Brass |  | Purchased (McMaster-Carr) | $1.53 |
| M5-17 | SHCS M5 × 0.8 × 12, black-oxide 18-8 stainless (McMaster 90348A019) | 2 | `Socket Head Cap Screw AM` |  | 18-8 stainless |  | Purchased (McMaster-Carr) | $0.63 |
| M5-18 | SHCS M5 × 0.8 × 65, partially threaded, 18-8 stainless (McMaster 91292A811) | 4 | `Socket Head Cap Screw AM M5x0.8x65` |  | 18-8 stainless |  | Purchased (McMaster-Carr) | $3.63 |
| | **Subtotal** | **30** | | | | | | **$42.57** |

### M6 Rear axle

Assembly `Modules/M6_RearAxle.SLDASM`, configuration as used by the top level: **Default**.

| ID | Item | Qty | Part file | Dwg | Material | Mass ea. (g) | Source / fabrication | Line cost (CAD) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| M6-01 | Axle diff pinion, straight bevel | 1 | `v2_FD_Pinion` | D-23 | PETG | 9.5 | 3D printed (FDM PETG) | $0.19 |
| M6-02 | Axle diff ring gear, straight bevel | 1 | `v2_FD_Ring` | D-24 | PETG | 40.6 | 3D printed (FDM PETG) | $0.80 |
| M6-03 | Axle diff side gear, straight bevel | 2 | `v2_AX_Side` | D-25 | PETG | 4.0 | 3D printed (FDM PETG) | $0.16 |
| M6-04 | Axle diff spider gear, straight bevel | 2 | `v2_AX_Spider` | D-26 | PETG | 1.7 | 3D printed (FDM PETG) | $0.07 |
| M6-05 | Axle diff cross pin | 1 | `Front and Rear Differential Pins` | D-27 | PETG | 3.0 | 3D printed (FDM PETG) | $0.06 |
| M6-06 | Rear driveshaft (J4 tongue) | 1 | `v2_RearDiff_Axle` | D-29 | PETG | 1.8 | 3D printed (FDM PETG) | $0.04 |
| M6-07 | Rear wheel, left | 1 | `v2_RearLeft_Wheel` | D-37 | PETG | 83.1 | 3D printed (FDM PETG) | $1.64 |
| M6-08 | Rear wheel, right | 1 | `v2_RearRight_Wheel` | D-37 (mirror) | PETG | 87.6 | 3D printed (FDM PETG) | $1.72 |
| M6-09 | Tyre, TPU | 2 | `Wheel Cover` | D-38 | TPU 95A | 64.4 | 3D printed (FDM TPU 95A) | $3.73 |
| M6-10 | Module frame M6, rear axle | 1 | `M6 Structure` | D-44 | PETG | 67.9 | 3D printed (FDM PETG) | $1.34 |
| M6-11 | Bearing housing, 8 mm shaft | 3 | `8mm Ball Bearing Housing` | D-45 | PETG | 8.3 | 3D printed (FDM PETG) | $0.49 |
| M6-12 | Acrylic cover M6, rear axle | 1 | `M6 Acrylic Cover` | D-48 | Acrylic (Medium-high impact) | 16.0 | Laser cut, 1/16 in clear acrylic, bent (D-48 nest) | $1.47 |
| M6-13 | 608 ball bearing, 8 × 22 × 7 (McMaster 5972K91 or generic 608-2RS) | 3 | `5972K91_Steel Ball Bearing` |  | Steel |  | Purchased (McMaster-Carr / generic) | $25.79 |
| M6-14 | Nylon unthreaded spacer for M5 (McMaster 93657A263) | 4 | `93657A263_Nylon Unthreaded Spacer` |  | Nylon |  | Purchased (McMaster-Carr) | $11.37 |
| M6-15 | Heat-set insert, M5 × 0.8, brass (McMaster 94459A775) | 6 | `94459A775_Heat-Set Inserts for Plastic` |  | Brass |  | Purchased (McMaster-Carr) | $2.29 |
| M6-16 | SHCS M5 × 0.8 × 12, black-oxide 18-8 stainless (McMaster 90348A019) | 6 | `Socket Head Cap Screw AM` |  | 18-8 stainless |  | Purchased (McMaster-Carr) | $1.90 |
| M6-17 | SHCS M5 × 0.8 × 65, partially threaded, 18-8 stainless (McMaster 91292A811) | 4 | `Socket Head Cap Screw AM M5x0.8x65` |  | 18-8 stainless |  | Purchased (McMaster-Carr) | $3.63 |
| | **Subtotal** | **40** | | | | | | **$56.69** |

## Consolidated buy list

| Item | Qty needed | Buy | Vendor | Price (USD) | Est. cost (CAD) |
| --- | --- | --- | --- | --- | --- |
| Pololu 25D metal gearmotor, 75:1, 12 V MP (#3230) | 1 | 1 motor | Pololu | US$29.95 | $41.93 |
| Heat-set insert, M5 × 0.8, brass (McMaster 94459A775) | 37 | 2 × pack of 25 (US$6.82 each) | McMaster-Carr | US$13.64 | $19.10 |
| Nylon unthreaded spacer, M5, 8 mm OD × 51 mm (McMaster 93657A263) | 14 | 14 × US$2.03 (10+ price) | McMaster-Carr | US$28.42 | $39.79 |
| 608 ball bearing, open, 8 × 22 × 7 (McMaster 5972K91) | 11 | 11 × US$6.14 | McMaster-Carr | US$67.54 | $94.56 |
| 6202 ball bearing, open, 15 × 35 × 11 (McMaster 5972K314) | 1 | 1 × US$8.40 | McMaster-Carr | US$8.40 | $11.76 |
| ANSI #25 roller chain (McMaster 6261K171) + connecting link (6261K108) | 40 pitches | 1 ft (48 pitches) US$6.33 + 1 link US$2.48 | McMaster-Carr | US$8.81 | $12.33 |
| Clear cast acrylic sheet, 6 × 12 × 1/16 in (McMaster 8560K178), all four covers | 1 | 1 sheet | McMaster-Carr | US$4.20 | $5.88 |
| SHCS M5 × 0.8 × 12, black-oxide 18-8 stainless (McMaster 90348A019) | 23 | 1 × pack of 50 | McMaster-Carr | US$11.33 | $15.86 |
| SHCS M5 × 0.8 × 65, partially threaded, 18-8 stainless (McMaster 91292A811) | 14 | 1 × pack of 25 | McMaster-Carr | US$16.20 | $22.68 |
| SHCS M3 × 0.5 × 25, zinc-flake alloy steel cl. 12.9 (McMaster 91274A111) | 1 | 1 × pack of 25 | McMaster-Carr | US$5.50 | $7.70 |
| Nylon-insert locknut M3 × 0.5, 18-8 stainless (McMaster 93625A100) | 1 | 1 × pack of 100 | McMaster-Carr | US$6.94 | $9.72 |
| **Total purchased** | | | | **US$200.93** | **$281.31** |

Notes:
- Prices checked on 2026-12-07; USD converted at 1.40 CAD/USD. Shipping, import duties and tax are not included.
- The McMaster 608 and 6202 bearings are open (unshielded). Generic 608-2RS sealed bearings sell in 10-packs for much less than McMaster, if the team will buy outside McMaster.
- The M5 × 65 and M3 × 25 screws are partially threaded; the M5 thread only has to reach the heat-set insert, and the M3 is the steering pivot, where the plain shank is the bearing surface.
- Each M5 heat-set insert takes one M5 screw: 37 inserts = 23 × M5×12 + 14 × M5×65.

## Not modelled yet
Items from the 11-16 rough BOM that have no part in the CAD, so they are **not** in the total above:
- Power supply and speed control / switch (IN-05, IN-06; about $24, or run from a lab bench supply).
- Shift forks, rails and detents for the range, mode and lock sleeves (TC-13, CD-06).
- Planet pins (Ø3 dowels): the three planets have no pins in the CAD.
- Every shaft in the CAD is a printed part (mainshaft `v2_M2M4_Shaft`, driveshafts, half-shafts, cross pins). Steel Ø8 stock would add about $16 if you switch.
