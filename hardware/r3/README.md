# Pocket Pal R3 mainboard

R3 is the 39.20 × 39.20 × 1.00 mm powered PCB for the inset-grip Pocket Pal. The layout contains 78 fitted parts, six rear service pads and four screw clearances. Open the [KiCad project](Pocket-Pal-R3.kicad_pro) with KiCad 10 or inspect the [interactive component map](component-map.html). Search by reference, part number or net. Select **Front and Back** to see both faces.

## Find a part

Coordinates are millimetres from the lower-left board corner viewed from the display, with the buttons below and cartridge opening above. The assembly map mirrors the battery face as you would see it when turning the board over.

| Reference | Face | Position X, Y | What to inspect |
|---|---|---|---|
| J3 | Display | 19.60, 12.80 | Hirose FH35C 15-contact ZIF below the panel. The folded flex enters from the keys. It carries display power, reset, SPI, tearing-effect output and both backlight leads. |
| J4 | Battery | 26.35, 6.70 | Right-angle JST PH for the protected cell. Pin 1 at this coordinate is BAT+. Pin 2 at 26.35, 4.70 is GND. The keyed mouth opens toward the board's right edge in display view. |
| U1, U2, X1 | Display | 18.00, 24.30 for U1 | RP2350B, Winbond 16 MB QSPI flash and the 12 MHz crystal. |
| J1, D1 | Battery / display | 19.60, 3.675 for J1 | Bottom-edge USB-C carries 5 V and full-speed USB data. D1 protects the two data lines. Each CC pin has its own 5.1 kΩ pull-down. |
| J2 | Battery | 19.60, 36.45 | Xunpu SD-102 full-size cartridge socket. A seated card projects 8.25 mm above the PCB, matching the Pocket Computer. |
| U3, U4, L2 | Display | 9.10, 17.70 for U3 | BQ24074 charges the cell and powers SYS. TPS63031 and L2 regulate SYS to 3.3 V. |
| U5, Q1 | Display | See component map | U5 switches the SD supply. Q1 controls the panel backlight. |
| SW1–SW4 | Display | X 6.10, 15.10, 24.10, 33.10 at Y 9.03 | Alps side-action switches for the four downward-facing keys. |
| TP1–TP6 | Battery | Two rows at Y 3.00 and 5.60 | GND, SWDIO, SWCLK, RUN, BOOT and 3V3. Each row runs from X 5.50 to 10.50 in display view. |

[Editable PCB](Pocket-Pal-R3.kicad_pcb) · [Four-sheet schematic](Pocket-Pal-R3-schematic.pdf) · [Populated board STEP](Pocket-Pal-R3.step) · [Bill of materials](BOM.csv) · [Placement CSV](placement.csv) · [Gerbers, drill files, IPC netlist and fab notes](Pocket-Pal-R3-fabrication.zip)

## Panel and pack

