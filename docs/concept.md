# The Pocket Pal concept

Pocket Pal gives a cartridge pet a home you can clip to your keys. A check-in should fit into the time it takes to wait for a bus. A visit can last a day if you hand the cartridge to a friend on your way out and pick it up on the way home. The keychain habitat first appeared as “Pocket Pet” in the [original cartridge ideas](https://github.com/rustyameadows/LAB-Pocket-Cartridge/blob/main/docs/ideas.md#hosts-beyond-the-computer).

## The first minute

1. **Meet Pip.** Insert the example cartridge. The screen shows a pocket wren and its name. A fresh card offers **Adopt**. A returning card offers **Visit** and resumes the saved pet.
2. **Check in.** Press **A** to open the menu. Highlight **Care** with the D-pad and choose it with **A**. **B** returns one screen. The four-key grid also has a heart shortcut into Care. A care action earns a small wing stretch on screen once its save is confirmed.
3. **Take Pip along.** Choose Eject and wait for **Safe to remove**. Slip the cartridge into another compatible host. It should recognize the same individual and show the care it just received.

## On a keyring

![Two Pocket Pal fronts with a coral D-pad and either a four-key grid or a pair of larger action keys.](images/dpad-controls.png)

A clear acrylic face shows a black deck beneath the color screen. Both front options have a coral cross that lets a thumb rock between directions. A selects and B goes back. The grid adds a heart and an info key for checking on Pip. [Compare both layouts](controls.md)

The full-size cartridge enters at the top. A cord threads sideways through the upper-right acrylic corner, clear of the front face.

Turn the Pal over and the coral shell forms a shallow Dunes grip. The 350 mAh LiPo lies lengthwise inside that molding behind the PCB. One version wraps around the bottom USB-C port. The other ends above it and leaves the connector exposed on the board. [Battery placement and case section](enclosure.md) · [Board and 1.54-inch screen](hardware-v0.md)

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
