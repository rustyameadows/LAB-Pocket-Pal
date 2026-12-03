# R3 acrylic inset

Design freeze for the Pocket Pal with the clear open acrylic front, inset coral Deep Dunes back, four bottom keys and red screw-lock cable. Git tag `r3-acrylic-inset` identifies this assembly and its powered mainboard.

![Front and rear of all three R3 assemblies](All-three-front-and-back.jpg)

| 360° view | Included |
| --- | --- |
| [Assembled](Pocket-Pal-assembled.mp4) | Enclosure, screen, pack, cartridge and tether |
| [Covers off](Pocket-Pal-covers-off.mp4) | Screen and battery connected to the populated board |
| [Bare electronics](Pocket-Pal-electronics.mp4) | Both faces of the 78-component PCB, including J3 and J4 |

Open [the local turntable viewer](watch.html) from a checkout to switch between the three at the same angle. The [screen and battery models and enclosure fit notes](models/README.md) record the modeled wire bends, physical tolerances and pending sample checks. The [board design](../README.md) and [R2 mechanical assembly](../../r2/Pocket-Pal-R2.step) provide the PCB, cartridge and retained key hardware. The [keychain cable generator](accessories/keychain-wire.py) uses NumPy and trimesh to produce the four cable and barrel meshes in board coordinates.

This tag freezes the design for comparison. The enclosure and electronics still need an assembled first article.
