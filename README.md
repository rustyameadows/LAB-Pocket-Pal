# LAB Pocket Pal

LAB Pocket Pal is a virtual-pet keychain built around the full-size LAB Pocket Cartridge. The Pal is the habitat. The removable SD card carries the pet’s name and care history between hosts. [Pocket Cartridge project](https://github.com/rustyameadows/LAB-Pocket-Cartridge)

The [R3 acrylic inset revision](hardware/r3/acrylic-inset/) preserves the populated board, enclosure, module CAD and all three turntables under the tag `r3-acrylic-inset`.

![Soft Dunes and Deep Dunes, two sculpted back faces on the same inset Pocket Pal grip.](hardware/r2/sculpted-backs/back-face-comparison.jpg)

The R2 mechanical prototype wraps a square color display in a clear acrylic lens. Four crowned **4.6 × 2.0 mm** buttons press inward from the bottom edge. The scalloped battery back measures **36.87 mm** across the **39.2 mm** board. It leaves the bare PCB edge visible around the grip. A seated Pocket Cartridge extends **8.25 mm**, matching the 4-inch Pocket Computer.

- The inset grip is the baseline. [Print either Dunes fit test](hardware/r2/sculpted-backs/) to compare two back faces shaped from the Pocket battery lid.
- [Mechanical build and assembly guide](hardware/r2/README.md) includes the battery location, hardware, fit checks and CAD views.
- [Download the STEP assembly](hardware/r2/Pocket-Pal-R2.step) or the [individual printable parts](hardware/r2/print/).
- [Print the enclosure and PCB at actual size](hardware/r2/Pocket-Pal-R2-actual-size.pdf) on US Letter at 100%. Both sheets have a 50 mm scale bar.
- [Switch test PCB and Gerbers](hardware/r2/pcb/) let you try all four controls using physical switches. The [R3 mainboard](hardware/r3/) carries the powered electronics.

[Compare the rear profiles at the same scale](hardware/r2/views/grip-comparison.jpg) · [Earlier R1 build](hardware/r1/README.md)

## Powered mainboard

[Inspect both sides of the R3 board](hardware/r3/component-map.html) or open the [powered mainboard project and assembly notes](hardware/r3/README.md). The board has the RP2350B, display ZIF, battery header, charger, regulator, USB-C, full-size SD socket and four edge keys.

## Inside the Pal

A 1.54-inch square IPS display shows the pet. The proposed RP2350B reads the full-size Pocket Cartridge through a top-opening SD socket. A shorter protected 350 mAh LiPo sits flat inside the full-length coral back. Button feel, connector access, and component fit still need a physical sample.

- [Cartridge guide](docs/cartridge.md) points to the card format, sample pet, and portable saves.
- [Product concept](docs/concept.md) follows Pip the pocket wren from one Pal to another.
- [Processor and display](docs/hardware-v0.md) covers the electronics and proposed program support.
- The earlier portrait studies show the [D-pad layouts](docs/controls.md) and [two battery backs](docs/enclosure.md).
