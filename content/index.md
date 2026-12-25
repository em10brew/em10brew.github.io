---
title: em10brew
section: Start
order: 1
---

# em10brew

Homebrew for the **Olympus OM-D E-M10**, the original Mark I from 2014.

Olympus stopped updating this camera a long time ago, and the firmware has a lot
left in it that the menus never expose. It runs a small operating system across
three CPUs and still has three debug shells. This project has a loader that runs
code off the SD card, plugins that add things the camera didn't ship with, an
emulator that boots the camera's firmware on a PC, and notes on how all of it
works.

I bought the camera cheap in October 2026 and spent the month taking its firmware
apart instead of taking pictures with it. None of the Mark I had been documented
before. It's all here for other people to build on.

<p><img src="images/homebrew-small.jpg" width="340" alt="The Homebrew page on an E-M10"></p>

## I want to run it on my camera

The guide goes from a stock camera to a working loader. You don't have to build
anything. Read the recovery page
before you flash anything, because overwriting the boot region bricks the camera
for good.

**[→ Start the guide](before-you-begin)**

## What's here

- **[The loader](the-loader)**: you patch it into the firmware once. After that
  it finds the plugins on the SD card every time the camera powers on, and gives
  them a page of their own under Setup. You don't need to reflash to try a new
  one.
- **[Plugins](plugins)**: partial color done in the image processor's own
  hardware, raw monochrome, film looks, a flat profile, and a tool that dumps
  flash to the card. There are eleven of them, and you can
  [write your own](write-a-plugin). The whole SDK is one header, and the smallest
  plugins are a page of C.
- **[The emulator](the-emulator)**: em10emu boots the camera's firmware image on
  all three cores and draws its menus on your PC, so you can check a change
  before you flash it.
- **[The no-flash way in](no-flash-wifi-shell)**: a text file on the card that
  turns on a hidden Wi-Fi debug shell, with no loader install.
- **[The research](the-research)**: the boot chain, the RTOS, the image pipeline
  and the menu tables, in plain language.

## Is this going to brick my camera?

It can. Flashing firmware always can. What happens next depends on which part got
damaged:

- **A bad main firmware is recoverable.** The camera reflashes itself from the SD
  card when you hold **OK** at power-on, using an updater that an ordinary update
  doesn't overwrite. You flash a good image over the bad one. That has saved this
  camera more than once.
- **Overwriting the boot region is not.** That's where the updater lives, so
  holding OK stops working and the camera is bricked for good.

[The guide](before-you-begin) doesn't write to the boot region. Read
[recovery](recovery) before you flash anything else.

## Helping out

There's plenty left to do. Focus stacking doesn't work yet, Wi-Fi upload is
half-built, and nobody has confirmed the no-flash entry on an E-M10. All of it is
written down so you can pick it up. If you've got one of these cameras, the most
useful thing you can do is try something and say what happened.

- Code: [github.com/em10brew](https://github.com/em10brew)
- Talk: the [mu-43 thread](https://www.mu-43.com/threads/modified-firmware-looking-for-users.99804/)
  where this started, and GitHub Discussions on the repos
- **[How to help](contributing)** · **[FAQ](faq)** · **[Credits](credits)**

Everything is GPL-3.0, written by ada (cmdada). The firmware it studies is
Olympus's own, and nothing here is endorsed by them.
