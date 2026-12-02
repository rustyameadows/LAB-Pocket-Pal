# LAB Pocket Pal

LAB Pocket Pal is a virtual-pet keychain built around the full-size LAB Pocket Cartridge. The Pal is the habitat. The removable SD card carries the pet’s name and care history between hosts. [Pocket Cartridge project](https://github.com/rustyameadows/LAB-Pocket-Cartridge)

![Two D-pad front concepts with Pip on screen. The left has a four-button grid. The right has larger A and B keys.](docs/images/dpad-controls.png)

The latest control study compares a one-piece D-pad and a **four-key grid** with the same D-pad and **two larger A/B buttons**. The grid adds direct access to Pip’s status and care. Both fronts fit the same 39.2 × 62 mm body. [Controls, layout dimensions, and game mapping](docs/controls.md)

**Print at actual size.** Compare the two fronts with the previous staggered buttons on one black-and-white sheet. A second drawing shows all six enclosure views, the earlier populated board, the side tether, and the LiPo inside the full and short backs. Print on US Letter at 100% and measure the 50 mm ruler. [Control comparison](docs/print/Pocket-Pal-controls-at-actual-size.pdf) · [Enclosure and battery outlines](docs/print/Pocket-Pal-portrait-actual-size.pdf)

## Inside the Pal

The 39.2 × 62 mm enclosure has a 1.54-inch square color screen and a sideways tether in the upper-right acrylic corner. A protected 350 mAh LiPo lies lengthwise behind the PCB in either coral molding. The RP2350B runs the habitat and reads the full-size cartridge through the top slot. This is a fit study. Key travel, tether strength, USB clearance, and battery life still need physical tests.

![Six views of the earlier populated PCB with the four staggered switch positions on the front and the SD-102 socket, RP2350B and USB-C on the rear.](docs/images/portrait-board.png)

The PCB above uses the earlier four-key layout. The D-pad designs require six or eight switch stations.

- [Enclosure and battery](docs/enclosure.md) covers dimensions, button centers, both USB-C treatments, and the cell pocket.
- [PCB and display](docs/hardware-v0.md) covers the components and how the RP2350B could render Pocket program screens.
- [Product concept](docs/concept.md) follows Pip the pocket wren from one Pal to another.
- [Cartridge guide](docs/cartridge.md) points to the card format, sample pet, and save rules.
