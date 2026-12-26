---
title: Recovery
section: Guide
order: 7
---

# Recovery

If the camera won't start after a flash, you can put the stock firmware back from the
SD card.

## Put the stock firmware back

1. Unzip `em10-stock-recovery.zip` from [the download page](get-the-firmware) to the
   root of the card.
2. With the camera off, put the card in. Hold **OK** and turn the camera on.
3. The screen stays black and the orange lamp comes on. When the lamp blinks fast,
   it's done. Turn the camera off.

It can take a couple of minutes, so if the lamp is still on, wait.

If the lamp never comes on, post what you flashed on the
[forum](https://www.mu-43.com/threads/modified-firmware-looking-for-users.99804/).

## How it works

When you turn the camera on, a small boot stage checks whether you're holding **OK**.
If you aren't, it starts the main firmware. If you are, it starts the **card updater**,
which reads `DCOLYMP\E1131400.BIN` off the card and writes it.

Both of those sit in the boot region, *below* the main firmware, and ordinary updates
don't write there. So the updater still runs when the main firmware doesn't.

## What it can't fix

If the boot region gets overwritten, the updater goes with it and the camera can't be
recovered from the card. The download here doesn't write there. Two kinds of file can:

- **A firmware file with a block aimed at the boot region.** The updater doesn't check
  for that. I found it in [the emulator](the-emulator), not on a camera.
- **A file named `S113????.BIN`.** That's Olympus's own way to replace the whole boot
  region. A normal firmware file is `E113????.BIN`, so leave `S113` ones off the card.

So if you flash something other than the download:

- Don't use a `.BIN` from someone you don't trust.
- If you built it, run `cardfw.py verify` on it first, and don't flash it if it says
  `REFUSED`. A normal E-M10 update is three blocks, at `0x40300000`, `0x41500000` and
  `0x42d00000`. `--allow-boot-write` turns the check off.

The whole boot chain is written up in
[em10-fw](https://github.com/em10brew/em10-fw) (`notes/system.md`,
`notes/firmup.md`) if you want the addresses.
