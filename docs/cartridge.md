# Pocket Cartridge guide

Pocket Pal is a proposed host for the LAB Pocket Cartridge. The cartridge uses the outline of a full-size SD card, nominally 32 × 24 × 2.1 mm. For the first Pal prototype, an ordinary writable SDHC card can carry the pet. The slot has to fit the full-size card and leave a finger grip when the card is seated. [Cartridge project](https://github.com/rustyameadows/LAB-Pocket-Cartridge) · [Mechanical interface drawing and dimensions](https://github.com/rustyameadows/LAB-Pocket-Cartridge/blob/121c195a1fd701cbc5e7bc5e7b9a69ef8d188bcf/spec/physical.md)

## Try the Pip example

The technical links below point to a **Version 0 alpha** at a fixed revision. It is the design reference for the proposed prototype. [Version 0 draft](https://github.com/rustyameadows/LAB-Pocket-Cartridge/blob/121c195a1fd701cbc5e7bc5e7b9a69ef8d188bcf/spec/README.md)

1. Start with a full-size 4–32 GB SDHC card with a single FAT32 volume. Copy the example’s `LAB` and `DATA` directories to the card root. [Pip example files](https://github.com/rustyameadows/LAB-Pocket-Cartridge/tree/121c195a1fd701cbc5e7bc5e7b9a69ef8d188bcf/examples/pet)
2. A prototype reader first reads `/LAB/CART.JSN`. Pip’s manifest selects the `lab.pet.v0` handler and points to `DATA/PET.JSN`, which describes the pocket wren’s species, default name, and colors. On a card without a pet save, ask the player to adopt before writing. [Manifest format](https://github.com/rustyameadows/LAB-Pocket-Cartridge/blob/121c195a1fd701cbc5e7bc5e7b9a69ef8d188bcf/spec/card-format.md) · [Portable pet profile](https://github.com/rustyameadows/LAB-Pocket-Cartridge/blob/121c195a1fd701cbc5e7bc5e7b9a69ef8d188bcf/spec/content.md#portable-pet)
3. On adoption, the reader gives this pet its own ID. Later visits update its care and play counts. The draft alternates writes between `/LAB/SAVE0.BIN` and `/LAB/SAVE1.BIN` and verifies each write before confirming the action on screen. After an interrupted write, the next reader can recover the newest valid save. [Saves and identity](https://github.com/rustyameadows/LAB-Pocket-Cartridge/blob/121c195a1fd701cbc5e7bc5e7b9a69ef8d188bcf/spec/state.md)

## Other starting points

- The original pet story describes lending a cartridge, keeping memories, and bringing the pet home. [A pet that can come home](https://github.com/rustyameadows/LAB-Pocket-Cartridge/blob/main/docs/ideas.md#a-pet-that-can-come-home)
- The larger Pocket Computer is the sibling host envisioned for the same card. Cross-host compatibility is a prototype goal. [LAB Pocket Computer](https://github.com/rustyameadows/LAB-Pocket-Computer)
- Electronic editions could put illuminated eyes on the visible edge. The Pip example works as a data-only edition, so that experiment can follow the first save-and-resume test. [Cartridge interface concepts](https://github.com/rustyameadows/LAB-Pocket-Cartridge/blob/main/docs/concepts/interfaces/README.md)
