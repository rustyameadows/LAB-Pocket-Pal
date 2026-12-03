# Pocket Pal · inset Dunes backs

Both backs use the R2 inset grip. The waves cross the face under your fingers and roll into the scalloped shoulders. Their shape comes from the exterior of the Pocket Computer’s standard Dunes R14 battery lid. Soft Dunes stretches broad, widely spaced crests across the Pal. Deep Dunes fits more of the lid’s pattern onto the same face and raises the crests. [Pocket battery lid used for the model](https://github.com/rustyameadows/LAB-Pocket-Computer/blob/main/hardware/rev-4/battery-cartridge-r14/mechanical/standard-dunes-snap-lid-r14.stl)

![Rear views of both one-piece prints at the same scale, with measured center profiles.](back-face-comparison.jpg)

| Version | Whole Pal, one-piece STL | Hollow R2 back only | Relief through center | Overall thickness |
| --- | --- | --- | ---: | ---: |
| Soft Dunes | [Fit test](fit-tests/Pocket-Pal-R2-inset-soft-dunes-fit.stl) | [Rear shell](rear-shells/Pocket-Pal-R2-inset-soft-dunes-back.stl) | 1.04 mm | 20.94 mm |
| Deep Dunes | [Fit test](fit-tests/Pocket-Pal-R2-inset-deep-dunes-fit.stl) | [Rear shell](rear-shells/Pocket-Pal-R2-inset-deep-dunes-back.stl) | 1.66 mm | 21.59 mm |

The one-piece STLs are full-size hand samples with the lens flat on the build plate and the sculpt facing up. The four bottom keys and seated card are molded into the sample. Each file uses millimeters. Both span 39.20 × 47.45 mm including the card. The hollow rear shells use the original four R2 mounting positions and battery pocket. Their mating rims lie on the build plate.

## Geometry checks

The 36.87 mm rear fits inside the 39.20 mm board, with the same 8.25 mm of card exposed. The relief measurement spans 28.7 mm down the center of the face, from the button end toward the card. The hollows between the waves leave at least 1.15 mm of material at the sampled points above the battery pocket. Each exported STL passed single-volume and watertight mesh checks. The dimensions are from CAD. [Geometry checks](geometry-checks.json)

To rebuild, run the command below from this directory with Python, CadQuery, NumPy, manifold3d and trimesh installed. It reads the original R2 one-piece STL and STEP next to this study and checks the reference lid against its recorded SHA-256 before sampling it.

```sh
python build.py /path/to/standard-dunes-snap-lid-r14.stl
```
