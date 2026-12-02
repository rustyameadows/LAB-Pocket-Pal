# Inside the Pocket Pal

![Front and rear placement sketch, processor connections, and power path for the proposed Pocket Pal board.](images/pocket-pal-pcb-v0.svg)

Version zero lets you insert a memory cartridge, play with its pet, then hand that same pet to another host. Firmware in the Pal draws the wren and handles the buttons. Each cartridge supplies the pet definition and stores its identity and progress. That division lets an ordinary writable SDHC card host Pip. [Cartridge format and Pip example](cartridge.md)

## Parts for the first prototype

| Part | Proposed choice and purpose |
| --- | --- |
| Processor | **STM32L432KCU6**, an Arm Cortex-M4 in a 5 × 5 mm package, with up to 80 MHz operation, 256 KB flash, and 64 KB SRAM. A complete 128 × 128 one-bit frame occupies 2 KB. The chip has two SPI peripherals and can sleep between button presses. [ST product page](https://www.st.com/en/microcontrollers-microprocessors/stm32l432kc.html) · [MCU datasheet](https://www.st.com/resource/en/datasheet/stm32l432kc.pdf) |
| Cartridge reader | **Xunpu SD-102** full-size push-pull socket, the J4 part in the Pocket Computer design. Use SPI1 for ordinary SD memory plus the socket’s separate card-detect and write-protect contacts. On insertion, identify the pet before enabling writes. [Pocket Computer storage schematic](https://github.com/rustyameadows/LAB-Pocket-Computer/blob/1ffd3bd9725ad461035bf55d138b6354ba786e3d/hardware/rev-4/eight-layer-30key-r5/layout/LAB-40-30key-8L-r5-panel-storage.kicad_sch) |
| Display | **Sharp LS013B7DH03**, a 1.28-inch reflective monochrome memory LCD. Its 23 mm square active area holds Pip and a short action label. Drive it from SPI3 and provide the panel’s required periodic inversion signal while an image is visible, including when the CPU sleeps. [Sharp panel dimensions](https://global.sharp/products/device/lineup/selection/lcd/mobile/index.html) · [Sharp panel datasheet](https://cdn.sparkfun.com/assets/d/e/8/9/7/LS013B7DH03_datasheet.pdf) |
| Controls | Wire Next, OK, and Back to three GPIO inputs. A press wakes the processor. Put serial-wire debug pads (SWD) on the rear so firmware can be loaded and inspected on the bench. |
| Power | Use a protected single-cell rechargeable LiPo, USB-C charge input, a charger with a system power path, and a 3.0 V buck-boost regulator. Give the SD socket a switchable supply. Finish and verify the save, unmount the card, and release its signal lines before switching that supply off. |

## Fit and bring-up

The **42 × 49 mm PCB** is a starting outline. Put the display and three switches on the front, with the card socket directly behind the display on the rear. This lets the socket and screen occupy the same area in plan view. The processor sits below the socket, near the power electronics. The cell would sit in the rear shell with a lead to the board. A physical stack-up needs to check space for the cell, connector shell, folded display cable, enclosure walls, and fingers on the card grip.

The first electrical test can use a **NUCLEO-L432KC**, the display, and a 3 V full-size SD breakout. Load Pip, record one Care action, and resume the same pet on a second reader. Check recovery after a pull during a save and viewing with a write-protected card. Measure peak SD write current and idle current with the display holding an image. Those measurements determine regulator margin and battery capacity before board layout. [ST development board](https://www.st.com/en/evaluation-tools/nucleo-l432kc.html)
