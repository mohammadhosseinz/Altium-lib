# TechRobot component conventions

## Symbols

Use IEEE Std 315-1975 as the graphical reference where applicable. Draw fixed resistors as zigzags. Distinguish polarized capacitors and mark diode cathodes. For modules, group pins by function and document the physical order separately. Keep pin numbers consistent with the physical pads.

Project defaults are a 100 mil connection grid for new designs, visible designator and value, and hidden procurement fields. Preserve connection points on existing symbols. These layout choices are local conventions.

## Catalog and BOM

Keep design IDs stable. Encode axial resistance with R, K or M as the decimal marker. Use a distinct suffix for incompatible packages. Store nominal value, tolerance, footprint, category and internal part number separately. Use the manufacturer part number field only for an identified orderable device. Leave unknown ratings blank.

## Review

1. Check symbol polarity, electrical pin types and pin-to-pad mapping against the device documentation.
2. Compare pad dimensions, drills, origin, orientation and 3D geometry with the manufacturer drawing. Record any applicable IPC document and revision when used.
3. Compile TechRobot.LibPkg. Place the part on a schematic, update a test PCB and inspect the footprint and BOM.
4. Record completed checks in the catalog. Keep physical fit and electrical testing separate from compilation. Document asset sources and redistribution permissions before release.

## Component browser

Every symbol has Category, Subcategory, Mounting, Package, Type, Value and Edition. Use THT or SMD in Mounting and keep assembly details in Mounting Notes. Preserve leading zeros in package codes by importing the CSV as text. Use a single case for resistor values such as 10K. The design_id column matches Altium's Design Item ID.

Complete includes both Essential and Extended entries. Essential shares the original 19 symbols with Complete. The two Basic libraries under Libraries/Essential contain the selected extra axial and 0805 symbols. Keep those subsets synchronized with their parent libraries when revising a selected part. Use the frozen project archive for Tracky builds.
