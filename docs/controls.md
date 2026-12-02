# A D-pad for the Pocket Pal

![Two clear portrait Pocket Pals. Both have one coral D-pad. The left adds a square grid of four small round keys. The right has two larger round A/B keys.](images/dpad-controls.png)

The Pocket Computer game case gives the thumb a single cross to find by feel. Its R19 rocker measures about 31.3 × 33.9 mm across the part, including its retainers. The Pal has 28.5 mm between its lit screen and bottom edge. These fronts borrow the four-arm rocker and center pivot, with a new **16.4 mm** cross for the Pal. The side tether, SD opening, and two rear battery-shell profiles use the portrait enclosure dimensions. [Battery and enclosure drawings](enclosure.md)

## Which front to try

| From the front | Round keys | What the extra space buys |
| --- | --- | --- |
| **Left · Four-key grid** | Top row **i, B**. Bottom row **♥, A**. All four use 6.8 mm crowns on an 8.8 mm square pitch. | Status and Care are one press away from Pip’s home screen. The nominal gap between neighboring cap edges is 2 mm. The smaller caps need new seats and retainers. |
| **Right · A/B** | **B** above **A**, using the existing 9.3 mm Pocket crowns at 13.186 mm vertical pitch. | The nominal edge gap is 3.89 mm. All pet actions and basic game controls fit on two keys and the pad. |

Start the thumb test with the **A/B front**. The bigger targets are useful on a keychain in one hand. Then try the four-key grid and see whether direct access to Pip’s status and care outweighs the tighter spacing. The printed sheet includes the previous staggered layout at the same scale. [US Letter thumb test at 100%](print/Pocket-Pal-controls-at-actual-size.pdf)

## What each press does

| Screen | D-pad | A | B |
| --- | --- | --- | --- |
| Pip’s home | Open the activity menu and move its highlight. | Open the menu with Care highlighted. | Stay with Pip. |
| Activity menu or care choices | Move between items. | Choose the highlighted item. | Return one screen. |
| Playing | Steer Pip or move the game piece. | Perform the action shown by the game. | Pause and offer Resume or Return to Pip. |
| Sleeping | | Wake to Pip. Consume the wake press so it cannot also choose an action. | |

Both layouts offer **Care, Play, Status, and Eject** on screen. On the grid, **i** opens Status and **♥** opens Care directly from home. Opening Care leaves the actual choice to A. Eject asks for confirmation and shows **Safe to remove** after the save completes.

For example, press **♥** from home, highlight **Feed**, then press **A**. On the A/B front, press **A** to open the menu, **A** to enter Care, then select Feed. **B** takes one step back in either version.

### A cartridge example

A proposed *Twin Tide* profile uses **Left/Right** to move, **Up** to rotate, **Down** to accelerate the fall, **A** to drop the piece, and **B** to pause the player. During play, physical A sends the cartridge’s logical B. At Game over, A sends its restart input. The desktop player accepted a test sequence covering movement, rotation, drop, pause/resume, and restart. This exercised a host-side input mapping with the existing cartridge. Device firmware and input timing on the Pal still need a prototype. [Twin Tide cartridge](https://github.com/rustyameadows/LAB-Pocket-Computer/blob/main/studio/examples/Twin-Tide.lab)

## Mechanical fit study

Distances below are millimetres from the **front upper-left corner**. Both variants use a single retained cross on a separate central pivot and four directional switches. Its center supports the rocker. A center press has no assigned action.

| Front | Rocker center | Round-key centers (x, y) |
| --- | --- | --- |
| Four-key grid | 10.90, 48.00 | i (24.50, 43.60), B (33.30, 43.60), ♥ (24.50, 52.40), A (33.30, 52.40) |
| A/B | 12.38, 48.00 | B (30.38, 41.41), A (30.38, 54.59) |

Use eight switch stations for the grid and six for A/B. Each layout needs revised front-side PCB placement. Select the four compact directional switch footprints around the pivot after testing force, travel, and how easily adjacent directions press together. The A/B round keys can use the existing TL3301 switches and R7 cap profile. The earlier four-switch PCB drawing documents the staggered control study. [Baseline board and components](hardware-v0.md)

Before committing the faceplate, print the sheet and compare each layout one-handed. Then try the winning spacing with moving caps, an installed rocker, and the proposed switch force. Check a deliberate roll from right to down, an off-center press, and reaching B from A without hitting another key.
