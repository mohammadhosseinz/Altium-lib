# Altium module libraries

Editable Altium Designer libraries for development boards and modules, with schematic symbols, PCB footprints, STEP models, pin maps and previews.

## Tracky components

[Resistors](R_Resistors/README.md) · [Capacitors](C_Capacitors/README.md) · [Diodes](Diodes/README.md) · [LEDs](LEDs/README.md) · [Connectors](Connectors/README.md)

[Altium-Lib.LibPkg](Altium-Lib.LibPkg) combines 19 symbols and 12 footprints in one integrated library. See [Getting started](#getting-started) for installation and placement.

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

- **If you have [Altium-Lib.IntLib](Project%20Outputs%20for%20Altium-Lib/Altium-Lib.IntLib)**, keep it in a permanent folder. In Altium Designer, choose **File → Open**, select the file and choose **Install Library** if prompted.
- **If you want to rebuild from source**, extract it first. Open [Altium-Lib.LibPkg](Altium-Lib.LibPkg), right-click the project in **Projects** and choose **Compile Integrated Library**. The output is `Project Outputs for Altium-Lib/Altium-Lib.IntLib`. If it does not appear in **Components**, install it as described above.

### Browse by category

1. Open a schematic and choose **Panels → Components**. Select `Altium-Lib.IntLib` and clear any filters. The list should show **19 components**.
2. Right-click **Design Item ID** and select **Enable Columns Grouping**. Right-click the header again, choose **Select Columns…**, click the eye beside **Category** and confirm with **OK**.
3. Drag the **Category** column header onto the grouping bar above the list. Expand a group using the arrow beside its name.

The seven groups are Capacitors, Connectors, Diodes, LEDs, Modules, Resistors and Sensors. Grouping is a local panel setting. Repeat these steps on each computer.

### Place a component

Expand **Resistors**, select `R_4K7` (4.7 kΩ) and click **Place**. Click on the schematic and press **Esc** to finish. In a PCB project, annotate the schematic and choose **Design → Update PCB Document**. Review the changes before executing them. Verify the footprint `RES1016-630X250` and press **3** in the PCB editor to inspect the model.

For modules, search by **Design Item ID** using `ESP32_TYPEC_CH340_30P`, `DRV8833_MODULE`, `MINI_360_MODULE` or `HC_SR04_MODULE`.

## Verification

Altium Designer 26.10.1 displayed all 19 components in seven groups. Check pin order, spacing, hole diameter and mounting clearance against your hardware before fabrication.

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
