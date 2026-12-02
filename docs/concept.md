# The Pocket Pal concept

Pocket Pal gives a cartridge pet a home you can clip to your keys. A check-in should fit into the time it takes to wait for a bus. A visit can last a day if you hand the cartridge to a friend on your way out and pick it up on the way home. The keychain habitat first appeared as “Pocket Pet” in the [original cartridge ideas](https://github.com/rustyameadows/LAB-Pocket-Cartridge/blob/main/docs/ideas.md#hosts-beyond-the-computer).

## The first minute

1. **Meet Pip.** Insert the example cartridge. The screen shows a pocket wren and its name. A fresh card offers **Adopt**. A returning card offers **Visit** and resumes the saved pet.
2. **Check in.** Press the rightmost edge key, Select, to open the menu. Previous and Next move through the choices. Choose **Care**, then **Feed**. Pip gives a small wing stretch after the save is confirmed. Back returns one screen.
3. **Take Pip along.** Choose Eject and wait for **Safe to remove**. Slip the cartridge into another compatible host. It should recognize the same individual and show the care it just received.

## On a keyring

![Pip on the square screen, with the underside turned toward the viewer to show the four coral keys.](images/bottom-edge-keys.png)

The square acrylic face shows only the screen and its narrow frame. Four coral buttons sit just under the bottom edge. The full-size cartridge enters from the top, beside the sideways tether in the acrylic corner. The protected 350 mAh cell sits inside the coral back and charges through the bottom USB-C port. [Current enclosure and control layout](edge-controls.md)

## First prototype test

~~~mermaid
flowchart TD
    A["Your Pal · Adopt Pip and choose Care once"]
    B["Eject and lend Pip’s cartridge to a friend"]
    C["Friend’s Pal · Resume Pip and choose Play once"]
    D["Bring the cartridge back to your Pal"]
    E["Same Pip · Care 1 · Play 1"]
    A --> B --> C --> D --> E
~~~

Use one writable cartridge and two prototype hosts. Adopt Pip on the first, choose Care once, and eject. On the second, check that the pet ID matches and the care count is one. Choose Play there, then bring the cartridge back. The first host should show the same ID, one care action, and one play action. As a final check, write-protect the card and confirm that either host can still display Pip and its saved history.

This test can use a bench reader for the second host. It exercises the handoff before committing to a custom board or enclosure. The [cartridge guide](cartridge.md) identifies the sample files and the save rules behind the test.
