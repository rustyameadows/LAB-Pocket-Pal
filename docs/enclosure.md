# Acrylic front and Dunes battery enclosure

![Front and rear appearance study of the clear Pocket Pal with a coral Dunes back.](images/pocket-pal-acrylic-dunes.png)

The front takes its polished clear edge, black deck, and domed keys from the Pocket Computer’s magnetic-front study shown in the R25 reel. The rear takes its broad scallops, shallow diagonal contours, and pill details from the coral Dunes rear and profile study. On the Pal, **the opaque molding is both the back case and the battery housing**. The sculpt stays on the outside so the cell has a flat bed inside. [Pocket Computer Dunes R14 construction](https://github.com/rustyameadows/LAB-Pocket-Computer/blob/main/hardware/rev-4/battery-cartridge-r14/Assembly-r14.md)

## Shared hardware

| Part | Pocket Pal layout |
| --- | --- |
| Three Pocket keys | Reuse three copies of the Pocket R7 smooth round cap and the same **E-Switch TL3301NF160QG** tactile switch used on the Pocket R5 board. Keep the R7 cap ears, guide bore, and **13.186 mm** horizontal center spacing. Next and Back are clear, OK is coral. Legends sit on the black board. |
| Cartridge socket | **Xunpu SD-102** full-size push-pull socket, the Pocket Computer’s J4. It opens at top center. The faceplate lip must leave room to grip the seated card and move it through its full travel. |
| Processor and screen | **RP2350B** with external QSPI flash on the rear of the board, driving a **1.54-inch 240 × 240 color IPS** screen. Keep the battery on the opposite face of the board. |

The R7 cap mesh measures about 9.30 × 12.26 × 5.07 mm including the retaining ears. With the ears along the row, three caps occupy about 38.63 mm across the proposed 42 mm board. The nominal gap between adjacent ears is 0.93 mm. Transfer the original bore and seat geometry into a test coupon before machining the acrylic. Test a center and off-center press through the switch’s full travel. [Pocket R5 parts list](https://github.com/rustyameadows/LAB-Pocket-Computer/blob/main/hardware/rev-4/eight-layer-30key-r5/assembly/LAB-40-30key-JLC-BOM-r5.csv) · [Switch drawing](https://configured-product-images.s3.amazonaws.com/2D/specs/TL3301NF160QG.pdf)

## Battery and charging

![Rear cutaway and lengthwise section showing the LiPo, insulated tray, card slot, USB-C end, and case thickness.](images/battery-section.svg)

The fit sample is **Adafruit 2750**, a protected **3.7 V, 350 mAh** LiPo with a two-pin JST-PH plug. It lies across the lower rear, behind the buttons. The SD card slides parallel to the board in its own upper slot. An insulating tray separates the pouch from the socket shell, solder joints, and processor. The molded rim carries keyring, screw, and grip loads around the cell. [Battery listing](https://www.adafruit.com/product/2750)

- **Pocket.** Reserve **38 × 22 × 6.5 mm** of clear internal volume for the pouch alone. The retailer lists a 36 × 19.6 × 5.2 mm sample. The supplier drawing allows up to **37 × 20.3 × 5.8 mm** for a new cell. At that maximum the proposed pocket has **0.7 mm** of spare depth. Confirm the supplier’s allowance for swelling over the life of the pack before freezing the shell. Route the lead, plug and service slack in a separate channel. The stock sample has a 100 mm lead, so its routing or a supplier-fitted shorter lead requires a physical trial. [Pack drawing, page 7](https://cdn-shop.adafruit.com/product-files/2750/LP552035_350MAH_3.7V_20150906.pdf#page=7)
- **Charging.** Feed the bottom USB-C port into a single-cell **4.2 V LiPo charger with a power path** so the Pal can run while charging. Start bench work at **100 mA** charge current and verify pack polarity, charge termination, and temperature in the closed shell. To service the pack, open the rear shell and unplug its lead. A pair of off-center perimeter fasteners and locating hooks keep the fastener paths clear of the pouch and the top card mouth. [Pack charging guidance](https://www.adafruit.com/product/2750)
- **Runtime budget.** Assuming 80% usable capacity gives **280 mAh**. At a hypothetical **60 mA average measured at the battery**, that buys **4.7 hours of continuous screen-on use**. At ten minutes of that use per day and **1 mA** for the rest of the day, the same calculation gives about **8 days per charge**. These are sizing examples. Measure battery-side current at play brightness, during saves, and with the backlight off before quoting runtime.

## Case thickness

The starting exterior is **46 × 55 mm** around the **42 × 49 mm** board. Budget approximately **20 mm** of body depth with the protected cell behind the electronics. The section allowances below total 19.8 mm. Button crowns, the seated card’s exposed grip, and the split ring extend beyond the body envelope. Use the section dimensions for the fit sample and the render for color and finish.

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

Start the mechanical check with an inert pack dummy at the supplier’s maximum dimensions, the actual socket and SD card, and three Pocket keys. Check button travel, seated grip, cable bend, rear closure and loaded keyring clearance together. The next sample pairs the protected cell and charger for power measurements.
