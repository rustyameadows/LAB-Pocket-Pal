# Pocket Pal R1 · enclosure and four-key test board

Four coral ovals sit on the bottom edge of a screen-only face. Each has a **4.6 × 2.0 mm elliptical rim** and a **0.28 mm convex crown**. The retaining flange is hidden inside the frame. A centered USB-C receptacle opens below the row. The sidewall swells and dips follow the Dunes R14 battery pack. A 1.0 mm strip of bare PCB runs between the front and rear housings.

![The four domed coral keys seen from below, beside a rear view of the Dunes sidewall.](views/controls-and-grip.jpg)

## Build files

| File | Use |
| --- | --- |
| [Named STEP assembly](Pocket-Pal-R1.step) | Inspect the stack, isolate the battery, section the button guides or measure a part. Units are millimeters. |
| [Actual-size outline drawings](Pocket-Pal-R1-actual-size.pdf) | Two US Letter sheets. Print at 100% and measure the 50 mm bar. Includes enclosure and populated-board study views, a button detail and a battery section. |
| [Printable solids](print/) | Print one front frame, one battery back, one retaining sill and four copies of the oval cap. The PCB and cell gauges are optional fit dummies. |
| [Acrylic lens](lens-1p2mm.dxf) · [underside mask](window-mask.dxf) · [PET separator](separator-0p5mm.dxf) | Full-size 2D cut profiles. The outer edge of the finished lens has a 0.38 mm round-over in the STEP. |
| [Switch fixture fabrication ZIP](pcb/Pocket-Pal-R1-key-fixture-fabrication.zip) · [editable KiCad board](pcb/Pocket-Pal-R1-key-fixture.kicad_pcb) | Two copper layers, 1.0 mm FR4. Includes plated slots, unplated holes and the routed board perimeter. The [board DXF](board-profile-1mm.dxf) is also available for a mechanical gauge. |

![Assembled Pal and exploded view showing the pouch immediately above the rear shell.](views/assembly.jpg)

## What to put on the bench

