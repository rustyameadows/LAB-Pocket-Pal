# Acrylic front and Dunes battery backs

![Shared portrait front with staggered buttons, full coral back with USB cutout, and short coral back with a bare PCB tail.](images/portrait-pack-comparison.png)

The clear acrylic front borrows its polished edge, black deck, and domed keys from the Pocket Computer’s magnetic-front study. Both opaque backs use the broad scallops of the coral Dunes molding. A flat insulated bed holds the cell behind the board. [Pocket Computer Dunes R14 construction](https://github.com/rustyameadows/LAB-Pocket-Computer/blob/main/hardware/rev-4/battery-cartridge-r14/Assembly-r14.md)

The front in the rear-pack comparison uses the earlier four-key layout. The D-pad study shares the same outer envelope and compares two new switch placements. [D-pad front options](controls.md)

## Staggered front and shared tether

The **39.2 × 62 mm** body leaves **5.74 mm** from the lit LCD area to the body edge on the top, left, and right. The four caps and screen are the only features on the face. The top-center slot accepts the full-size Pocket Cartridge.

Reuse four **E-Switch TL3301NF160QG** switches and smooth R7 caps. The upper-right cap is coral. The other three are smoky clear. Adjacent centers in the same row are **13.186 mm** apart. The lower row moves **6.593 mm left** and **11.5 mm down**, putting the center of the four-key group on the **19.6 mm** body centerline. These are proposed centers from the front face’s upper-left corner.

| Row | Left cap center (x, y) | Right cap center (x, y) |
| --- | --- | --- |
| Upper | 16.30, 42.00 mm | 29.49, 42.00 mm |
| Lower | 9.71, 53.50 mm | 22.90, 53.50 mm |

The R7 cap envelope is approximately 9.30 × 12.26 × 5.07 mm including retaining ears. Orient the ears horizontally and check adjacent keys through their full travel with the original cap seats and guide bores. [Pocket R5 parts list](https://github.com/rustyameadows/LAB-Pocket-Computer/blob/main/hardware/rev-4/eight-layer-30key-r5/assembly/LAB-40-30key-JLC-BOM-r5.csv) · [Switch drawing](https://configured-product-images.s3.amazonaws.com/2D/specs/TL3301NF160QG.pdf)

A single **2 mm diagonal bore** links the top and right edges of the upper-right acrylic corner. Each opening is approximately **2.8 × 2.0 mm**, centered **4.3 mm** along its edge and **3.45 mm** behind the face. Thread a fine tether cord through the passage. Use a raised solid acrylic rim here so the bore has material around it. Thread and pull-test an acrylic corner sample with the card inserted.

## Two rear molds for the same board

| | Rear molding | USB-C access |
| --- | --- | --- |
| **A · Full-length** | The Dunes shell continues to the bottom of the body. | A centered cutout in the lower lip surrounds the port. |
| **B · Short** | The shell seats on flat PCB perimeter lands, with internal clearance over the rear components. Its lower edge ends 54 mm from the top. | The last 8 mm to the USB-C mouth stays open. The receptacle sits on the exposed board tail. |

Both versions use the same board, card reader, button centers, USB-C position, and protected cell. The pocket ends 4 mm above B’s lower edge. Check plug overmold clearance on A and connector retention on B with an actual cable. [Six-view outline comparison at 1:1](print/Pocket-Pal-portrait-actual-size.pdf)

## Battery and charging

Page 1 locates the cell with dashed outlines in the rear and side views. Page 2 cuts through the short housing, showing the LiPo, card socket, PCB, and USB-C connector in profile. [Printable battery section](print/Pocket-Pal-portrait-actual-size.pdf#page=2)

The fit sample is **Adafruit 2750**, a protected **3.7 V, 350 mAh** LiPo with a two-pin JST-PH plug. It lies lengthwise down the center of the rear, between the PCB and the coral outer wall. The nominal pouch starts 13 mm from the top of the case and ends at 49 mm. The SD card slides parallel to the board in its own upper slot. An insulating tray separates the pouch from the socket shell, solder joints, and processor. The perimeter supports keep the pouch clear of fasteners and grip loads. [Battery listing](https://www.adafruit.com/product/2750)

- **Pocket.** Reserve **22 mm wide × 38 mm long × 6.5 mm deep** of clear internal volume for the pouch alone. The retailer lists a 36 × 19.6 × 5.2 mm sample. The supplier drawing allows up to **37 × 20.3 × 5.8 mm** for a new cell. At that maximum the proposed pocket has **0.7 mm** of spare depth. Confirm the supplier’s allowance for swelling over the life of the pack before freezing the shell. Route the lead, plug and service slack in a separate channel. The stock sample has a 100 mm lead, so its routing or a supplier-fitted shorter lead requires a physical trial. [Pack drawing, page 7](https://cdn-shop.adafruit.com/product-files/2750/LP552035_350MAH_3.7V_20150906.pdf#page=7)
- **Charging.** Feed the bottom USB-C port into a single-cell **4.2 V LiPo charger with a power path** so the Pal can run while charging. Start bench work at **100 mA** charge current and verify pack polarity, charge termination, and temperature in the closed shell. To service the pack, open the rear shell and unplug its lead. A pair of off-center perimeter fasteners and locating hooks keep the fastener paths clear of the pouch and the top card mouth. [Pack charging guidance](https://www.adafruit.com/product/2750)
- **Runtime budget.** Assuming 80% usable capacity gives **280 mAh**. At a hypothetical **60 mA average measured at the battery**, that buys **4.7 hours of continuous screen-on use**. At ten minutes of that use per day and **1 mA** for the rest of the day, the same calculation gives about **8 days per charge**. These are sizing examples. Measure battery-side current at play brightness, during saves, and with the backlight off before quoting runtime.

## Case thickness

The starting exterior is **39.2 × 62 mm** around the **35.2 × 58 mm** board. Budget approximately **20 mm** of body depth with the protected cell behind the electronics. The section allowances below total 19.8 mm. Button crowns, the seated card’s exposed grip, and the tether cord extend beyond the body envelope. Use the section dimensions for the fit sample and the render for color and finish.

| Front-to-back allowance | mm |
| --- | ---: |
| Clear acrylic face at display window | 1.8 |
| Front component space, including display mounting and switch travel | 4.5 |
| PCB | 1.0 |
| Rear components, slot and clearance to tray | 3.5 |
| Insulating tray | 0.8 |
| Clear battery cavity | 6.5 |
| Molded back wall | 1.7 |
| **Body total** | **19.8** |

Start the mechanical check with an inert pack dummy at the supplier’s maximum dimensions, the actual socket and SD card, and four Pocket keys. Check button travel, seated grip, cable bend, rear closure and loaded tether clearance together. The next sample pairs the protected cell and charger for power measurements.
