---
title: Before you begin
section: Guide
order: 1
next: get-the-firmware
---

# Before you begin

This guide takes a stock **Olympus OM-D E-M10 (Mark I)** and installs the
homebrew loader on it.

## What this works on

- **The E-M10 Mark I only**, the original 2014 model. The Mark II, III and IV
  run different firmware and the addresses here don't fit them.
- **Firmware 1.4**, which is the last version Olympus shipped. If yours is older,
  update it the normal way first (it goes to 1.4). Everything here is built
  against 1.4 and nothing else.

Not sure which you have? Menu → Setup → the wrench → Firmware. It'll say 1.4 and
the body will say E-M10, not E-M10 Mark II.

## What you need

- The camera, charged, with a card in it.
- An SD card you can put files on. Any size works. It needs a FAT/FAT32
  partition, which is how the camera formats them anyway.
- Any computer with a web browser and a way to read the card. You don't have to
  build anything.

## The risk

Flashing firmware can brick a camera. On this one, if the new firmware won't start, you
hold **OK** at power-on with the stock firmware on the card and it flashes itself back.
That has brought my camera back more than once.

The download in this guide doesn't touch the part of the camera that does this. If you
want to flash a file from anywhere else, read [the recovery page](recovery) first.

## The steps

1. [Get the files](get-the-firmware), and choose which tweaks and plugins you want.
2. Put them on a card and [flash it](flash-the-loader) by holding OK.
3. [Check it worked](verify-boot).
