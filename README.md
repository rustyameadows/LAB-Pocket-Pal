# LAB Pocket Pal

![Pocket Pal concept showing Pip the wren on a square display, a labeled cartridge in the top slot, three front buttons, and a keyring at the lower left.](docs/images/pocket-pal-v0.png)

*Early enclosure study. The color display proposal appears below. The cartridge label stays visible while you play, and the keyring hangs from the opposite end so you can grip the card.*

LAB Pocket Pal is a concept for a virtual-pet keychain built around the [LAB Pocket Cartridge](https://github.com/rustyameadows/LAB-Pocket-Cartridge). The keychain is the habitat. The pet lives on a removable, full-size SD cartridge that carries its name and care history from one compatible host to the next.

Picture Pip, a pocket wren. Slip Pip’s cartridge into the Pal and the bird appears on a small screen. A few tactile buttons let you check in, give it some care, or play for a moment. Lend the card to a friend with another Pal. When it comes back, you can see the care Pip received while it was away.

**Concept stage.** The first prototype would test that round trip with one card and two hosts. The prototype targets a square color screen. Panel size, control layout, and battery life are open for testing.

## Inside the Pal

![Proposed PCB showing the screen and buttons on the front, the SD socket and proposed RP2350B processor on the back, and the signal and power connections.](docs/images/pocket-pal-color-pcb-v0.svg)

The board concept pairs a 1.54-inch color IPS panel with a candidate RP2350B and the same full-size socket used in the Pocket Computer design. The processor runs the habitat and the card holds Pip’s identity and progress. [PCB concept and component references](docs/hardware-v0.md)

- [Product concept](docs/concept.md) — the first minute with Pip, the physical layout, and the proposed prototype test.
- [Cartridge guide](docs/cartridge.md) — the full-size SD format, the sample pet, and the upstream draft for moving a save between hosts.
