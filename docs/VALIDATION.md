# TechRobot 1.1.0-rc.2 validation | 2026-12-31

These local builds are candidates for the course. Tracky v1.0.0 remains frozen.

| Edition | Symbols | Footprints | STEP bodies linked to footprints | Plated mounting holes |
| --- | ---: | ---: | ---: | ---: |
| Complete | 1,169 | 568 | 563 | 5 |
| Essential | 274 | 164 | 159 | 5 |

## Repeat the checks

Compile both LibPkg projects in Altium Designer on Windows. From the repository root run the following command using Python 3.11 or later and KiCad 10.

    python tools/check_library.py --board --bom

The default check uses the Windows structured storage API and the Python standard library. Use --source-only to check sources before building. The --bom option regenerates [BOM_CATALOG.csv](BOM_CATALOG.csv). The --board option creates a temporary KiCad board from the actual Altium pad records and removes it after testing. It uses kicad-cli on PATH or the default Windows KiCad 10 location.

## Recorded checks

- The source audit found 1,169 distinct design IDs and internal part numbers. It checked the required catalog fields, footprint references, symbol pin sets, 8,621 physical pads, drill sizes and the supplied mapping tables.
- Both IntLib cross-reference tables matched their selections. The embedded schematic and PCB libraries matched their source files byte for byte, including the two smaller resistor sources used by Essential. Embedded STEP streams were extracted and checked for their file marker.
- All 436 generated footprints have rectangular envelopes on Mechanical 14 and assembly references on Mechanical 15. The assembly drawings use fabrication outlines where available and a clearance outline as fallback. The check verifies that the envelopes close and contain the pads. It caught an incomplete HC-49/U envelope. Arc handling was corrected before the final build.
- The KiCad test used one instance per footprint, rectangular copper bounds, distinct nets per pad number and nominal drilled holes. It reported zero error-level violations. An intentional short in a separate run triggered the expected error. This test excludes routing, native Altium rules, exact mask and paste artwork, and 3D collisions.

## Purchasing and release limits

The catalog lists alternatives and generic selections. It is not a project purchase order. Choose a specific manufacturer and ordering code before buying. The original C_100nF_50V record carries the inherited status Obsolete. Generic resistor references are internal labels. Status and manufacturer information from older libraries have not been independently requalified. Confirm variant, lead order and voltage ratings. Imported pin names and role mappings use KiCad 10 symbol references. Verify active-low functions and supply pins against the device datasheet.

The STEP coordinate heights are provisional. The five holes have no installed hardware. Axial variants retain the layer conventions of their original footprint. All 568 footprint records matched their source 2D primitives after excluding the name and model body. The demonstration render covers selected models only. No library-wide IPC certification is claimed. Check silkscreen, solder mask, paste, antenna keepouts, board-edge access and 3D clearances with the intended components and fabricator.

For a native release test, place U_NE555P_DIP8, R_10K_0805, C_100nF_50V_0805, LED_Green_0805 and J_HDR_1x02_P254 on a new schematic, annotate, review ERC, transfer to PCB and review the ECO. Route a test circuit, run the target board rules, inspect the polarity and 3D view, and check a 1:1 print with actual parts. These native and physical tests are outstanding.

## Local build fingerprints

SHA-256 hashes identify these particular binaries. A fresh compile may produce different hashes.

- TechRobot-Essential.IntLib `288cfe6beaeb693d16a05652f14535ca3d705592b129ca314957bcb8ca63664b`
- TechRobot.IntLib `3af2da04f2d90802acb4ce6a74d6ec92804bf38d5339b00da3da3587e6a80d2f`
