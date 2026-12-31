# Third-party asset provenance

The repository contains supplied STEP models. Their redistribution terms have not been established from the files in this checkout. Confirm permission before publishing the repository or distributing compiled libraries with embedded models.

| Asset | Information visible in the file | Redistribution terms |
| --- | --- | --- |
| `DRV8833/DRV8833_Altium/3D/Modulo_DRV8833_A.stp` and `Modulo_DRV8833_B.stp` | STEP header names Juan Manuel Dominici as author; generated with Solid Edge | Not documented |
| `ESP32_TypeC_30P/ESP32_TypeC_30P/3D/ESP32_TypeC_30P_with_headers.step` and `ESP32_TypeC_30P_without_headers.step` | STEP header identifies FreeCAD / Open CASCADE and `esp32_wroom_32D_kitV1`; no author is named | Not documented |
| `MINI_360/MINI_360_Altium/3D/MINI_360_HW187.step`, `Preview.png`, `Top_Reference.png`, and `Bottom_Reference.png` | Supplied in `mini-360-mp2307-1.snapshot.5.zip`; original STEP name `MIni - 360.step`; ST-DEVELOPER v18 / Autodesk Translation Framework, exported 2019-10-29; author and organization blank; underside marked HW-187. Included PNGs are unmodified supplied CAD previews | Not documented |
| `SRF04/HC_SR04_Altium/3D/HC_SR04.step` and its embedded PcbLib payload | User-supplied `HC-SR04--3DModel-STEP-1.STEP`, copied without modification; SolidWorks 2017 / SwSTEP 2.0, exported 2020-03-15; author and organization blank. `3D/Preview.png` is a generated CAD render | Not documented |
| Supplied `HC-SR04.IntLib` (reference only, excluded from version control) | User attachment; symbol `HC-SR04`, footprint `XCVR_HC-SR04`, four pins and 2.54 mm pitch. New sources preserve numbering and pitch, change TRIG/ECHO types to Input/Output, and author a vertical footprint with the supplied STEP. Source URL and author not supplied | Not documented |

The footprint files include embedded STEP geometry, so their distribution also depends on the status of the corresponding models. The [MIT license](LICENSE) does not establish rights to third-party assets whose permissions are unknown.

## Tracky components

The five component families and eight embedded models come from the supplied Tracky1 libraries. The 1N5822 symbol retains Altium Content Vault source attribution. Redistribution terms for these sources and models are unverified. Confirm permissions before publishing.

## Embedded package models added in December 2026

The [KiCad 3D library](https://gitlab.com/kicad/libraries/kicad-packages3D) supplied STEP geometry for the generated libraries. TechRobot adjusted color assignments for the 1.1.0-rc.2 preview, with six lens variants per LED package. Adapted KiCad models retain the original library terms. Credit goes to the KiCad library contributors and individual authors named in the embedded STEP headers. See the [KiCad library license and exception](https://www.kicad.org/libraries/license/) and [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

- Connectors use the reference names in [Packages.csv](Libraries/Connectors/Packages.csv). The nine JST VH top-entry models are original simplified envelopes based on the [VH drawing, page 3](https://media.digikey.com/pdf/Data%20Sheets/JST%20PDFs/eVH.doc.pdf). They omit latch details and the mating plug.
- Devices use the reference column in [Pin_Mapping.csv](Libraries/Devices/Pin_Mapping.csv). TechRobot adapted the KiCad StepUp SW_PUSH_6mm_H8mm model for TR_6mm_H8p5 by raising the actuator top 0.5 mm. This adaptation is provided under CC BY-SA 4.0.
- Chip resistors and capacitors use the corresponding R and C 0603, 0805 and 1206 Metric models. Aluminum capacitors use CP_Elec 5x5.4, 6.3x5.4, 8x10.5 and 10x10.5 and CP_Radial D5.0 P2.00, D6.3 P2.50 and D10.0 P5.00 (mm).

## Device additions in 1.1.0-rc.1

The additional land patterns, fabrication outlines and pin assignments use the KiCad 10 [footprint](https://gitlab.com/kicad/libraries/kicad-footprints) and [symbol](https://gitlab.com/kicad/libraries/kicad-symbols) libraries as references. Credit goes to the KiCad library contributors under the library terms above. The Altium patterns use simplified pads, rectangular courtyard envelopes and new drawings. The 19 additional STEP files use KiCad geometry with selected color changes. Axial models use the original supplied resistor geometry with rebuilt coating segments and value-dependent bands. Original third-party redistribution caveats still apply. The device pin map records each footprint reference.
