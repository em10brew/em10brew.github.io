---
title: Recovery and bricking
section: Guide
order: 7
---

# Recovery, and the things to avoid

A bad **main firmware** is recoverable. A write to the **boot region** is not, and
it bricks the camera for good. Following [the guide](before-you-begin) you'll only
flash a main-firmware image that's checked against one known file, so you won't
make the bad kind. If you flash anything else, checking it is up to you.

## How the camera recovers

The E-M10 boots in stages. A tiny mask ROM starts a first boot stage, which
starts a second boot stage, which contains the **card updater**. That's the part
that reads `DCOLYMP\E1131400.BIN` and rewrites the firmware. Then control passes
to the **main firmware**, which is everything you think of as the camera.

The card updater lives in the second boot stage, *below* the main firmware, and
**no ordinary firmware update writes there**. A normal update, stock or
homebrew, only replaces the main image and two others above it. So:

> If the main firmware won't boot, the boot stages are untouched, the card
> updater still runs, and holding **OK** at power-on with a **good**
> `E1131400.BIN` on the card flashes a working image over the broken one.

You run it the same way as a normal flash. Hold OK, the screen stays black, the
orange lamp comes on, and you wait for the fast blink. Keep the
`em10-stock-recovery.zip` from [the download page](get-the-firmware) for this. It's
the stock firmware, already named the way the camera wants it.

This is one recovery path, verified on the model this project is built around. It
doesn't cover every possible failure, and it doesn't cover the boot region.

## The writes that get past it

The card updater's write permission is a flag in RAM, not a hardware lock, and
the updater clears it for its own writes. So a card image whose block is
**aimed at a boot stage** (any flash address below `0x40300000`, where the main
image starts) is accepted. The address lands in the writable window, the flag is
down, and the updater erases the stage that makes the card updater work. Below
that there's only the 2 KB mask ROM, which isn't enough to recover from a card.
That bricks the camera for good. I found it by *simulating* the updater against
such an image, not by doing it to a camera.

There's a second one. A card file named `S113????.BIN` is the firmware's own
*supported* way to replace the whole boot region, a system update. It reformats
a flash volume before it writes, so a bad one there bricks the camera too. A
normal firmware file is `E113????.BIN`. You never want an `S113` on the card
unless you know exactly what you're doing.

> **`cardfw.py` does not stop you.** It is a *check*, not a lock. `cardfw.py
> verify` walks an image and prints the flash address every block targets, but it
> will pack and "pass" a block aimed anywhere. You have to read the addresses and
> refuse a bad one yourself.

So follow these every time:

- **Only flash the one from [the download page](get-the-firmware)**, one you built
  yourself, or a clean stock one. Never flash a
  `.BIN` from someone you don't fully trust. A hand-crafted one can aim at a
  boot stage and nothing in the tools will stop it.
- **If you built it, run `cardfw.py verify` and read the addresses.** Every block should target
  `0x40300000` or higher (the main image and the blocks above it). A stock or
  homebrew E-M10 update is three blocks, at `0x40300000`, `0x41500000` and
  `0x42d00000`. Anything lower is a boot-region write, so do not flash it.
- Never put an `S113` file on the card unless replacing the boot region is
  exactly what you mean to do.
- Keep two copies of a clean stock firmware.

## If a flash goes wrong

- **Black screen on a normal boot** (not holding OK): the main image is bad.
  This is recoverable. Flash a good image holding OK.
- **Flash seemed to hang:** if the orange lamp is still on, *wait*. It can take a
  couple of minutes. Only worry if it's clearly been far too long, and even then
  the main-image recovery above is what to try.
- **Nothing at all, no lamp even holding OK:** that's the boot-region brick, and
  it can't be recovered from a card. You avoid it by only ever flashing a
  main-firmware image whose blocks you checked all sit at `0x40300000` or above.
  If you did that and still got here, write it up in detail on the
  [forum](https://www.mu-43.com/threads/modified-firmware-looking-for-users.99804/),
  because it shouldn't happen.

The whole boot chain is written up in detail in
[em10-fw](https://github.com/em10brew/em10-fw) (`notes/system.md`,
`notes/firmup.md`) if you want the addresses.
