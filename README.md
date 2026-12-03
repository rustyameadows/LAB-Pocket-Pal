# LAB Pocket Pal

LAB Pocket Pal is a virtual-pet keychain built around the full-size LAB Pocket Cartridge. The Pal is the habitat. The removable SD card carries the pet’s name and care history between hosts. [Pocket Cartridge project](https://github.com/rustyameadows/LAB-Pocket-Cartridge)

![CAD render of the Pocket Pal with four coral oval keys on the lower edge and a sculpted battery back.](hardware/r1/views/controls-and-grip.jpg)

The R1 mechanical prototype wraps a square color display in a clear acrylic lens. Four crowned **4.6 × 2.0 mm** buttons press inward from the bottom edge. A full-length Dunes battery shell and separate front frame bolt through the **39.2 × 39.2 mm** board, leaving its **1.0 mm** edge visible.

- [Mechanical build and assembly guide](hardware/r1/README.md) includes the battery location, hardware, fit checks and photos rendered from CAD.
- [Download the STEP assembly](hardware/r1/Pocket-Pal-R1.step) or the [individual printable parts](hardware/r1/print/).
- [Print the enclosure and PCB at actual size](hardware/r1/Pocket-Pal-R1-actual-size.pdf) on US Letter at 100%. Both sheets have a 50 mm scale bar.
- [Switch test PCB and Gerbers](hardware/r1/pcb/) let you try all four controls using physical switches. The powered mainboard is still in development.

## Inside the Pal

A 1.54-inch square IPS display shows the pet. The proposed RP2350B reads the full-size Pocket Cartridge through a top-opening SD socket. A shorter protected 350 mAh LiPo sits flat inside the full-length coral back. Button feel, connector access, and component fit still need a physical sample.

- [Cartridge guide](docs/cartridge.md) points to the card format, sample pet, and portable saves.
- [Product concept](docs/concept.md) follows Pip the pocket wren from one Pal to another.
- [Processor and display](docs/hardware-v0.md) covers the electronics and proposed program support.
- The earlier portrait studies show the [D-pad layouts](docs/controls.md) and [two battery backs](docs/enclosure.md).
