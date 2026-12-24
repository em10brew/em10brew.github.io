---
title: Install plugins
section: Guide
order: 5
prev: verify-boot
next: whats-next
---

# Install plugins

Once the loader is in, plugins are **files on the card**. You add or remove them
by changing what's in a folder, and you don't have to flash again.

## Put them on the card

Download **[card-plugins.zip](https://github.com/em10brew/em10-fw/releases/download/r1/card-plugins.zip)**
and unzip it to the root of the SD card. You get a `PLUGINS` folder with the eight
`.EMP` files and a `LOAD.TXT`:

```
SD card root/
  PLUGINS/
    LOAD.TXT
    HWCOL.EMP
    RAWMONO.EMP
    FILMSIM.EMP
    SYSDUMP.EMP
    ... (the other four are there too)
```

(Or build them yourself from [em10-plugins](https://github.com/em10brew/em10-plugins).)

`LOAD.TXT` is a plain list, one plugin per line, in load order. The loader reads
up to six. Edit it to choose which ones load, and remove a line to drop a plugin.
The default set is four that don't need any extra firmware patches. The full
catalog is on [the plugins page](plugins), including the ones that need the
fuller reskinned firmware (like FLAT) or don't work yet (focus bracketing).

## Load them

Put the card in and power on. The loader reads `LOAD.TXT` at boot and loads
what's listed. Open **Setup → Firmware** and each one now has a card on the
Homebrew page with its settings.

Try **HWCOL** first. Open it, pick a color and a range, and it keeps that color
while everything else goes gray. The image processor does the work, so you see it
in live view as you frame.

## Things to know

- **Pull the card with the camera off**, not while it's on. Pulling it live
  loses that session's plugin settings and log.
- If a plugin misbehaves, take it out of `LOAD.TXT` (or off the card) and reboot.
  The loader itself stays put, since it's in the firmware.
- Settings live on the card, so the same plugin remembers its state.

Next is [what to do with it](whats-next).
