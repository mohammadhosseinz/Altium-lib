# TechRobot Altium Library

[TechRobot.LibPkg](TechRobot.LibPkg) contains 1,169 schematic components across thirteen categories. The [axial and chip resistor series](Libraries/Resistors/README.md) covers E24 values from 10 Ω through 1 MΩ.

## Release candidate 1.1.0-rc.2 (2026-12-31)

For course use, install only TechRobot-Essential.IntLib. The full edition includes the same selections. The [validation notes](docs/VALIDATION.md) explain what has been tested. Open the [BOM catalog](docs/BOM_CATALOG.csv) as text to preserve package codes. Generic values need a specific orderable part before purchase.

## Editions

| Edition | Components | Project |
| --- | ---: | --- |
| Complete | 1,169 | [TechRobot.LibPkg](TechRobot.LibPkg) |
| Essential | 274 | [TechRobot-Essential.LibPkg](TechRobot-Essential.LibPkg) |
| Tracky v1.0.0 | 19 | [Frozen release](https://github.com/mohammadhosseinz/Altium-lib/releases/tag/Tracky_v1) |

Essential includes the previous 221 symbols and all 53 additions in this release candidate. Filter the [catalog](LIBRARY_INDEX.csv) to Essential for the course selection. Complete includes both Essential and Extended rows. Install one general edition at a time to avoid duplicate IDs. Use the same build procedure for either project.

## Design conventions

IEEE Std 315-1975 is the symbol reference for new schematic work. Fixed resistors use a zigzag. Names, colors and BOM fields follow [project conventions](docs/CONVENTIONS.md). No library-wide certification is claimed.

## Tracky v1.0.0

Use the [Tracky release](https://github.com/mohammadhosseinz/Altium-lib/releases/tag/Tracky_v1) for the frozen 19-component library. Install Tracky.IntLib or extract Tracky-source.zip and open Tracky.LibPkg. GitHub’s automatic archives contain the base repository.

## Component families

[Resistors](Libraries/Resistors/README.md) · [Capacitors](Libraries/Capacitors/README.md) · [Diodes](Diodes/README.md) · [LEDs](LEDs/README.md) · [Connectors](Connectors/README.md)


### Connectors

Complete includes 360 connectors. The [original three](Connectors/README.md) and 61 of the [357 additional patterns](Libraries/Connectors/Packages.csv) are in Essential. Search for `J_HDR_1x02_P254` for a two-pin 2.54 mm header or `J_JST_XH_1x02_P250` for a two-pin 2.50 mm XH connector.

The additions include 136 headers, 136 sockets, 40 JST connectors and 45 terminal blocks. The [pin map](Libraries/Connectors/Pin_Mapping.csv) lists pad centers, dimensions and drill sizes in millimeters. All 8,009 pin and pad pairs were checked against this map. The new patterns include embedded STEP models. Check pin 1, mating direction, finished hole size and body clearance against the actual part before fabrication.

### Engineering and lab components

| New family | Added | Search example |
| --- | ---: | --- |
| Microcontrollers, interface ICs, amplifiers, comparator and timer | 9 | U_STM32F103C8Tx_LQFP48, U_ATmega328P-P_DIP28, U_NE555P_DIP8 |
| Switching and linear regulators | 7 | U_LM2596T-5_TO220_5, U_AMS1117-3p3_SOT223 |
| MOSFETs | 4 | Q_AO3400A_SOT23 |
| Optocoupler, temperature sensor and wireless module | 3 | U_PC817_DIP4, U_DS18B20_TO92, U_ESP-12E_ESP12 |
| Plated mounting holes and loop test point | 6 | H_M3_3p2mm, TP_Loop_Loop_D1 |
| Fuse and unidirectional TVS diodes | 6 | F_Fuse_Fuse1206, D_SMBJ12A_SMB |
| Inductors and ferrite beads | 12 | L_1uH_L0805 |
| Crystals and buzzer | 6 | Y_16MHz_HC49U, BZ_Buzzer_D12P76 |

Connect both AMS1117 output pins (2 and tab 4) to the same output net. Keep copper clear of the ESP-12E antenna according to the module drawing. The footprint does not enforce that clearance. Plated mounting holes are electrical pads and do not include mounting hardware.

### Diodes, LEDs, transistors, regulators and switches

Both editions include these 81 additions. In **Components**, clear the search box, select your installed edition and search by Design Item ID.

| Family | Added | Example ID | Pin order |
| --- | ---: | --- | --- |
| Signal, rectifier, Schottky and Zener diodes | 25 | `D_1N4007_DO41_P1016` | 1 K, 2 A |
| Six LED colors in five packages | 30 | `LED_Green_0805` | 1 K, 2 A |
| BC546 through BC550 and BC556 through BC560 | 10 | `Q_BC547_TO92_CBE` | 1 C, 2 B, 3 E |
| L78 positive regulators | 9 | `U_L7805_TO220` | 1 IN, 2 GND, 3 OUT |
| Normally open 6 mm push buttons | 7 | `SW_Push_6mm_H4p3` | Two pads per contact |

The [pin map](Libraries/Devices/Pin_Mapping.csv) lists 467 physical pad assignments across 66 footprints. For a switch, pads with the same number are internally connected. Use contacts 1 and 2 for opposite sides of the circuit.

These are draft patterns with embedded STEP models. Pad positions and sizes use local KiCad 10 footprint references with rectangular SMD lands and simplified outlines. Check lead order, polarity, body clearance and the actual manufacturer drawing before fabrication. The L78 supply pins use Power. Altium ERC cannot distinguish supply input from supply output using this type alone. The compiled sources and pad map were checked digitally. A schematic-to-PCB placement test and physical fit checks remain open.

## Library catalog

| Module | Description | Package | Documentation |
| --- | --- | --- | --- |
| **ESP32 Type-C 30-pin** | USB-C / CH340 development board; 15 pins per side | SchLib · PcbLib · LibPkg · STEP | [English](ESP32_TypeC_30P/ESP32_TypeC_30P/README.md) · [فارسی](ESP32_TypeC_30P/ESP32_TypeC_30P/README_FA.md) |
| **DRV8833** | 12-pin motor driver module | SchLib · PcbLib · LibPkg · STEP | [English](DRV8833/DRV8833_Altium/README.md) · [فارسی](DRV8833/DRV8833_Altium/README_FA.md) |
| **MINI-360** | Four-terminal buck converter; supplied HW-187 model variant | SchLib · PcbLib · LibPkg · embedded STEP | [English](MINI_360/MINI_360_Altium/README.md) · [فارسی](MINI_360/MINI_360_Altium/README_FA.md) |
| **HC-SR04** | Four-pin ultrasonic module; vertical mounting with right-angle header | SchLib · PcbLib · LibPkg · embedded STEP | [English](SRF04/HC_SR04_Altium/README.md) · [فارسی](SRF04/HC_SR04_Altium/README_FA.md) |

Each package includes its pin map and preview images. The [CSV index](LIBRARY_INDEX.csv) provides machine-readable paths. The existing `SRF04` folder contains the **HC-SR04** package; this is a four-pin module.

## 3D gallery

| ESP32 Type-C 30-pin | DRV8833 |
| --- | --- |
| [![ESP32 with headers](ESP32_TypeC_30P/ESP32_TypeC_30P/3D/Preview_with_headers.png)](ESP32_TypeC_30P/ESP32_TypeC_30P/README.md) | [![DRV8833 model A](DRV8833/DRV8833_Altium/3D/Preview_A.png)](DRV8833/DRV8833_Altium/README.md) |

| MINI-360 | HC-SR04 |
| --- | --- |
| [![MINI-360 supplied HW-187 model](MINI_360/MINI_360_Altium/3D/Preview.png)](MINI_360/MINI_360_Altium/README.md) | [![HC-SR04 vertical mounting](SRF04/HC_SR04_Altium/3D/Preview.png)](SRF04/HC_SR04_Altium/README.md) |

These are CAD previews. ESP32, DRV8833 and HC-SR04 renders use illustrative materials; MINI-360 uses the unmodified supplied preview. Click an image for model details and alternative variants.

## Symbol and footprint previews

| Module | Preview |
| --- | --- |
| [ESP32 Type-C 30-pin](ESP32_TypeC_30P/ESP32_TypeC_30P/README.md) | [Combined symbol and footprint](ESP32_TypeC_30P/ESP32_TypeC_30P/Preview.png) |
| [DRV8833](DRV8833/DRV8833_Altium/README.md) | [Symbol](DRV8833/DRV8833_Altium/Symbol_Preview.png) · [Footprint](DRV8833/DRV8833_Altium/Footprint_Preview.png) |
| [MINI-360](MINI_360/MINI_360_Altium/README.md) | [Symbol](MINI_360/MINI_360_Altium/Symbol_Preview.png) · [Footprint](MINI_360/MINI_360_Altium/Footprint_Preview.png) |
| [HC-SR04](SRF04/HC_SR04_Altium/README.md) | [Symbol](SRF04/HC_SR04_Altium/Symbol_Preview.png) · [Footprint](SRF04/HC_SR04_Altium/Footprint_Preview.png) |

Each library guide embeds these previews and explains pin orientation, dimensions and mounting. The images are library previews, not Altium Designer screenshots.

## Getting started

### Install the library

For the course, open only `TechRobot-Essential.IntLib` and choose **Install Library**. For the full catalog, use `TechRobot.IntLib` instead. If you already have the compiled file, skip the build step.

To build from source, open `TechRobot-Essential.LibPkg` or `TechRobot.LibPkg` in Altium Designer. In the Projects panel, right-click the project and choose **Compile Integrated Library**. Open the matching IntLib under Project Outputs for the selected project and choose **Install Library** if prompted.

### Browse by category

1. Open **Panels > Components** and select the installed library. Clear any active search.
2. Right-click a column heading and enable **Enable Columns Grouping**. Open **Select Columns** and use the eye icons to show Category, Subcategory, Mounting, Package and Value. Confirm with **OK**.
3. Drag **Category**, **Subcategory**, **Mounting** and **Package** onto the grouping bar in that order. Keep **Value** in the table.
4. Expand **Passives > Resistors > SMD > 0805** or search for R_10K_0805. The axial equivalent retains its original ID, R_10K.

The four-level view was tested on TechRobot.IntLib in Altium Designer 26.10.1. Grouping is a local panel setting. Configure it for each library as needed. The categories are Audio, Connectors, ICs, Mechanical, Modules, Optoelectronics, Passives, Power, Protection, Semiconductors, Sensors, Switches and Timing.

### Place a component

Expand **Passives > Resistors > THT > Axial**, select `R_4K7` (4.7 kΩ) and click **Place**. Click on the schematic and press **Esc** to finish. In a PCB project, annotate the schematic and choose **Design → Update PCB Document**. Review the changes before executing them. Verify the footprint `AX_4K7_P1016` and press **3** in the PCB editor to inspect the model.

For modules, search by **Design Item ID** using `ESP32_TYPEC_CH340_30P`, `DRV8833_MODULE`, `MINI_360_MODULE` or `HC_SR04_MODULE`.

## 3D models

![Sample placement rendered with the embedded STEP models](docs/TechRobot_3D.png)

KiCad render of a demonstration layout using the embedded STEP files. Lighting and color presentation vary in Altium. Review footprint updates before applying an ECO.

Complete contains 563 modeled footprints out of 568. Essential contains 159 out of 164. The five plated holes intentionally have no STEP bodies. After installing the updated IntLib, place a fresh component and press **3** in the PCB editor. Existing placed components may retain older footprints.

The JST VH models include tapered posts and molded ribs. Metal, resin and ceramic finishes are illustrative. Radial capacitor models are shifted to center their leads on the pads. Each LED color uses its own lens model. All 121 axial values have five-band 1% markings. See [model sources and exceptions](THIRD_PARTY_NOTICES.md).

Compiled footprint links and compressed model data were checked for both editions. Check mating clearance, orientation and height against the selected part. The new height values are derived from STEP coordinates and are estimates. Check the manufacturer maximum dimensions before using height rules.

## Verification

Altium Designer 26.10.1 compiled 1,169 components in Complete and 274 in Essential. Complete contains 121 references per chip resistor footprint. Chip footprints include embedded STEP models and await board testing. Check pin order, spacing, hole diameter and mounting clearance against your hardware before fabrication.

**MINI-360:** The HW-187 model has 1.2 mm bores on a 16.4 × 10.4 mm pattern. The Tracky drill file specifies 1.0 mm holes at the same nominal spacing. Check the actual posts and finished board holes before ordering.

| Module | Completed checks | Remaining checks |
| --- | --- | --- |
| ESP32 Type-C 30-pin | Pin/pad mapping and file structure | Hardware measurements |
| DRV8833 | Pin/pad mapping and file structure | Hardware measurements |
| MINI-360 | Pin/pad mapping and STEP hole alignment | Hardware measurements; supplied model is 18 × 12 mm versus supplier's 17 × 11 mm |
| HC-SR04 | Pin/pad mapping, saved model transform, STEP header/pad alignment and embedded model identity | Hardware measurements and STEP pin function orientation |

Details and verification limits are recorded in each library guide and available `Verification.json` files.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) and the [new-library guide](docs/ADD_NEW_LIBRARY.md). Keep each module in its own folder, provide an English README with previews, and register it in [LIBRARY_INDEX.csv](LIBRARY_INDEX.csv). Existing folder paths remain stable.

## License and asset sources

Original contributions use the [MIT license](LICENSE). Supplied third-party assets have separate, undocumented redistribution terms; their available source information is recorded in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
