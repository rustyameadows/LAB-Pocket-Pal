# LAB Pocket Pal

![Pocket Pal with a clear acrylic face, three Pocket buttons, a color display and an opaque coral Dunes back.](docs/images/pocket-pal-acrylic-dunes.png)

*The front follows the Pocket Computer’s clear faceplate. The scalloped coral back houses a USB-C rechargeable 350 mAh LiPo. [Enclosure and battery section](docs/enclosure.md)*

LAB Pocket Pal is a concept for a virtual-pet keychain built around the [LAB Pocket Cartridge](https://github.com/rustyameadows/LAB-Pocket-Cartridge). The keychain is the habitat. The pet lives on a removable, full-size SD cartridge that carries its name and care history from one compatible host to the next.

Picture Pip, a pocket wren. Slip Pip’s cartridge into the Pal and the bird appears on a small screen. A few tactile buttons let you check in, give it some care, or play for a moment. Lend the card to a friend with another Pal. When it comes back, you can see the care Pip received while it was away.

**Concept stage.** The first prototype would test that round trip with one card and two hosts. The prototype targets a square color screen. The first fit sample uses a 1.54-inch panel and three Pocket keys. Fit and runtime still need bench tests.

## Inside the Pal

![Proposed PCB showing the screen and buttons on the front, the SD socket and RP2350B processor on the back, and the signal and power connections.](docs/images/pocket-pal-color-pcb-v0.svg)

The board concept pairs a 1.54-inch color IPS panel with the RP2350B and the same full-size socket used in the Pocket Computer design. The processor runs the habitat and the card holds Pip’s identity and progress. [PCB concept and component references](docs/hardware-v0.md)

- [Product concept](docs/concept.md) — the first minute with Pip, the physical layout, and the proposed prototype test.
- [Cartridge guide](docs/cartridge.md) — the full-size SD format, the sample pet, and the upstream draft for moving a save between hosts.
