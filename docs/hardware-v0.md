# Inside the color Pocket Pal

Version zero targets a square color screen and a full-size Pocket Cartridge. The first board design uses the RP2350B, the programmable user processor already in the larger Pocket Computer design. The Pal runs the habitat, reads the pet definition, and writes care history back to the card. [Pocket hardware reference](https://github.com/rustyameadows/LAB-Pocket-Computer/blob/main/hardware/rev-4/eight-layer-30key-r5/README-r5.md) · [Cartridge and Pip example](cartridge.md)

![Six populated-board views showing the color screen and four switches on the front, with the SD socket, RP2350B, and USB-C on the rear.](images/portrait-board.png)

The current square Pal moves four side-push switches to the bottom edge and needs a shorter PCB. [Square PCB edge and component fit](edge-controls.md)

This drawing records the earlier staggered four-switch board. The D-pad study calls for six or eight switch positions, with the same screen, processor and top cartridge opening. [D-pad mechanical layout and input mapping](controls.md)

## Choosing the screen

Both candidates are square IPS panels with 240 × 240 pixels and a four-wire SPI interface. Start with the **1.54-inch panel** for program screens. It gives the same artwork about 18% taller lettering and 40% more visible area. The 1.30-inch panel is the compact alternative if the larger glass crowds the four switches or the display cable.

| Candidate | Active area | Panel outline with flex folded |
| --- | --- | --- |
| [1.54-inch EastRising ER-TFT1.54-1](https://www.buydisplay.com/download/manual/ER-TFT1.54-1_Datasheet.pdf) | 27.72 × 27.72 mm | 31.52 × 33.72 × 1.90 mm |
| [1.30-inch EastRising ER-TFT013-1](https://www.buydisplay.com/download/manual/ER-TFT013-1_Datasheet.pdf) | 23.40 × 23.40 mm | 26.16 × 29.22 × 1.50 mm |

![The same Twin Tide game frame shown at the relative active sizes of the two panels.](images/color-panel-comparison.png)

This preview uses the published Twin Tide cartridge at tick 20 in LAB’s desktop simulator. The frame was quantized to RGB565, scaled from 160 × 160 to 240 × 240, then enlarged for the illustration. The bench test below covers hardware performance. [Twin Tide cartridge](https://github.com/rustyameadows/LAB-Pocket-Computer/blob/main/studio/examples/Twin-Tide.lab)

## Running Pocket programs

The RP2350B has two 150 MHz Cortex-M33 cores, 520 KiB of SRAM, two hardware SPI controllers, and a 10 × 10 mm package. Fit external QSPI NOR flash for the firmware so the Pal can boot with an empty slot. A full 240 × 240 frame at 16 bits per pixel takes 115,200 bytes (112.5 KiB). This leaves room to try native-color pet animations, menus, and small games. MicroPython heap usage, asset size, and transfer speed set the practical limits for each program. [Raspberry Pi chip documentation](https://www.raspberrypi.com/documentation/microcontrollers/microcontroller-chips.html) · [RP2350 hardware references](https://www.raspberrypi.com/products/rp2350/)

LAB Studio’s existing MicroPython player already renders RGB565 at **160 × 160**, using **50 KiB** for its framebuffer. Keep those coordinates for existing cartridges. A Pal display driver can expand each pair of source pixels into three panel pixels, streaming rows to the LCD without a second full-frame buffer. Native Pal menus can use all 240 × 240 pixels. The pet profile has its own data handler. A Studio game additionally needs a cartridge loader and player, a button mapping, and a policy for its LED outputs. For example, Twin Tide draws successfully in the desktop preview but expects directional controls and a drop action. The D-pad study exercises a directional input profile for this game in the desktop player. [Device player](https://github.com/rustyameadows/LAB-Pocket-Computer/blob/main/studio/pocket_player.py) · [Studio cartridge loader and format](https://github.com/rustyameadows/LAB-Pocket-Computer/blob/main/studio/studio_store.py)

## Portrait board and first test

- **Front and rear.** On the proposed 35.2 × 58 × 1 mm board, put the display above two staggered pairs of round buttons on the front. Keep visible contact pads off the front deck. The Xunpu SD-102 push-pull socket sits behind the glass, with the MCU and its flash below the socket. Use SPI0 for the panel and SPI1 for the SD card, plus the socket’s card-detect and write-protect contacts. Use four E-Switch TL3301NF160QG switches with Pocket R7 round caps at 13.186 mm horizontal pitch. Offset the lower pair left by half a pitch. The sketch reserves space in plan view. Check the display flex, battery, soldered connector, enclosure walls, and card grip in a physical stack-up. [Pocket Computer socket reference](https://github.com/rustyameadows/LAB-Pocket-Computer/blob/1ffd3bd9725ad461035bf55d138b6354ba786e3d/hardware/rev-4/eight-layer-30key-r5/layout/LAB-40-30key-8L-r5-panel-storage.kicad_sch)
- **Battery behavior.** Size the coral Dunes rear for a protected 350 mAh, 3.7 V LiPo, USB-C charging with a power path, the reference MCU power circuit, and a dimmable LED backlight driver. A button wakes the screen. After inactivity, turn off the backlight and put the panel to sleep. Finish and verify saves and unmount the card before switching off its supply. Measure active, dimmed, and sleeping current to validate the 350 mAh capacity. [Battery section and runtime assumptions](enclosure.md)
- **Bench test.** Pair an RP2350B development board with a 240 × 240 SPI display and a full-size SD breakout. Measure frame time for a moving pet and a busy game, including scaling and SPI transfers. Run the Studio game using internal SRAM to check the heap budget. Check that four buttons cover its required actions, then verify that Pip’s last acknowledged save resumes on the second host. [Example RP2350B development board](https://learn.adafruit.com/adafruit-fruit-jam)
