# LAB Pocket Pal

LAB Pocket Pal is a virtual-pet keychain built around the full-size LAB Pocket Cartridge. The Pal is the habitat. The removable SD card carries the pet’s name and care history between hosts. [Pocket Cartridge project](https://github.com/rustyameadows/LAB-Pocket-Cartridge)

![Three views of the portrait Pal. Four round keys sit below Pip’s screen on the left. The middle coral back wraps around USB-C. The right back stops above the exposed connector.](docs/images/portrait-pack-comparison.png)

*From left to right, the shared clear acrylic front, the full Dunes battery back, and the short Dunes battery back.*

**Print the Pal at actual size.** The two-page black-and-white drawing shows the enclosure from all six sides, the populated board, the tether passage, and the LiPo inside the back. Print on US Letter at 100% and check the 50 mm ruler. [Download the 1:1 outline PDF](docs/print/Pocket-Pal-portrait-actual-size.pdf)

## Inside the Pal

The 39.2 × 62 mm enclosure has a 1.54-inch square color screen, four staggered Pocket keys, and a sideways tether in the upper-right acrylic corner. A protected 350 mAh LiPo lies lengthwise behind the PCB in either coral molding. The RP2350B runs the habitat and reads the full-size cartridge through the top slot. This is a fit study. Key travel, tether strength, USB clearance, and battery life still need physical tests.

![Six views of the proposed populated PCB with the four switch positions on the front and the SD-102 socket, RP2350B and USB-C on the rear.](docs/images/portrait-board.png)

- [Enclosure and battery](docs/enclosure.md) covers dimensions, button centers, both USB-C treatments, and the cell pocket.
- [PCB and display](docs/hardware-v0.md) covers the components and how the RP2350B could render Pocket program screens.
- [Product concept](docs/concept.md) follows Pip the pocket wren from one Pal to another.
- [Cartridge guide](docs/cartridge.md) points to the card format, sample pet, and save rules.
