---
title: Flash it
section: Guide
order: 3
prev: get-the-firmware
next: verify-boot
---

# Flash it

This uses the camera's own firmware updater. Read [the recovery page](recovery)
first if you haven't.

## Set up the card

Unzip **em10brew-sd-card.zip** to the root of the SD card, so it looks like this:

```
SD card root/
  DCOLYMP/
    E1131400.BIN
  PLUGINS/
    HWCOL.EMP
    FILMSIM.EMP
    ...
```

Charge the battery first.

## Flash

1. **Camera off.** Put the card in.
2. **Hold OK** (the center of the back dial) and **turn the camera on** while
   holding it.
3. The screen stays **black** and the **orange lamp on the front** comes on.
4. **Don't turn it off while that lamp is on.** Don't pull the battery or open the
   card door either.
5. When the lamp **blinks fast**, it's done. Turn the camera off.

It takes a minute or two.

## After

Take the card out and **delete the `DCOLYMP` folder**, so you don't flash it again
by accident. Leave `PLUGINS` on the card.

Put the card back, turn the camera on normally and [check it worked](verify-boot).

## If the screen stays black on a normal boot

Unzip **em10-stock-recovery.zip** to the card and flash that the same way, holding
OK. That brings back a bad main firmware. It can't bring back an overwritten boot
region. See [recovery](recovery).
