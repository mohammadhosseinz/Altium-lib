# Changelog

## 1.1.0-rc.2 (2026-12-31)

- Added six LED colors in five packages and five-band markings for all 121 axial values. Updated contacts, housings and JST VH details. The 145 new footprint variants reuse identical 2D geometry. Existing placed parts may require a library update.

## 1.1.0-rc.1 (2026-12-31)

- Added 53 components, 24 footprints and 19 STEP bodies to both TechRobot editions. Five plated holes have no physical body.
- Added an internal BOM catalog, source and build checks, and a temporary PCB pad test with an intentional short as a control.
- Set assembly and courtyard drawings on 411 generated patterns. Height values are estimates for the 406 modeled patterns. The original 12 footprints and frozen Tracky archive remain separate.
- Added selected pin types and procurement fields. See [validation notes](docs/VALIDATION.md).

### Earlier development

- Embedded STEP bodies in 387 more footprints used by 947 catalog entries. Verified model links in both compiled editions.

- Added 81 devices and 17 shared footprints to both editions. Complete now has 1,116 components and Essential has 221. Verified the embedded device libraries and 195 pad assignments.

- Added 357 connector patterns, including 61 in Essential. Rebuilt and verified Complete (1,035 components) and Essential (140 components).

- Added 183 capacitor variants and ten footprints. This brought Complete to 678 components and Essential to 79.

- Added TechRobot.LibPkg with 495 components. The 476 additions include 113 axial and 363 chip resistors across three new footprints. Tracky v1.0.0 remains separate.

- Combined 19 symbols and 12 footprints in Altium-Lib.IntLib. Verified seven Category groups in Altium Designer 26.10.1 and documented installation, grouping and placement.

- Added HC-SR04 editable SchLib/PcbLib and LibPkg with an embedded supplied STEP, vertical right-angle-header mounting, four-pin map, saved binary/model alignment checks, previews and English/Persian guides.
- Registered HC-SR04 in the CSV index and documented the provenance of the supplied STEP/IntLib; preserved the existing SRF04 folder.
- Reformatted the root README into a consistent four-module catalog, 3D gallery, preview links and verification table.
- Added MINI-360 four-pin SchLib/PcbLib and LibPkg with embedded supplied HW-187 STEP, pin map, binary readback/model alignment checks, previews, and English/Persian documentation.
- Registered MINI-360 in the library index and root README; documented the model/supplier size and controller variant discrepancies and supplied asset provenance.
- Added repository-level documentation for public use.
- Added contribution guidance and a checklist for future Altium libraries.
- Added Git attributes and ignore rules for Altium/CAD workflows.
- Added a machine-readable library index.
- Added English library documentation and embedded symbol/footprint previews.
- Documented the unresolved provenance and permissions of supplied STEP assets.
- Added 3D CAD preview renders for all four supplied STEP model variants.
