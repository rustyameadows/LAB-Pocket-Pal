# Pocket Pal R3 display and battery assemblies

The three turntables use the released 39.20 × 39.20 mm R3 KiCad board. The two STEP assemblies below use the same millimetre coordinates as the populated board STEP. In display view, +X points right, +Y points toward the cartridge and +Z points out of the screen. Import the assemblies at their saved origins to inspect the installed parts. The two fitted views show the full-size Pocket Cartridge seated with 8.25 mm projecting beyond the board edge.

## Display

[EastRising ER-TFT1.54-2 STEP](ER-TFT1.54-2.step) includes the reflector, backlight, TFT glass, polarizer, driver and bond region, folded flex, reinforced tip and fifteen contact fingers. The controller is an ST7789V. The active area is 27.72 mm square within a 31.52 × 33.72 × 1.90 mm module. The 240 × 240 image face is exposed through the acrylic opening. The dark margin immediately around the pixels belongs to the panel’s polarizer. [EastRising drawing, page 6](https://download.mikroe.com/documents/datasheets/ER-TFT1.54-2_datasheet.pdf)

The flex wraps around the edge nearest the four switches and enters J3 from that side. Its modeled free centreline measures 13.11 mm against 13.0 ± 0.3 mm on the drawing. The tip is 4.8 mm wide and 0.20 mm thick. Its contacts are on 0.30 mm centres. The intermediate layer thicknesses, internal driver outline and copper fan-out approximate features visible in the product photograph. The PCB schematic defines the electrical pin assignments.

## Battery

[Protected LP552530 pack STEP](LP552530-protected-pack.step) includes the formed foil pouch, folded seams, amber tape, protection PCB, output pads, paired leads, terminals and keyed PHR-2 housing. The two wires enter J4 from the board’s right edge in display view. Red goes to pin 1 (BAT+) and black goes to pin 2 (GND). Their modeled lengths between the tape end and plug exit are 24.51 and 25.18 mm. PKCELL specifies 25 ± 5 mm. [Adafruit pack photographs](https://www.adafruit.com/product/4237) · [PKCELL drawing, pages 7–8](https://cdn-shop.adafruit.com/product-files/4237/4237_ds_LP552530+350mAh+3.7V.pdf) · [JST PH housing and header dimensions](https://www.jst-mfg.com/product/pdf/eng/ePH.pdf)

The protection IC, MOSFET and passive types follow the pack documentation. Their locations under the tape, the foil folds, the internal crimp detail and the installed wire bends are modeled estimates. The pack’s maximum specified envelope is 25.5 × 32.5 × 5.7 mm.

## Enclosure fit

The [acrylic front STEP](R3-open-acrylic-front.step) contains the lower frame and open polished rim. A 0.49 mm shift in the panel pocket centers the actual pixel area within the existing aperture. The exposed acrylic profile retains the Pocket Computer edge section.

The [inset Deep Dunes rear shell](Inset-Deep-Dunes-R3-back.stl) includes an internal relief for the mated plug and the two factory leads. The STL uses the same print orientation as the earlier rear shell. To place it in board coordinates, rotate it 180° about Y around the origin, then translate +39.2 mm in X. The narrowest sampled horizontal wall across the wire relief measures 0.81 mm. The modeled leads clear the closed shell by about 0.13 mm. The keyed housing clears it by about 0.07 mm.

The fit check compared 33 modeled module and insulation items with the 78 populated board STEP components and both enclosure halves. No intersection exceeded 0.001 mm³ in those comparisons. Confirm connector seating, lead dressing and closure pressure with production samples before freezing the back tooling. [R3 interactive board map](../../component-map.html)
