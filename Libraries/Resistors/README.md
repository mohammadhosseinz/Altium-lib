# Resistors

## Axial resistors

TechRobot includes 121 E24 values from 10 ohms to 1 megohm inclusive. [Resistors.SchLib](../../R_Resistors/Resistors.SchLib) supplies the eight original values. [Axial_E24.SchLib](Axial_E24.SchLib) supplies the other 113.

Both libraries use value-specific axial footprints in [Resistors.PcbLib](../../R_Resistors/Resistors.PcbLib). The lead spacing is 10.16 mm and the nominal body measures 6.3 mm by 2.5 mm. See the [pin map](Pin_Mapping.csv).

The new symbols specify 1% tolerance. For example, R_2K2 denotes 2.2 kilohms. Select a manufacturer part and check power rating, temperature coefficient, body size and lead diameter before ordering. Each model uses three digits, a multiplier and a brown 1% band. R_10K retains the footprint ID RES1016-630X250.

Altium Designer 26.10.1 compiled the combined project. All 121 axial entries reference the shared footprint. Physical fit remains unverified.

## Surface-mount resistors

Each chip library covers the same 121 values from 10 ohms to 1 megohm at 1% nominal tolerance. Search for R_4K7_0805 to place a 4.7 kilohm resistor in an 0805 package. The package suffix uses imperial sizing.

| Source | Metric | Footprint | Pad size (mm) | Pad centers X (mm) |
| --- | --- | --- | --- | --- |
| [0603](Chip_0603.SchLib) | 1608 | RES_0603 | 0.8 x 0.95 | +/-0.825 |
| [0805](Chip_0805.SchLib) | 2012 | RES_0805 | 1.025 x 1.4 | +/-0.9125 |
| [1206](Chip_1206.SchLib) | 3216 | RES_1206 | 1.125 x 1.75 | +/-1.4625 |

[Chip_R.PcbLib](Chip_R.PcbLib) uses two rectangular top copper pads, centered on Y = 0 with pad 1 on the left. The nominal pad dimensions and centers come from the KiCad 10 Resistor_SMD footprints R_0603_1608Metric, R_0805_2012Metric and R_1206_3216Metric. Corner geometry differs. See the [chip pin map](Chip_Pin_Mapping.csv).

These footprints are drafts. Embedded STEP models represent nominal package geometry. The footprint height is an estimate based on STEP coordinates. Confirm the selected part's land pattern, power rating, height, paste and mask openings before production.
