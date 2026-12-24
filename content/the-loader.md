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

1. It reads `C:\PLUGINS\LOAD.TXT` off the card, which is a plain list of plugin
   files.
2. It loads each one (up to six) into a shared block of RAM, fixes up its
   addresses, and calls its entry point.
3. Each plugin registers its settings and its callbacks, and gets a card on the
   **Homebrew page** (Setup → Firmware, which the loader takes over).

After the first flash you change what the camera does by changing files in a
folder.

## Plugins, and how small they are

A plugin is a tiny freestanding MN103 program in a container called **EMP**. The
whole SDK is a single header, `em10.h`, that hands you an `api` struct. With it
you can register a setting, hook a callback (on a captured frame, on a
hardware-register pass, on a shot), and read and write the camera's own
machinery. The loader does the loading, the relocation and the UI.

The smallest plugins are a page of C. `flat.c` and `hwkey.c` are about eighty
lines each, they register a setting or two and do something on a callback. The
biggest is a TLS uploader. If you can write a little C, you can write one. Start
from `flat/flat.c` or `hwkey/hwkey.c` in
[em10-plugins](https://github.com/em10brew/em10-plugins) and read `em10.h`.

## A detail that cost three builds

The MN103 faults on a 32-bit read from an address that isn't a multiple of four,
and the firmware's own startup copies code into RAM section by section, skipping
the padding between sections. I made a mistake with each of those early on. One
was relocating a plugin with unaligned writes, and the other was putting the
loader in padding that never gets copied. Both gave me a camera that came up to a
blank screen with nothing obviously wrong in the image.

Both are handled now. The loader relocates a byte at a time, and the install
extends the copy table so the padding comes along. The emulator also logs every
unaligned access, and if you run it with `EMU_MISALIGN=stop` it quits on the
first, so you catch it offline. If you port any of this to another body, watch
for those two.

## The reskinned firmware

The plain install keeps the camera's normal look. There's also a fuller build,
`tools/build.sh` in [em10-fw](https://github.com/em10brew/em10-fw), that
recolors the menus, swaps the font and flattens the icons as well as installing
the loader. It needs a few more things on your machine (fonts, `resvg`, the
Material Symbols set), which is why the [guide](get-the-firmware) uses the plain
build. The reskin is a matter of taste, and the loader is the same either way.
