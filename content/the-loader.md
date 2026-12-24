---
title: The loader
section: Reference
order: 1
---

# The loader

The loader runs plugins off the SD card. You patch it into the firmware once, and
after that it's part of the camera. Every time the camera powers on it reads the
card and runs whatever plugins it finds. It's the E-M10's equivalent of the
Homebrew Channel, the one piece you install so you don't have to flash again to
try something new.

It lives in **[em10-loader](https://github.com/em10brew/em10-loader)**.

## What it does at boot

1. It looks for `.EMP` files in the `PLUGINS` folder on the card and reads each
   one's name, logo and compatible firmware.
2. It skips the ones that are switched off, damaged or made for other firmware.
3. It loads the rest (up to 16) into a shared block of RAM, fixes up their
   addresses, and calls each one's entry point.
4. Every plugin gets a card on the **Homebrew page** (Setup → Firmware, which the
   loader takes over). If one didn't load, its card says why.

After the first flash you change what the camera does by changing files in a
folder.

If the camera hangs while it's starting a plugin, the loader leaves that plugin
off the next time, so a bad one doesn't keep the camera from turning on.

## Files it keeps on the card

These are in `PLUGINS`, next to the plugins:

- `SETTINGS.TXT` has every plugin's settings, and which ones you've switched on or
  off. A plugin you switch off keeps its settings.
- `PLUGINS.LOG` says what loaded and what didn't, and why.
- `STARTING.TXT` is how the loader knows which plugin was starting when the camera
  hung. It's blank the rest of the time. Leave it there.

## Plugins, and how small they are

A plugin is a tiny freestanding MN103 program in a container called **EMP**. The
whole SDK is a single header, `em10.h`, that hands you an `api` struct. With it
you can register a setting, hook a callback (on a captured frame, on a
hardware-register pass, on a shot), and read and write the camera's own
machinery. The loader does the loading, the relocation and the UI.

The smallest plugins are a page of C. `flat.c` and `hwkey.c` are about eighty
lines each, they register a setting or two and do something on a callback. If you
can write a little C, you can write one. [Write a plugin](write-a-plugin) has the
steps and the file format.

## What it looks like

![Film looks open on the Homebrew page](images/emu-film.png)

Each plugin gets a card with its own settings. This is the page in
[the emulator](the-emulator), running the same firmware as
[the download](get-the-firmware).
