---
title: Flash the loader
section: Guide
order: 3
prev: get-the-firmware
next: verify-boot
---

# Flash the loader

This is the step that writes to the camera. It uses the camera's own firmware
updater, the same one Olympus uses, triggered the same way, with an image you
made. Read [the recovery page](recovery) first if you haven't. A bad main
firmware can be recovered, but overwriting the boot region bricks the camera for
good, and that page shows you how to check your image doesn't do that.

## Put the firmware on the card

The updater looks for a folder called `DCOLYMP` at the root of the card, with the
image named for the model and version. For the E-M10 Mark I that's
`E1131400.BIN`:

```
SD card root/
  DCOLYMP/
    E1131400.BIN      <- your OLY_E_113_1400_homebrew.BIN, renamed
```

Copy `patched/OLY_E_113_1400_homebrew.BIN` to the card as `DCOLYMP/E1131400.BIN`.
The card won't be harmed, but don't use one that has your only copy of anything
on it.

## Flash it

1. **Camera off.** Put the card in.
2. **Hold the OK button** (the center of the back dial) and **power on** while
   holding it.
3. The screen stays **black** and the **orange lamp on the front** comes on.
   This is the updater running.
4. **Do not power off while that lamp is on.** Don't pull the battery, don't open
   the card door. This is the one moment where interrupting it matters.
5. When it's done, the lamp **blinks rapidly**. That's the finish signal.
6. Power the camera off.

The whole thing takes a minute or two.

## After it finishes

- Take the card out and **delete the `DCOLYMP` folder** from it, so you don't
  reflash by accident next time that card is in the camera.
- Keep your `OLY_E_113_1400_homebrew.BIN` somewhere, and your clean stock image
  too.

Power the camera back on normally and [check it worked](verify-boot).

## If the screen stays black on a normal boot

Power off, put a **clean stock** `E1131400.BIN` in `DCOLYMP` on the card, and
flash again holding OK. A loader build should never need this, but it's how you
get back from a bad main firmware. It can't bring back an overwritten boot
region. See [recovery](recovery).
