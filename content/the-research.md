---
title: The research
section: Reference
order: 6
---

# The research

This page is the overview. The detail, with the addresses, is in the
[notes folder](https://github.com/em10brew/em10-fw/tree/main/notes) of
[em10-fw](https://github.com/em10brew/em10-fw), and
[its README](https://github.com/em10brew/em10-fw/blob/main/notes/README.md) is
the place to start.

All of it is read out of one firmware image, E-M10 Mark I version 1.4. Other
OM-D bodies from the same generation are built along the same lines, but the
addresses won't match.

## Boot and recovery

The camera starts in steps. A 2 KB mask ROM loads a first boot stage from flash,
and that checks whether you're holding **OK**. If you aren't, it starts the main
firmware. If you are, it loads a second stage, which is a small system of its own
whose only job is reading a firmware file off the card and writing it.

Neither boot stage is in Olympus's update file. I got them by dumping the flash
from a running camera. An ordinary update never writes there, which is why you
can recover from a bad main firmware by holding OK. If the boot stages themselves
get overwritten, the camera is bricked for good. [Recovery](recovery) has the
practical version.

Notes: [system.md](https://github.com/em10brew/em10-fw/blob/main/notes/system.md)
for the memory map and boot,
[firmup.md](https://github.com/em10brew/em10-fw/blob/main/notes/firmup.md) for the
card updater and its file format.

## The operating system

The processor is a TruePic VII with three Panasonic MN103S cores. Each one runs
its own copy of a µITRON 4.0 kernel written by Matsushita, which is Panasonic's
old name. There are 206 configured tasks between them.

There's no public source for that kernel, so the notes are the kernel read back
out of the firmware, with its tasks, its semaphores and queues, and the calls
into it.
It helps that Olympus left in the debug shells, most of the debug strings and a
lot of function names.

Notes: [rtos.md](https://github.com/em10brew/em10-fw/blob/main/notes/rtos.md).

## The image pipeline

An ordinary still goes from the sensor's Bayer data to a JPEG in one pass through
the image processor. There's never a finished color image in memory for software
to change. The exception is e-Portrait, which develops to memory so it can look
for faces, and the slower [plugins](plugins) work by sending every picture that
way.

The better find was the color key. The color stage can replace everything
inside or outside a chosen range of colors, in live view as well as in stills.
The stock firmware only uses it for an art filter that never made it into a menu.
It's what makes hwcol instant.

I also looked for a way to switch off demosaicing in hardware, for raw
monochrome, and didn't find one. Clearing bits one at a time mostly got me
stripes or a camera that shut itself off. So rawmono stays on the CPU.

Notes: [plugins.md](https://github.com/em10brew/em10-fw/blob/main/notes/plugins.md),
which also has the loader, the build history and what each build did on the
camera.

## Menus and settings

The menus are mostly tables of pages, rows, labels, the values each setting
offers, and what each button does on a row. Behind them, each value of a setting is a
record of the properties it changes. Once you know the layout you can add an
entry, and that's how the Homebrew page and the extra Picture Modes got in.

Adding a value to a menu isn't always enough, though. The code behind it still
has to accept it.

Notes: [menu.md](https://github.com/em10brew/em10-fw/blob/main/notes/menu.md), and
[improvements.md](https://github.com/em10brew/em10-fw/blob/main/notes/improvements.md)
for what can and can't be changed. That one was written early, so where it
disagrees with the others, trust the others.

## A different kernel

This one is experimental. `openkernel` is FreeRTOS ported to the camera's
three cores, with a layer on top that answers the old kernel's calls at the
addresses the camera's code expects them.

On its own it boots and passes its self-tests in [the emulator](the-emulator).
Put inside the camera's firmware, it runs the stock tasks through the early
part of start-up and then stalls, before the shooting screen. I don't know what
it's waiting for yet. It has never been flashed to a camera.

Notes:
[openkernel.md](https://github.com/em10brew/em10-fw/blob/main/notes/openkernel.md).

## The rest

- [lens-protocol.md](https://github.com/em10brew/em10-fw/blob/main/notes/lens-protocol.md):
  how the body and lens talk, read from the body's side only.
- [focus.md](https://github.com/em10brew/em10-fw/blob/main/notes/focus.md) and
  [autofocus.md](https://github.com/em10brew/em10-fw/blob/main/notes/autofocus.md):
  what the focus code can do, and which limits hold up.
- [subsystems.md](https://github.com/em10brew/em10-fw/blob/main/notes/subsystems.md):
  USB, Wi-Fi remote control, movies and the GUI, briefly.

If you find something wrong, or work out something that's missing, say so on the
[mu-43 thread](https://www.mu-43.com/threads/modified-firmware-looking-for-users.99804/)
or open a pull request.
