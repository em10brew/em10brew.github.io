---
title: Plugins
section: Reference
order: 2
---

# Plugins

A plugin is a small C program the loader runs on the camera, off the SD card.
There are eight. The `.EMP` files and a `LOAD.TXT` go in `PLUGINS` on the card;
at power-on the loader reads up to six and gives each one a card on the Homebrew
page. [Install plugins](install-plugins) has the steps, and
[the loader](the-loader) covers writing your own.

| Plugin | What it does | Status |
|---|---|---|
| **hwcol** | Partial color. Keeps one color and turns the rest gray, using the image processor's own color key. Instant, and it works in live view. | works |
| **partcol** | Partial color on the CPU, through the e-Portrait develop route. Slower, with softer edges, hue instead of a box, B&W filters and a tone setting for the gray. | works |
| **hwkey** | A thin shell over the color-key registers, with fifteen presets. For poking at the hardware, not for pictures. | works |
| **rawmono** | Monochrome straight off the raw sensor, one photosite per pixel, no demosaic. Split across all three cores, about 3.2s a frame. | works |
| **filmsim** | Six film looks (Chrome, Gold, Bleach, Cross, Teal, Faded) and three strengths of grain. Runs on the CPU, so expect to wait. | loads, pictures not checked yet |
| **sysdump** | Dumps the flash regions that aren't in Olympus's update file to the card. How the boot code got pulled. A dump has your camera's serials and stored Wi-Fi in it, so keep it to yourself. | works |
| **flat** | A flat profile for grading. Takes the color down in the image processor under a "Flat" Picture Mode. | needs the reskin build \* |
| **focusbkt** | Focus bracketing. Steps the lens between shots so a stack can be combined on a computer. | doesn't work yet \*\* |

\* FLAT needs the `picture-modes` firmware patch, which the
[plain build](get-the-firmware) leaves out, so there it loads but does nothing.
The reskinned `build.sh` firmware has it.

\*\* The whole path runs in [the emulator](the-emulator) and the plugin loads on
the camera, but the lens doesn't move. If you know why mode-4 lens pulses get
refused on this generation, [say so](https://github.com/em10brew/em10-plugins/issues/1).

The default `LOAD.TXT` loads hwcol, rawmono, filmsim and sysdump, which don't
need any extra firmware patches. Add the others by editing `LOAD.TXT`.

## The ninth one

There's a Wi-Fi uploader that sends new pictures to an
[Immich](https://immich.app) server. It isn't in the repo because it isn't
finished: the camera connects to a network, but no upload has completed yet.

## Write your own

The source for all eight is in
[em10-plugins](https://github.com/em10brew/em10-plugins), with a copy of the SDK,
which is one header. [The loader](the-loader) covers how a plugin hooks in. If you
make something, open a pull request.
