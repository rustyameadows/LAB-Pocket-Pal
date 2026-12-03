# A square face with four underside buttons

The [R2 mechanical build](../hardware/r2/README.md) includes the inset rear grip, Pocket-matched card overhang, crowned oval keys and a routed switch fixture. The following drawing records the earlier concept.

![Straight-on view of Pip inside a square acrylic frame, alongside the bottom end of the same Pal with four small coral keys and a centered USB-C port.](images/bottom-edge-keys.png)

The **39.2 × 39.2 mm** face wraps the 1.54-inch color display with the same **5.74 mm** from its lit area to each outside edge. Removing the front control deck takes **22.8 mm** off the height of the portrait study. The full-size SD cartridge still enters at the top and the tether passes through the upper-right acrylic corner. The figures use the full-length coral Dunes back and a **19.8 mm** depth target. [Six enclosure views, PCB edge and button cross-section at actual size](print/Pocket-Pal-edge-controls-actual-size.pdf)

## Under the lower lip

Four small coral caps sit flush in a narrow dark strip along the bottom wall. Each proposed cap face is **4.6 × 2.0 mm** with softened corners. Their centers are **6.1, 15.1, 24.1, and 33.1 mm** from the left edge when the screen is upright. The **9 mm pitch** leaves **4.4 mm** of space between adjacent caps. A fingertip presses inward toward the cartridge end, parallel to the screen.

| Position from left | Proposed control | At Pip’s home or in a menu |
| --- | --- | --- |
| 1 | Previous | Highlight the previous activity or choice. |
| 2 | Next | Highlight the next activity or choice. |
| 3 | Back | Return one level to the previous screen. |
| 4 | Select | Open the menu, enter Care, Play, Status, or Eject, and confirm a choice. |

This supports Pip’s check-ins using single presses. For example, Select opens the activity menu, Next moves to Play, and Select starts it. A wake press can be consumed before normal input resumes. With small unmarked caps, the first physical sample should test whether a person holding the Pal can distinguish all four by touch.

## What sits on the board

- **Switches.** Mount four side-actuated tactile switches along the lower PCB edge with their plungers facing down. The molded caps transfer force into the plungers. Each cap needs a guide and a housing stop to carry excess travel. Alps Alpine’s **SKSCLCE010** is a fit candidate with a 3.5 × 3.55 × 1.25 mm body, 1.6 N nominal operating force and 0.2 mm switch travel. Drawing No. 1 gives the four-pad surface-mount land pattern used on the R1 fixture. [Alps Alpine switch drawing and specifications](https://tech.alpsalpine.com/e/products/detail/SKSCLCE010/)
- **USB-C.** Keep the receptacle centered on the same bottom end, farther back than the button row. Mount the switches on the display-facing side of the main PCB and the USB-C receptacle on the reverse. The concept section leaves room between the switches and the raised LCD glass. Check the folded display flex and inner-key access with an actual cable and plug overmold.
- **Battery.** The shorter, wider protected **Adafruit 4237 / PKCELL LP552530** keeps the 350 mAh target. It lies flat across the back of the board in an insulated tray. The pack drawing allows **32.5 × 25.5 × 5.7 mm maximum**. The working pocket is **34.5 × 27.5 × 6.5 mm**, with the lead and plug routed beyond the pocket. Verify the lead exit, service clearance, and pack expansion allowance in a sample. [Battery](https://www.adafruit.com/product/4237) · [Pack outline, page 8](https://cdn-shop.adafruit.com/product-files/4237/4237_ds_LP552530%20350mAh%203.7V.pdf#page=8)
- **Electronics.** The RP2350B and top-opening Xunpu SD-102 are design targets on a shorter PCB. The outline reserves the screen, reader, switch row, and cell stack. Component placement and routing for the processor, flash, charging circuit, and display flex still need a board layout. [Display, processor and cartridge references](hardware-v0.md)

## Earlier layouts

The portrait studies document the original staggered keys, the D-pad layouts, and their two battery shells. [D-pad and A/B comparison](controls.md) · [Portrait enclosure and battery](enclosure.md)
