# The Pocket Pal concept

Pocket Pal gives a cartridge pet a home you can clip to your keys. A check-in should fit into the time it takes to wait for a bus. A visit can last a day if you hand the cartridge to a friend on your way out and pick it up on the way home. The keychain habitat first appeared as “Pocket Pet” in the [original cartridge ideas](https://github.com/rustyameadows/LAB-Pocket-Cartridge/blob/main/docs/ideas.md#hosts-beyond-the-computer).

## The first minute

1. **Meet Pip.** Insert the example cartridge. The screen shows a pocket wren and its name. A fresh card offers **Adopt**. A returning card offers **Visit** and resumes the saved pet.
2. **Check in.** Try three buttons labeled **Next**, **OK**, and **Back**. Next cycles through **Care**, **Play**, and **Eject**. OK chooses the visible action. Back returns to the pet. A care action earns a small wing stretch on screen once its save is confirmed.
3. **Take Pip along.** Choose Eject and wait for **Safe to remove**. Slip the cartridge into another compatible host. It should recognize the same individual and show the care it just received.

## On a keyring

![Version 0 enclosure study with the Pip cartridge seated above the display and Next, OK, and Back buttons below.](images/pocket-pal-v0.png)

*In this early enclosure study, the orange OK button sits between Next and Back so your thumb can find it by position. The square display gives Pip room to stretch a wing.*

The first enclosure sketch should start with the full-size cartridge and the fingers that need to grasp it. Leave the labeled edge visible when seated. Put the keyring eyelet where a split ring can swing clear of that edge, the display, and the buttons. With keys attached, try pressing OK one-handed and pulling the card without catching it on the ring.

A small square color screen gives the pet room for a recognizable silhouette and one short action label. Three front buttons are the starting point for a paper mock-up. Compare 1.30-inch and 1.54-inch color panels for readability with a card seated. Measure backlight current before choosing the battery.

The [version zero PCB concept](hardware-v0.md) shows one way to fit the display, switches, processor, and full-size socket on opposite faces of the same board.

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
