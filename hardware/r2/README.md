# Pocket Pal R2 · enclosure and four-key test board

The rear housing follows the scallops of the Dunes grip all the way to the PCB. The lobes sit inside the board and the valleys expose a little more of its underside. The sidewalls roll inward toward the palm. The square front carries a clear lens and four 4.6 × 2.0 mm domed coral keys along its bottom edge.

![Oblique and straight-on CAD views of the inset battery back with a fully seated cartridge.](views/rear-and-card.jpg)

## Grip and cartridge fit

| CAD dimension | R1 | R2 |
| --- | ---: | ---: |
| PCB width | 39.20 mm | 39.20 mm |
| Maximum battery shell width | 41.35 mm | 36.87 mm |
| SD reader mouth inboard of the PCB | 1.55 mm | 2.75 mm |
| Seated SD card past the PCB | 9.45 mm | **8.25 mm** |

R1 had a nearly straight mating edge. The lobes developed lower down and extended outside the board. R2 puts the wave in the mating edge itself. Along the two sides, the PCB ledge varies from about 1.17 mm at the crests to 2.67 mm in the valleys. An inset of at least 0.70 mm also clears the rounded board corners around the complete rear shell.

Both hosts use the Xunpu SD-102. On the 4-inch Pocket R5 the upper board edge is at Y 28.235 mm and the J4 mouth at Y 30.985 mm. Its seated card extends 11.00 mm from the mouth. The Pal uses the same 2.75 mm setback for the same 8.25 mm exposed grip. The rear views show the card fully seated. [Pocket R5 PCB](https://github.com/rustyameadows/LAB-Pocket-Computer/blob/main/hardware/rev-4/eight-layer-30key-r5/layout/LAB-40-30key-8L-r5.kicad_pcb) · [SD placement drawing and projection](https://github.com/rustyameadows/LAB-Pocket-Computer/blob/main/hardware/rev-4/top-switch-sd-r2/README-r2.md)

![Equal-scale rear views comparing the two housings on the same size board.](views/grip-comparison.jpg)

## Build files

| File | Use |
| --- | --- |
| [Named STEP assembly](Pocket-Pal-R2.step) | Inspect the stack, isolate the battery, section the button guides or measure a part. Units are millimeters. |
| [Actual-size outline drawings](Pocket-Pal-R2-actual-size.pdf) | Two US Letter sheets. Print at 100% and measure the 50 mm bar. Includes enclosure and populated-board study views, a button detail and a battery section. |
| [Printable solids](print/) | Print one front frame, one battery back, one retaining sill and four copies of the oval cap. The PCB and cell gauges are optional fit dummies. |
| [Sculpted inset back options](sculpted-backs/) | Soft Dunes and Deep Dunes each include a complete one-piece fit test and a hollow replacement rear shell for R2. |
| [Acrylic lens](lens-1p2mm.dxf) · [underside mask](window-mask.dxf) · [PET separator](separator-0p25mm.dxf) | Full-size 2D cut profiles. The outer edge of the finished lens has a 0.38 mm round-over in the STEP. |
| [Switch fixture fabrication ZIP](pcb/Pocket-Pal-R2-key-fixture-fabrication.zip) · [editable KiCad board](pcb/Pocket-Pal-R2-key-fixture.kicad_pcb) | Two copper layers, 1.0 mm FR4. Includes plated slots, unplated holes and the routed board perimeter. The [board DXF](board-profile-1mm.dxf) is also available for a mechanical gauge. |

![Assembled Pal and exploded view showing the pouch immediately above the rear shell.](views/assembly.jpg)

## What to put on the bench

| Qty | Part | Detail |
| --- | --- | --- |
| 1 each | Front frame, retaining sill and full-length rear shell | The lens sits on a separate frame. Use a fine-detail process for the sill and cap guides. The side tether passes diagonally through the upper-right corner of the frame. |
| 4 | Oval cap | Print the supplied stem and crown as one part. The pitch is 9 mm and the gap between rims is 4.4 mm. |
| 4 | Alps Alpine SKSCLCE010 | Side-actuated momentary switches. Drawing No. 1 gives four SMD pads. Pins 1/2 share common and 3/4 share the key signal. [Switch datasheet](https://tech.alpsalpine.com/e/products/detail/SKSCLCE010/) |
| 1 | Switch fixture PCB | Five front-side probe pads for Previous, Common, Next, Back and Select. Order the board at 1.0 mm for the assembled fit. |
| 4 each | M1.6 × 12 mm socket cap screw and hex nut | The model allows a 3.0 mm diameter × 1.6 mm tall head and a 3.2 mm across-flats × 1.3 mm thick nut. Compare actual hardware before assembly. |
| 1 each | 1.2 mm clear acrylic lens, black window film, 0.25 mm PET separator | The adhesive allowances are 0.15 mm at the frame and display supports. Apply window film to the inside of the lens. |
| 1 each for the fit study | EastRising ER-TFT1.54-1, Xunpu SD-102 full-size reader, GCT USB4105 | The display envelope is 31.52 × 33.72 × 1.90 mm. The PCB includes the SD reader footprint and the USB shell mounts. [Panel outline](https://www.buydisplay.com/download/manual/ER-TFT1.54-1_Datasheet.pdf) · [USB-C receptacle](https://gct.co/connector/usb4105) |
| 1 gauge or pack | Protected 350 mAh LiPo, Adafruit 4237 / PKCELL LP552530 | The supplied inert gauge represents the 25.5 × 32.5 × 5.7 mm maximum pouch envelope. The mated plug lies flat in a shallow bay above the insulating sheet near the USB end. [Cell and pack drawing](https://www.adafruit.com/product/4237) |

The PCB measures **39.2 × 39.2 × 1.0 mm**. The clear lens spans 38.7 mm and the active display spans 27.72 mm. The nominal stack depth is **19.8 mm**. The screw holes and SD locators changed with R2. Use the R2 board, frame, back and separator together. The printable inert cell gauge checks the same protected pouch as R1.

## Assemble and check the sample

1. Dry-fit the frame, PCB gauge, sill and rear using the four screws. Check that the bare laminate is visible around the perimeter. A rear screw passes through each shell boss and PCB clearance hole into a nut in the front frame.
2. Solder the four switches to the front of the test PCB, with plungers facing the bottom. Check continuity from **C** to **P, N, B and S** one at a time while pressing the corresponding switch. The optional SD reader and USB shell fit on the reverse. The fixture has no power input.
3. Seat the four nuts from the screen side of the frame. Insert each cap from the open PCB side with its dome outward and its stem toward its switch. Insert the common lower sill, locating its two pegs in the frame. The installed PCB traps the sill. Each switch returns its own cap.
4. Hold the frame against the populated PCB and press each cap. The nominal gap from stem to plunger is 0.03 mm. The guide stop allows 0.24 mm of cap travel, including the switch's nominal 0.20 mm stroke. Verify release, independent operation and plug clearance on the actual sample before bonding the lens.
5. For a front fit check, support the LCD on the two tape lands, fold its flex under the glass following the panel drawing, then apply the masked lens to the frame. The CAD allows 0.235 mm between the glass and the underside of the mask.
6. Set the inert gauge flat in the 27.5 × 34.5 mm pocket with the lead exit toward the buttons. Feed the leads up through the notch at the USB end of the 0.25 mm PET separator. Seat the sheet on its ledges, then lay the mated plug flat above it on the right of the port. The CAD allows 0.50 mm between the maximum-size cell and the separator, 0.30 mm beneath the cell and 0.15 mm between the connector and the sheet. Test the actual pack lead bend, sheet deflection and retention before a powered build.
7. Bring the rear to the PCB and install the four screws from behind. Check all four keys again with a cable in the bottom and the Pocket Cartridge seated at the top. Sample the tether and fastener strength before using the assembly on a keyring.

## Verification and source files

[Assembly fit checks](fit-checks.json) use exact CAD solids for outline containment and dimensions, and closed meshes with a 0.035 mm chord tolerance for static intersections, insertion of a card and USB plug gauge, screw-driver access, a cord gauge and 13 positions for each cap. The USB plug gauge uses a 13 × 7 mm overmold. [Mesh checks](mesh-checks.json) cover the printable solids and sampled wall sections. The geometry checks also compare the seated SD tip to the board, test the whole rear against an inset board outline and sample both sides down the grip to check the taper. [KiCad's DRC report](pcb/DRC.txt) lists the applied check scope and results.

This revision is a mechanical prototype and passive switch fixture. The RP2350B and flash now have reserved locations on the display side of the PCB beneath the panel. That leaves room for the deeper SD reader and the flat battery connector on the reverse. The processor, flex, cell and mated connector are component envelopes. A routed processor board, display interface, battery charger, power path and firmware are separate electrical work. The STEP assemblies and clearance checks are digital. Button feel, connector tolerances, cell retention and keyring loads have yet to be measured on hardware.

Rebuild the solids and fit checks with Python, CadQuery 2.6.1, NumPy, trimesh, manifold3d and the USB4105 STEP from the KiCad 3D library. Run the following in this directory. The optional mesh export writes named solids in assembly coordinates for rendering or independent measurement.

```sh
python model.py --usb-step /path/to/USB_C_Receptacle_GCT_USB4105-xx-A_16P_TopMnt_Horizontal.step --out build --render-meshes build/meshes
python check_meshes.py build
```

To rebuild the four-switch board with the KiCad 10 Python bindings and standard footprint library installed, run `python3 pcb/build_fixture.py`. The board and local footprints are also editable directly in KiCad.

The grip profile in [dunes-profile.json](dunes-profile.json) records normalized sections sampled from the released Dunes lid and the source STL hash. [Pocket Computer Dunes R14](https://github.com/rustyameadows/LAB-Pocket-Computer/tree/main/hardware/rev-4/battery-cartridge-r14) · [KiCad USB connector models](https://gitlab.com/kicad/libraries/kicad-packages3D/-/tree/master/Connector_USB.3dshapes) · [KiCad library licensing](https://www.kicad.org/libraries/license/) · [Pocket Cartridge format and examples](https://github.com/rustyameadows/LAB-Pocket-Pal/blob/main/docs/cartridge.md)