Use the EastRising **ER-TFT1.54-2** with the 15-pin, 0.3 mm pitch detachable flex. Its ST7789V panel is 240 × 240 pixels. It retains the 31.52 × 33.72 mm panel envelope and 27.72 mm square active area. The earlier solder-tail panel has a different termination. The ZIF, its paste apertures and the panel pin mapping are included in the KiCad files. Open the latch before inserting the flex and close it before installing the front. [Panel drawing and pin table](https://download.mikroe.com/documents/datasheets/ER-TFT1.54-2_datasheet.pdf) · [Hirose FH35C](https://www.hirose.com/en/product/p/CL0580-2919-0-50)

Use the protected **Adafruit 4237, 350 mAh, 3.7 V** single-cell pack. J4 takes the factory PHR-2 plug. The right-angle through-hole header fits within the rear stack. Trim its through-board tails to **0.45 mm maximum above the front PCB surface**, including the solder finish. Inspect the square positive pad and verify the received pack polarity before mating. R22 sets approximately 103 mA nominal fast charge. The charger starts at the 100 mA USB input limit. Firmware can raise the limit to 500 mA after host authorization. TH1 senses the board near the pack connector. [Pack](https://www.adafruit.com/product/4237) · [JST PH mechanical data](https://www.jst-mfg.com/product/index.php?lang=en&series=199) · [Adafruit battery connector layout](https://github.com/adafruit/Adafruit-Feather-RP2040-PCB/blob/main/Adafruit%20Feather%20RP2040.brd) · [BQ24074](https://www.ti.com/lit/ds/symlink/bq24074.pdf)

The flat R2 separator intersects the real PH header. Cut the [R3 separator](mechanical/separator-R3.dxf) from 0.25 mm PET. The lower-right relief clears J4 and the mated plug and joins the lead notch. Insulate the cell-facing connector area with adhesive polyimide film, **0.075 mm maximum installed thickness**. Cover the header over the entire pouch footprint and keep the film and its adhesive out of the mating face. Mate the cell with the back open, then dress the leads through the relief. The static model gives 0.315 mm between the header and maximum pouch, and 0.225 mm between the insulating film and pouch. The actual wire bend, loose lead storage, latch engagement and closed-stack pressure need a sample check. [Fit measurements](checks/mechanical-fit.json)

## Firmware connections

| Function | RP2350B GPIO |
|---|---|
| LCD D/C, CS, SPI0 SCK, SPI0 TX, reset, TE, backlight PWM | 0, 1, 2, 3, 4, 5, 6 |
| SD SPI1 RX, CS, SCK, TX | 8, 9, 10, 11 |
| Card detect, write-protect sense, SD power enable | 12, 13, 14 |
| Previous, next, back, select | 16, 17, 18, 19 |
| USB 500 mA select, charger status, USB power-good | 20, 21, 22 |

Keys and card detect are active low. The SD-102 shorts the write-protect contact to its grounded shell when an inserted card is **unlocked**. Read it with the detect input. Enable SD power before driving the bus. After a verified save, unmount the volume and release the signal pins before switching the rail off. Use charger power-good when deciding whether to attach the USB device. Holding TP5 to GND while pulsing TP4 low selects the RP2350 USB bootloader. [Raspberry Pi hardware design guide](https://datasheets.raspberrypi.com/rp2350/hardware-design-with-rp2350.pdf) · [Xunpu pin and switch drawing](https://github.com/rustyameadows/LAB-Pocket-Computer/blob/main/hardware/rev-4/side-ports-sd-study-r1/references/Xunpu-SD-102-drawing-r1.pdf)

## Fabrication and first article

The stack uses four copper layers with an uninterrupted ground plane on L2. Specify **1.00 mm finished thickness, ENIG, 0.20 mm via drills, resin fill and copper cap on all 158 vias**. Keep component lead holes and shield slots open. The LCD stencil apertures follow Hirose's 0.10 mm stencil drawing. J1 uses the KiCad USB4105 copper and drill pattern with a narrower side courtyard. The measured nominal clearance between the two connector bodies is 0.93 mm. The custom STEP bodies for J2, J3, the switches and the QFNs represent the package envelope and solder terminals. J4 uses the KiCad PH model with the specified tail trim.

KiCad checked all four schematic sheets and the routed PCB. ERC and DRC report zero errors or warnings, zero unconnected items and zero schematic parity differences. An independent comparison matched all 326 schematic pin numbers and net assignments to the PCB. The mechanical check used the populated board STEP, the inset Deep Dunes back, the maximum cell and the clear front assembly. [ERC](checks/ERC.txt) · [DRC and schematic parity](checks/DRC.txt) · [Connectivity](checks/connectivity.json) · [Mechanical fit](checks/mechanical-fit.json)

This revision has been verified in CAD. First-article checks remain open. With the pouch disconnected, use a current-limited supply to check 3V3, 1V1, USB boot and SWD. Exercise the panel, PWM, all four keys, both card-sense states and a card read/write cycle. Check charge current, termination and USB-to-battery handover with a battery simulator before connecting the pouch. Then measure active and sleep current and dry-fit the leads and separator in the closed case.

The RP2350B support circuit uses Raspberry Pi's published minimal design. The package and footprint libraries use the KiCad library license. The assembly viewer is generated by InteractiveHtmlBom. [Raspberry Pi notice](licenses/Raspberry-Pi-reference.txt) · [KiCad library license](https://www.kicad.org/libraries/license/) · [InteractiveHtmlBom](https://github.com/openscopeproject/InteractiveHtmlBom)
