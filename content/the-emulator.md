---
title: The emulator
section: Reference
order: 4
---

# The emulator

em10emu boots the E-M10's firmware on a PC. It's Olympus's own 1.4 image,
running on all three of the camera's MN103 cores, with its own operating system,
a display controller and an SD card slot. It gets as far as the shooting screen,
and you can open the menus and move around in them.

I wrote it because testing on the camera means a flash every time you change the
firmware, and a camera that won't boot tells you nothing about why.

![The Homebrew page in the emulator](images/emu-homebrew.png)

## What it's good for

- **Menus and anything drawn.** The firmware draws its own screens and the
  emulator shows them, in a window or as a screenshot. You can press the buttons
  from the keyboard or a script.
- **Booting.** It loads memory the way the camera does, so a patch that would
  stop the camera starting usually stops here first.
- **Plugins.** The loader runs, reads plugins off a card image and draws the
  Homebrew page. The self-tests run every plugin's code on a test picture or a set
  of hardware registers, and check the result byte for byte against the same code
  built for the PC. These tests run on GitHub on every push to em10-fw.
- **Taking a picture.** Give it a raw frame, made from any photo with
  `tools/rawframe.py`, and press the shutter from a script. The firmware runs its
  own capture and saves a full-size JPEG on the card image. The film looks, raw
  monochrome, flat color and color splash plugins all run on it.
- **The card updater.** Given a dump of your own camera's boot code, it can run
  the hold-OK update against a card image. That's how I found the boot-region
  write on [the recovery page](recovery) that bricks the camera for good.
- **Wi-Fi, up to a point.** Set `EMU_WLAN=1` and the camera's own driver finds a
  simulated Wi-Fi chip and starts it. It can scan, join a simulated network and
  open connections to a server on your PC. The chip is modeled from the driver's
  side, so this doesn't show what the one in the camera does.
- **The E-M10 Mark II.** Its stock 1.4 firmware boots too, up to the menus,
  playback and a picture. There's no simulated lens for it yet.
- **Looking inside.** The firmware's debug shell is on the console, and you can
  log calls, memory writes and hardware access as it runs.

## What it can't do

**It can't show you the camera's colors.** The sensor is a file you give it. The
firmware picks the white balance, the color matrix and the JPEG quality, but the
step that turns raw data into a picture is my own simple version, with no
sharpening, noise reduction or art filters.

**Live view is empty.** In the window it's your webcam sitting behind the
camera's own overlays, and the firmware doesn't know it's there. `EMU_LENS=1` adds
a simulated lens, but autofocus has nothing to focus on, so set it to MF before
you press the shutter.

Burst, bracketing, RAW files, flash and movies haven't been tried.

So it's good for UI, boot, logic, and checking that a plugin does its job on a
whole picture. How a picture looks still has to be checked on a camera.

## The mistakes it catches

It checks for two mistakes I made, and both cost me flashes on the camera.

**Code that never gets loaded.** The firmware copies itself into memory a section
at a time and skips the padding in between. I'd put code in the padding. The
emulator used to load the whole image in one go, so everything looked fine there,
and three early builds were broken because of it. Now it skips the padding too.

**Unaligned memory access.** The MN103 can't read or write a 32-bit word at an
address that isn't a multiple of four. The emulator could, so a loader that
worked on the PC stopped the camera booting. It now logs every one, and with
`EMU_MISALIGN=stop` it quits at the first. The stock firmware never does it, so
if you see one, it's yours.

The emulator is only as strict as the mistakes I've already made. Passing here
means it's worth trying on the camera, not that it will work.

## Running it

It's in the `emu` folder of [em10-fw](https://github.com/em10brew/em10-fw). Run
that repo's `setup.sh` first to fetch and unpack the firmware, then:

```
make -C emu
```

You need libjpeg, and SDL2 if you want the window. The command line, the keys and
all the logging switches are in
[emu/README.md](https://github.com/em10brew/em10-fw/blob/main/emu/README.md).
The menus come up in Japanese, which is the default on a blank camera.
