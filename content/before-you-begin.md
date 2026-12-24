---
title: Before you begin
section: Guide
order: 1
next: get-the-firmware
---

# Before you begin

This guide takes a stock **Olympus OM-D E-M10 (Mark I)** and installs the
homebrew loader on it. Read the whole page before you start. None of it is hard,
but one of the steps rewrites the camera's firmware, and you need to know which
mistakes you can recover from and which you can't.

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
- A computer running Linux (or a Linux VM / WSL). The firmware tools build and
  run there. There's no double-click installer, you'll be using a toolchain, a
  bit of Wine and some Python from the command line. The commands are all
  spelled out if that's new to you.
- **A copy of your stock firmware, kept somewhere safe.** The tools fetch a
  clean 1.4 image for you, but keep your own copy too. You need it to recover
  from a bad main firmware, so it's worth having twice.

## The risk

Rewriting firmware can brick a camera. A bad **main firmware** is recoverable on
this one. Overwriting the **boot region** is not, and it bricks the camera for
good.

> The E-M10 reflashes itself from the SD card when you **hold OK at power-on**.
> That updater lives below the main firmware, in the boot region, which an
> ordinary update doesn't write to. So a main image that won't boot is fixed by
> holding OK with a good image on the card.

That has brought this camera back more than once. It's one recovery path on one
model, not a guarantee.

It does **not** protect the boot region itself. If that gets overwritten, the
updater is gone and holding OK does nothing. There are two ways to do it, a
firmware image with a block aimed at the boot region and a bad system update file
(`S113`). Following this guide you won't make either, because you only flash an
image you built yourself, and the check tool shows you where every block of it
lands so you can see it's aimed where it should be.
[The recovery page](recovery) explains both in full. Read that too before you
flash.

## The steps

1. Build the homebrew firmware from your stock 1.4. ([next page](get-the-firmware))
2. Put it on a card and flash it by holding OK. ([flashing](flash-the-loader))
3. Check it booted and find the Homebrew page. ([verifying](verify-boot))
4. Put some plugins on the card. ([plugins](install-plugins))
