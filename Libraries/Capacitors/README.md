# Capacitors

Browse **Passives > Capacitors > Mounting > Package**. Use Type to distinguish Ceramic from Electrolytic. Search by Value or Design Item ID. For example, C_100nF_50V_0805 is a ceramic chip and C_100uF_10V_D6p3H5p4 is a polarized aluminum can.

| Technology | Mounting | Complete | Essential |
| --- | --- | ---: | ---: |
| Ceramic | THT | 34 | 10 |
| Ceramic | SMD | 113 | 14 |
| Electrolytic | THT | 21 | 9 |
| Electrolytic | SMD | 17 | 5 |

Both editions include the [original two symbols](../../C_Capacitors/README.md) and [36 common additions](Cap_Essential.SchLib). Complete also includes [147 additional variants](Cap_Extended.SchLib). The [catalog](../../LIBRARY_INDEX.csv) lists every combination. Voltage in each new design ID is a nominal selection target. Values and ratings are not verified manufacturer offerings.

## Package guide

D denotes diameter, P lead pitch and H height in millimeters. The letter p in a design ID represents a decimal point. On polarized parts pad 1 is positive. Confirm polarity against the actual part before assembly.

| Package | Pad centers X (mm) | Pad X by Y (mm) | Drill (mm) |
| --- | ---: | --- | ---: |
| 0603 | ±0.775 | 0.90 by 0.95 | — |
| 0805 | ±0.95 | 1.00 by 1.45 | — |
| 1206 | ±1.475 | 1.15 by 1.8 | — |
| D5H5.4 | ±2.2 | 3.0 by 1.6 | — |
| D6.3H5.4 | ±2.8 | 3.5 by 1.6 | — |
| D8H10.5 | ±3.7 | 4.4 by 2.5 | — |
| D10H10.5 | ±4.2 | 4.4 by 2.5 | — |
| D5P2 | ±1.0 | 1.4 by 1.4 | 0.8 |
| D6.3P2.5 | ±1.25 | 1.6 by 1.6 | 0.8 |
| D10P5 | ±2.5 | 2.0 by 2.0 | 1.0 |

The [ten new footprints](Cap_Packages.PcbLib) include embedded STEP models. SMD centers and dimensions follow the corresponding KiCad 10 Capacitor_SMD C and CP_Elec patterns with rectangular pads here. The other two patterns reuse the original radial library. See the [pin map](Pin_Mapping.csv) for the 183 additions.

Altium Designer 26.10.1 compiled both editions. The catalog and footprint references were checked against both outputs. Before fabrication, select a manufacturer part and check body and lead dimensions, land pattern, mask, paste, clearance, voltage and tolerance. Check effective capacitance under bias for ceramic parts and ripple current and ESR for electrolytics.