| Qty | Part | Detail |
| --- | --- | --- |
| 1 each | Front frame, retaining sill and full-length rear shell | The lens sits on a separate frame. Use a fine-detail process for the sill and cap guides. The side tether passes diagonally through the upper-right corner of the frame. |
| 4 | Oval cap | Print the supplied stem and crown as one part. The pitch is 9 mm and the gap between rims is 4.4 mm. |
| 4 | Alps Alpine SKSCLCE010 | Side-actuated momentary switches. Drawing No. 1 gives four SMD pads. Pins 1/2 share common and 3/4 share the key signal. [Switch datasheet](https://tech.alpsalpine.com/e/products/detail/SKSCLCE010/) |
| 1 | Switch fixture PCB | Five front-side probe pads for Previous, Common, Next, Back and Select. Order the board at 1.0 mm for the assembled fit. |
| 4 each | M1.6 × 12 mm socket cap screw and hex nut | The model allows a 3.0 mm diameter × 1.6 mm tall head and a 3.2 mm across-flats × 1.3 mm thick nut. Compare actual hardware before assembly. |
| 1 each | 1.2 mm clear acrylic lens, black window film, 0.5 mm PET separator | The adhesive allowances are 0.15 mm at the frame and display supports. Apply window film to the inside of the lens. |
| 1 each for the fit study | EastRising ER-TFT1.54-1, Xunpu SD-102 full-size reader, GCT USB4105 | The display envelope is 31.52 × 33.72 × 1.90 mm. The PCB includes the SD reader footprint and the USB shell mounts. [Panel outline](https://www.buydisplay.com/download/manual/ER-TFT1.54-1_Datasheet.pdf) · [USB-C receptacle](https://gct.co/connector/usb4105) |
| 1 gauge or pack | Protected 350 mAh LiPo, Adafruit 4237 / PKCELL LP552530 | The supplied inert gauge represents the 25.5 × 32.5 × 5.7 mm maximum pouch envelope. The mated plug has a separate side bay. [Cell and pack drawing](https://www.adafruit.com/product/4237) |

The PCB measures **39.2 × 39.2 × 1.0 mm**. The clear lens spans 38.7 mm and the active display spans 27.72 mm. This centers the lit area 5.74 mm from each PCB edge. The rear grip flares to **41.35 mm** at its widest point, then rolls into the back. The maximum nominal stack depth is **19.8 mm**. The card projects 9.45 mm past the top of the board when seated.

## Assemble and check the sample

1. Dry-fit the frame, PCB gauge, sill and rear using the four screws. Check that the bare laminate is visible around the perimeter. A rear screw passes through each shell boss and PCB clearance hole into a nut in the front frame.
2. Solder the four switches to the front of the test PCB, with plungers facing the bottom. Check continuity from **C** to **P, N, B and S** one at a time while pressing the corresponding switch. The optional SD reader and USB shell fit on the reverse. The fixture has no power input.
3. Seat the four nuts from the screen side of the frame. Insert each cap from the open PCB side with its dome outward and its stem toward its switch. Insert the common lower sill, locating its two pegs in the frame. The installed PCB traps the sill. Each switch returns its own cap.
4. Hold the frame against the populated PCB and press each cap. The nominal gap from stem to plunger is 0.03 mm. The guide stop allows 0.24 mm of cap travel, including the switch's nominal 0.20 mm stroke. Verify release, independent operation and plug clearance on the actual sample before bonding the lens.
5. For a front fit check, support the LCD on the two tape lands, fold its flex under the glass following the panel drawing, then apply the masked lens to the frame. The CAD allows 0.235 mm between the glass and the underside of the mask.
6. Place the inert cell gauge flat in the long rear pocket. Route the two leads around the upper-right relief and lay the mated connector on its side in the separate bay. Fit the PET separator to its ledges. The 27.5 × 34.5 × 6.5 mm cell pocket allows 0.50 mm above and 0.30 mm below the modeled pouch. Actual pack leads, swelling allowance and retention still need a physical sample.
7. Bring the rear to the PCB and install the four screws from behind. Check all four keys again with a cable in the bottom and the Pocket Cartridge seated at the top. Sample the tether and fastener strength before using the assembly on a keyring.

## Verification and source files

[Solid fit checks](fit-checks.json) cover static intersections, insertion of a card and USB plug gauge, screw-driver access, a cord gauge and 13 positions for each cap. The USB plug gauge uses a 13 × 7 mm overmold. [Mesh checks](mesh-checks.json) cover the printable solids and sampled wall sections. [KiCad's DRC report](pcb/DRC.txt) lists the applied check scope and results.

This revision is a mechanical prototype and passive switch fixture. The RP2350B, flash, LCD flex and pack connector have reserved volumes. A routed processor board, display interface, battery charger, power path and firmware are separate electrical work. The STEP assemblies and clearance checks are digital. Button feel, connector tolerances, cell retention and keyring loads have yet to be measured on hardware.

Rebuild the solids with Python, CadQuery 2.6.1 and the USB4105 STEP from the KiCad 3D library. Run the following in this directory. The optional mesh export writes named solids in assembly coordinates for rendering or independent measurement.

```sh
python model.py --usb-step /path/to/USB_C_Receptacle_GCT_USB4105-xx-A_16P_TopMnt_Horizontal.step --out build --render-meshes build/meshes
python check_meshes.py build
```

The second command also needs NumPy, trimesh and manifold3d. To rebuild the four-switch board with the KiCad 10 Python bindings and standard footprint library installed, run `python3 pcb/build_fixture.py`. The board and local footprints are also editable directly in KiCad.

The grip profile in [dunes-profile.json](dunes-profile.json) records normalized sections sampled from the released Dunes lid and the source STL hash. [Pocket Computer Dunes R14](https://github.com/rustyameadows/LAB-Pocket-Computer/tree/main/hardware/rev-4/battery-cartridge-r14) · [KiCad USB connector models](https://gitlab.com/kicad/libraries/kicad-packages3D/-/tree/master/Connector_USB.3dshapes) · [KiCad library licensing](https://www.kicad.org/libraries/license/) · [Pocket Cartridge format and examples](https://github.com/rustyameadows/LAB-Pocket-Pal/blob/main/docs/cartridge.md)
