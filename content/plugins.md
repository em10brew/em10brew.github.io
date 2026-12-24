---
title: Plugins
section: Reference
order: 2
---

# Plugins

A plugin is a small C program the loader runs on the camera, off the SD card.
There are eight. The `.EMP` files go in `PLUGINS` on the card. When the camera
turns on, the loader finds them and gives each one a card on the Homebrew page.
[Choose plugins](install-plugins) has the steps, and
[write a plugin](write-a-plugin) covers making your own.

| Plugin | On the page | What it does | Status |
|---|---|---|---|
| **hwcol** | Color splash | Partial color. Keeps one color and turns the rest gray, using the image processor's own color key. Instant, and it works in live view. | works |
| **partcol** | Partial color | Partial color on the CPU, through the e-Portrait develop route. Slower, with softer edges, hue instead of a box, B&W filters and a tone setting for the gray. | works |
| **hwkey** | Color key test | A thin shell over the color-key registers, with fifteen presets. For poking at the hardware, not for pictures. | works |
| **rawmono** | Raw monochrome | Monochrome straight off the raw sensor, one photosite per pixel, no demosaic. Split across all three cores, about 3.2s a frame. | works |
| **filmsim** | Film looks | Six film looks (Chrome, Gold, Bleach, Cross, Teal, Faded) and three strengths of grain. Runs on the CPU, so expect to wait. | works |
| **sysdump** | System dump | Dumps the flash regions that aren't in Olympus's update file to the card. How the boot code got pulled. A dump has your camera's serials and stored Wi-Fi in it, so keep it to yourself. | works |
| **flat** | Flat color | A flat profile for grading. Pick Flat in the Picture Mode list and it takes the color down further in the image processor. | works |
| **focusbkt** | Focus bracket | Focus bracketing. Steps the lens between shots so a stack can be combined on a computer. | doesn't work yet \* |

\* The whole path runs in [the emulator](the-emulator) and the plugin loads on
the camera, but the lens doesn't move. If you know why mode-4 lens pulses get
refused on this generation, [say so](https://github.com/em10brew/em10-plugins/issues/1).

The card zip from [the guide](get-the-firmware) has all eight. hwcol, rawmono,
filmsim and flat start switched on. The rest start switched off, and you can turn
them on from their cards.

![Color splash on the Homebrew page](images/emu-homebrew.png)

You can also pick a splash color or Raw Mono straight from the Picture Mode list,
without opening the Homebrew page:

![Splash Pink in the Picture Mode list on the camera](images/splash-mode.jpg)

## The ninth one

There's a Wi-Fi uploader that sends new pictures to an
[Immich](https://immich.app) server. It isn't in the repo because it isn't
finished: the camera connects to a network, but no upload has completed yet.

## Write your own

The source for all eight is in
[em10-plugins](https://github.com/em10brew/em10-plugins), with a copy of the SDK.
[Write a plugin](write-a-plugin) goes from an empty folder to a file on the card.
If you make something, open a pull request.
